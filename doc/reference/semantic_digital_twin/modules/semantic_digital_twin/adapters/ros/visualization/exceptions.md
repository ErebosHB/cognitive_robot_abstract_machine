[Master Index](../../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.visualization.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py) (50 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CannotRenderSpatialTypeError` and `WorldNotResolvableError` for RViz spatial-type visualization publishers and renderers.

## Contents

- **Classes:** [`CannotRenderSpatialTypeError`](#class-cannotrenderspatialtypeerror) (2 methods), [`WorldNotResolvableError`](#class-worldnotresolvableerror) (2 methods)

## Classes

### Class `CannotRenderSpatialTypeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py:L10-L29`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py#L10-L29) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when no renderer can turn a spatial type into RViz markers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spatial_type_type` | `type` | `field(kw_only=True)` | The type of the spatial type that could not be rendered. |

#### `CannotRenderSpatialTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py:L20-L23`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py#L20-L23) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotRenderSpatialTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py:L25-L29`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py#L25-L29) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldNotResolvableError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py:L33-L50`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py#L33-L50) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when no world can be resolved for a spatial type that should be published.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spatial_type` | `SpatialType` | `field(kw_only=True)` | The spatial type whose world could not be resolved. |

#### `WorldNotResolvableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py:L43-L47`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py#L43-L47) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldNotResolvableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py:L49-L50`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/exceptions.py#L49-L50) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
