[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.pipeline.mesh_decomposition.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py) (38 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines mesh-decomposition custom exceptions, specifically `MeshWithoutConvexPartsError`, raised when a decomposer such as `VHACDMeshDecomposer` cannot extract convex parts from degenerate geometry.

> **Module docstring:** Exceptions raised while decomposing meshes into convex parts.

## Contents

- **Classes:** [`MeshWithoutConvexPartsError`](#class-meshwithoutconvexpartserror) (2 methods)

## Classes

### Class `MeshWithoutConvexPartsError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py:L17-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py#L17-L38) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a mesh can be decomposed into no convex part: the decomposition finds
none, and its vertices span no plane a convex hull could be built on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mesh` | `Mesh` | *(required)* | The mesh that has no convex parts. |

#### `MeshWithoutConvexPartsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py:L28-L32`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py#L28-L32) (5 LOC)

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

#### `MeshWithoutConvexPartsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py:L34-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/exceptions.py#L34-L38) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
