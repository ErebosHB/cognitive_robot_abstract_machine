[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.world_description.graph_of_convex_sets.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py) (185 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines `UsageError` subclasses for Graph of Convex Sets construction and queries, including `EmptyFreeSpaceError`, `UnreachableGoalError`, `AmbiguousSelectedVariableError`, `UnconnectedGraphError`, `UnboundedSearchSpaceError`, `PointOutsideSearchSpaceError`, and `PointOccupiedError`.

> **Module docstring:** Errors raised when building or querying a graph of convex sets.

## Contents

- **Classes:** [`EmptyFreeSpaceError`](#class-emptyfreespaceerror) (2 methods), [`UnreachableGoalError`](#class-unreachablegoalerror) (2 methods), [`AmbiguousSelectedVariableError`](#class-ambiguousselectedvariableerror) (2 methods), [`UnconnectedGraphError`](#class-unconnectedgrapherror) (2 methods), [`UnboundedSearchSpaceError`](#class-unboundedsearchspaceerror) (2 methods), [`PointOutsideSearchSpaceError`](#class-pointoutsidesearchspaceerror) (2 methods), [`NoFreeSpaceError`](#class-nofreespaceerror) (2 methods)

## Classes

### Class `EmptyFreeSpaceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L16-L37`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L16-L37) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when an environment leaves no free space to plan in, so there is no graph of
convex sets to draw.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `environment_name` | `str` | *(required)* | The label of the environment that has no free space. |

#### `EmptyFreeSpaceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L27-L31`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L27-L31) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyFreeSpaceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L33-L37`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L33-L37) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnreachableGoalError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L41-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L41-L61) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when the graph of convex sets contains no path between the queried start and
goal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `start` | `Point` | *(required)* | Where the queried path was supposed to begin. |
| `goal` | `Point` | *(required)* | Where the queried path was supposed to end. |

#### `UnreachableGoalError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L57-L58`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L57-L58) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnreachableGoalError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L60-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L60-L61) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousSelectedVariableError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L65-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L65-L89) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when constraining an eql variable to a graph of convex sets' free space, but
the variable's query selects more than one variable, so which one the constraint is
meant for cannot be inferred.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `CanBehaveLikeAVariable` | *(required)* | The query that selects more than one variable. |
| `selected_variable_count` | `int` | *(required)* | How many variables the query selects. |

#### `AmbiguousSelectedVariableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L82-L86`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L82-L86) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousSelectedVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L88-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L88-L89) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnconnectedGraphError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L93-L111`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L93-L111) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Raised when no two convex sets of a graph are connected, so there is no pair to pose
a query between.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `convex_set_count` | `int` | *(required)* | The number of convex sets in the graph, none of which are connected to each other. |

#### `UnconnectedGraphError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L104-L108`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L104-L108) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnconnectedGraphError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L110-L111`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L110-L111) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnboundedSearchSpaceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L115-L134`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L115-L134) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Raised when a
`semantic_digital_twin.world_description.graph_of_convex_sets.polygons.GraphOfConvexPolygons`
is built with a search space that is not a single, finite bounding box.

IRIS grows regions within a bounded convex domain; unlike
`semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes`,
which can decompose an unbounded or multi-box search space via the product algebra,
Drake's `Iris` function requires exactly one finite `HPolyhedron` domain.

#### `UnboundedSearchSpaceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L127-L131`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L127-L131) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnboundedSearchSpaceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L133-L134`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L133-L134) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PointOutsideSearchSpaceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L138-L163`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L138-L163) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Raised when a queried point lies beyond the region a graph of convex sets was built
over, so nothing is known about whether it is free.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point` | `Point` | *(required)* | The point that lies outside the search space. |
| `search_space` | `AxisAlignedBox` | *(required)* | The extent that was decomposed, which does not cover the point. |

#### `PointOutsideSearchSpaceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L154-L157`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L154-L157) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PointOutsideSearchSpaceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L159-L163`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L159-L163) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoFreeSpaceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L167-L185`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L167-L185) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a free point is asked of a graph of convex sets that holds no free space
at all.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point` | `Point` | *(required)* | The point a free point was asked for. |

#### `NoFreeSpaceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L178-L179`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L178-L179) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoFreeSpaceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py:L181-L185`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/exceptions.py#L181-L185) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
