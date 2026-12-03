[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../README.md)

# Module `krrood.inheritance_path_length`

- **Source:** [`krrood/krrood-eql/src/krrood/inheritance_path_length.py`](../../../../../../krrood/krrood-eql/src/krrood/inheritance_path_length.py) (121 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 2 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Provides `InheritancePathLength(SymbolicFunction)` along with `inheritance_distance` and `nearest_common_ancestor` for computing shortest class-inheritance graph distances directly inside EQL queries (used cross-package in `semantic_digital_twin` reasoning queries for specificity-ordered annotation selection).

> **Module docstring:** The inheritance path length between two classes, as an entity query language function.

## Contents

- **Top-Level Functions:** [`inheritance_distance`](#inheritance_distance), [`nearest_common_ancestor`](#nearest_common_ancestor)
- **Classes:** [`InheritancePathLength`](#class-inheritancepathlength) (2 methods)

## Top-Level Functions

### `inheritance_distance`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/inheritance_path_length.py:L77-L96`](../../../../../../krrood/krrood-eql/src/krrood/inheritance_path_length.py#L77-L96) (20 LOC)

```python
@symbolic_function
def inheritance_distance(child_class: type, parent_class: type) -> int
```

**Explanation:** Computes the inheritance distance between the runtime class of `child_class` (`type(child_class)`) and `parent_class` by finding `nearest_common_ancestor(type(child_class), parent_class)` and delegating to `inheritance_path_length`. Returns `math.inf` if no common ancestor exists or if `inheritance_path_length` returns `None`; actively invoked cross-package for type-specificity ranking.

**Contract (Docstring):** Calculate the inheritance path length between two classes.

Every inheritance level that lies between `child_class` and `parent_class` increases
the length by one. In case of multiple inheritance, the path length is calculated
for each branch and the minimum is returned.

**Parameters:**
- `child_class`: `type` — The child class.
- `parent_class`: `type` — The parent class.

**Returns:** `int` — The minimum path length between `child_class` and `parent_class` or infinity if no path exists.

**Implementation Details:**
- Key calls: `inheritance_path_length`, `type`, `nearest_common_ancestor`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:127 (goal_surface_of_object)`

### `nearest_common_ancestor`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/inheritance_path_length.py:L99-L121`](../../../../../../krrood/krrood-eql/src/krrood/inheritance_path_length.py#L99-L121) (23 LOC)

```python
def nearest_common_ancestor(child_class: type, parent_class: type) -> type
```

**Explanation:** Return the most specific class in `parent_class`'s MRO that `child_class` also
derives from — i.e. the closest common ancestor reached by generalizing
`parent_class` upward.

Since every class ultimately derives from `object`, a result always exists for two
real classes; `None` is only returned when an argument isn't a class.

**Parameters:**
- `child_class`: `type` — The class whose lineage must contain the result.
- `parent_class`: `type` — The class whose ancestors are searched, nearest first.

**Returns:** `type` — The closest shared ancestor, or `None` for non-class input.

**Implementation Details:**
- Key calls: `next`, `issubclass`, `isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/inheritance_path_length.py:90 (inheritance_distance)`

## Classes

### Class `InheritancePathLength`

**Source:** [`krrood/krrood-eql/src/krrood/inheritance_path_length.py:L28-L68`](../../../../../../krrood/krrood-eql/src/krrood/inheritance_path_length.py#L28-L68) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The inheritance path length between two classes, as a value operation.

Every inheritance level that lies between `child_class` and
`parent_class` increases the length by one. For multiple inheritance the
length is computed per branch and the minimum is returned; `None` means no path
exists.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_class` | `Type` | *(required)* | The child class. |
| `parent_class` | `Type` | *(required)* | The parent class. |

#### `InheritancePathLength.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/inheritance_path_length.py:L48-L49`](../../../../../../krrood/krrood-eql/src/krrood/inheritance_path_length.py#L48-L49) (2 LOC)

```python
def __call__(self) -> int | None
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `int | None` — Returns `shortest_inheritance_path_length(self.child_class, self.parent_class)`.

**Implementation Details:**
- Key calls: `shortest_inheritance_path_length`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `InheritancePathLength._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/inheritance_path_length.py:L52-L68`](../../../../../../krrood/krrood-eql/src/krrood/inheritance_path_length.py#L52-L68) (17 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** custom fragment because the length is BETWEEN its two operands, a relation the name-based
*"of X and Y"* genitive cannot express.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — the noun phrase *"the inheritance path length between <child> and <parent>"* — a

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.custom_relation`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
