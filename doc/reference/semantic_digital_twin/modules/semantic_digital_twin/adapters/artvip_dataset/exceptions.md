[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.artvip_dataset.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py) (64 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines ArtVIP dataset exceptions (`ArtVipObjectNotFoundError` and `ArtVipMainStageFileAmbiguousError`) raised when an articulated object cannot be located in the Hugging Face repository or its top-level `.usd` stage file is ambiguous.

## Contents

- **Classes:** [`ArtVipObjectNotFoundError`](#class-artvipobjectnotfounderror) (2 methods), [`ArtVipMainStageFileAmbiguousError`](#class-artvipmainstagefileambiguouserror) (2 methods)

## Classes

### Class `ArtVipObjectNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py:L10-L30`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py#L10-L30) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when no ArtVIP dataset entry matches a requested category and object name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `ArtVipCategory` | *(required)* | The category that was searched. |
| `name` | `str` | *(required)* | The object name that could not be found. |

#### `ArtVipObjectNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py:L23-L27`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py#L23-L27) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ArtVipObjectNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py:L29-L30`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py#L29-L30) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ArtVipMainStageFileAmbiguousError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py:L34-L64`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py#L34-L64) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when an ArtVIP object's directory does not contain exactly one top-level USD
file to open as its main stage - either none (a folder present without its stage,
or fully nested under a further subcategory) or more than one (an object whose main
file cannot be picked out unambiguously).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `ArtVipCategory` | *(required)* | The object's category. |
| `name` | `str` | *(required)* | The object name whose directory was searched. |
| `candidates` | `tuple[str, ...]` | *(required)* | The top-level `.usd` file paths found directly in the object's directory. |

#### `ArtVipMainStageFileAmbiguousError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py:L53-L58`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py#L53-L58) (6 LOC)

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

#### `ArtVipMainStageFileAmbiguousError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py:L60-L64`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/exceptions.py#L60-L64) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
