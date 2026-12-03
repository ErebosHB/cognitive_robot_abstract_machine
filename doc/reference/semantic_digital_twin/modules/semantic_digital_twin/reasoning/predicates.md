[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.reasoning.predicates`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py) (737 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 16 classes, 2 top-level functions, 33 total functions/methods (32 active, 0 test-only, 1 unreferenced)

## Overview

Implements spatial and geometric reasoning predicates (`InsideOf`, `SupportedBy`, `Supports`, `PlaceIsOccupied`, `ViewDependentSpatialRelation` subclasses such as `LeftOf`/`RightOf`/`InFrontOf`/`Behind`/`Above`/`Below`, and `compute_euclidean_planar_distance`). Actively used across `semantic_digital_twin`, `coraplex`, `segmind`, and `experiments`.

## Contents

- **Top-Level Functions:** [`compute_euclidean_planar_distance`](#compute_euclidean_planar_distance), [`allclose`](#allclose)
- **Classes:** [`InContactWith`](#class-incontactwith) (5 methods), [`SupportedBy`](#class-supportedby) (4 methods), [`Supports`](#class-supports) (2 methods), [`InsideRegion`](#class-insideregion) (5 methods), [`KinematicStructureEntitySpatialRelation`](#class-kinematicstructureentityspatialrelation) (0 methods), [`PointSpatialRelation`](#class-pointspatialrelation) (0 methods), [`ViewDependentSpatialRelation`](#class-viewdependentspatialrelation) (2 methods), [`LeftOf`](#class-leftof) (1 methods), [`RightOf`](#class-rightof) (1 methods), [`Above`](#class-above) (1 methods), [`Below`](#class-below) (1 methods), [`Behind`](#class-behind) (1 methods), [`InFrontOf`](#class-infrontof) (1 methods), [`InsideOf`](#class-insideof) (3 methods), [`ContainsType`](#class-containstype) (2 methods), [`PlaceIsOccupied`](#class-placeisoccupied) (2 methods)

## Top-Level Functions

### `compute_euclidean_planar_distance`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L119-L151`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L119-L151) (33 LOC)

```python
@symbolic_function
def compute_euclidean_planar_distance(body1: Body, body2: Body, ignore_dimension: Vector3) -> Scalar
```

**Explanation:** Computes the 2D Euclidean distance between the global positions of `body1` and `body2` projected onto the plane orthogonal to `ignore_dimension`. It zeroes out the X, Y, or Z coordinate matching `Vector3.X()`, `Vector3.Y()`, or `Vector3.Z()` (via `np.allclose`) on both positions before calling `body1_position.euclidean_distance(body2_position)`. Used cross-package in `experiments.sage_10k` demos to rank spatial proximity.

**Contract (Docstring):** Computes the Euclidean distance between two bodies in 2D space, ignoring a specific
dimension specified by the user. The ignored dimension is set to zero before the
distance calculation. This function can be used to handle scenarios where
computations are restricted to certain spatial planes.

**Parameters:**
- `body1`: `Body` — The first body to compute the distance from. It uses the global pose of the body to extract the position.
- `body2`: `Body` — The second body to compute the distance to. It also utilizes the global pose of the body to extract the position.
- `ignore_dimension`: `Vector3` — Specifies which dimension (x, y, or z) should be ignored in the computation. The ignored dimension is set to zero for both positions prior to calculating the distance.

**Returns:** `Scalar` — The Euclidean distance between the two bodies in the 2D plane after ignoring the specified dimension.

**Implementation Details:**
- Key calls: `body1_position.euclidean_distance`, `np.allclose`, `Vector3.X`, `Vector3.Y`, `Vector3.Z`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:99 (Sage10kAbstractDemoHSRB.preprocess_world)`, `experiments/src/experiments/sage_10k/demos.py:779 (Sage10kSouthwesternStoreDemo.preprocess_world)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:80 (get_next_object_using_planar_distance)`

### `allclose`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L733-L737`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L733-L737) (5 LOC)

```python
@symbolic_function
def allclose(array1: np.ndarray, array2: np.ndarray, atol=0.001) -> bool
```

**Explanation:** Symbolic wrapper around `np.allclose`.

**Parameters:**
- `array1`: `np.ndarray`
- `array2`: `np.ndarray`
- `atol` = `0.001`

**Returns:** `bool` — Returns `np.allclose(array1, array2, atol=atol)`.

**Implementation Details:**
- Key calls: `np.allclose`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `InContactWith`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L50-L115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L50-L115) | **Bases:** `Triple[TBody, TBody]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 12 test

Whether two bodies are touching, by how close their collision geometry comes.

Touching is a judgement about a distance rather than a distance, so the distance is
what `compute_distance` answers and `maximum_distance` is where the
judgement is stated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body1` | `TBody` | *(required)* | The first body. |
| `body2` | `TBody` | *(required)* | The other body. |
| `maximum_distance` | `float` | `0.001` | How close the two have to come before they count as touching, in metres. |

#### `InContactWith.subject`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L75-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L75-L76) (2 LOC)

```python
@property
def subject(self) -> TBody
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.subject`):** The subject of the predicate.

Read-only property returning `self.body1`.

**Returns:** `TBody` — Returns `self.body1`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.subject) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.subject`

#### `InContactWith.object`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L79-L80`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L79-L80) (2 LOC)

```python
@property
def object(self) -> TBody
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.object`):** The object of the predicate.

Read-only property returning `self.body2`.

**Returns:** `TBody` — Returns `self.body2`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.object`

#### `InContactWith.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L82-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L82-L84) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `distance is not None and distance < self.maximum_distance`.

**Implementation Details:**
- Key calls: `self.compute_distance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `InContactWith.compute_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L86-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L86-L97) (12 LOC)

```python
def compute_distance(self) -> float | None
```

**Explanation:** Implementation defined in source.

**Returns:** `float | None` — How far apart the two bodies' collision geometry is, or `None` when the collision detector reports no result for the pair at all.

**Implementation Details:**
- Key calls: `detector.check_collision_between_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:83 (InContactWith.__call__)`

#### `InContactWith._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L100-L115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L100-L115) (16 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the body is in contact with the other body"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — Returns `clause(Noun(content=fields['body1']), Copula(), Prepositions.IN, Noun.bare(head='contact'), Prepositions.WITH, Noun(content=fields['body2']))`.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Noun.bare`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple._verbalization_fragment_`, `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `SupportedBy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L155-L248`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L155-L248) | **Bases:** `Triple[TBody, TBody]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 29 test

Whether one body rests on another.

An object rests on what touches it and pushes it up, which is read off how the two
meet rather than from where their middles lie: a container carries its own middle
above what stands on its floor, a wall's bounding box reaches far past the wall, and
what touches an object only from the side does not hold it up. Up is the world's up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `supported` | `TBody` | *(required)* | The body that may be resting. |
| `supporting` | `TBody` | *(required)* | The body that may be holding it up. |
| `maximum_intersection_height` | `float` | `0.1` | How deep, in metres, the two may sink into each other.  Sunk deeper, they are a clipping the simulation did not resolve, and the reading is refused. |
| `contact_tolerance` | `float` | `0.005` | How far apart, in metres, the two may be and still count as touching, and so how far above the supporting body the supported body may stand and still rest on it.  A body is set down by a motion that stops where it can rather than exactly on the surface, so a support read from overlapping volume alone would hold for almost no placement at all. Measured on a robot stacking boxes, a placement missed the surface it was aimed at by 1.9 mm; the default leaves room for that while staying far below the centimetres by which a body that is genuinely in the air clears a surface. |
| `maximum_slope` | `float` | `np.radians(30.0)` | How steeply, in radians, the supporting body may slope where the two meet and still hold the supported body up. |

#### `SupportedBy.subject`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L204-L205`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L204-L205) (2 LOC)

```python
@property
def subject(self) -> TBody
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.subject`):** The subject of the predicate.

Read-only property returning `self.supported`.

**Returns:** `TBody` — Returns `self.supported`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.subject) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.Triple.subject`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1319 (test_support_relates_the_supported_thing_to_what_holds_it_up)`

#### `SupportedBy.object`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L208-L209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L208-L209) (2 LOC)

```python
@property
def object(self) -> TBody
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.object`):** The object of the predicate.

Read-only property returning `self.supporting`.

**Returns:** `TBody` — Returns `self.supporting`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.predicate.Triple.object`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1320 (test_support_relates_the_supported_thing_to_what_holds_it_up)`

#### `SupportedBy._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L212-L229`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L212-L229) (18 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the supported body is supported by the supporting body"*.

`maximum_intersection_height` is a tolerance of the reading rather than
part of the claim, so it is left unspoken.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — Returns `clause(Noun(content=fields['supported']), Copula(), Adjective(word='supported'), Prepositions.BY, Noun(content=fields['supporting']))`.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Adjective`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple._verbalization_fragment_`, `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

#### `SupportedBy.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L231-L248`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L231-L248) (18 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `np.cos`, `np.linalg.norm`, `touch.reverse`, `collision_detector.check_collision_between_bodies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `Supports`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L252-L295`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L252-L295) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 3 test

Whether anything in the world rests on a body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `supporting_body` | `Body` | *(required)* | The body that may be holding something up. |
| `maximum_intersection_height` | `float` | `0.1` | How far two bodies may overlap vertically, in metres, before the reading is refused as unhandled clipping. |

#### `Supports.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L268-L278`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L268-L278) (11 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `SupportedBy(supported=candidate, supporting=self.supporting_body, maximum_intersection_height=self.maximum_intersection_`, `SupportedBy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `Supports._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L281-L295`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L281-L295) (15 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the body is supporting a body"*, naming what is held up, which the
class name leaves implicit.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Adjective`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `InsideRegion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L299-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L299-L373) | **Bases:** `Triple[TBody, TRegion]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 7 test

Whether a body lies in a region, by what fraction of its collision volume falls
inside the region's area.

How much counts as inside is a judgement rather than a measurement, so the fraction
is what `compute_contained_fraction` answers and
`minimum_contained_fraction` is where the judgement is stated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `TBody` | *(required)* | The body that may be in the region. |
| `region` | `TRegion` | *(required)* | The region it may be in. |
| `minimum_contained_fraction` | `float` | `0.5` | How much of the body has to lie inside the region before it counts as being in it. |

#### `InsideRegion.subject`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L325-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L325-L326) (2 LOC)

```python
@property
def subject(self) -> TBody
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.subject`):** The subject of the predicate.

Read-only property returning `self.body`.

**Returns:** `TBody` — Returns `self.body`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.subject) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.subject`

#### `InsideRegion.object`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L329-L330`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L329-L330) (2 LOC)

```python
@property
def object(self) -> TRegion
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.object`):** The object of the predicate.

Read-only property returning `self.region`.

**Returns:** `TRegion` — Returns `self.region`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.object`

#### `InsideRegion.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L332-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L332-L333) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.compute_contained_fraction() >= self.minimum_contained_fraction`.

**Implementation Details:**
- Key calls: `self.compute_contained_fraction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `InsideRegion.compute_contained_fraction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L335-L357`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L335-L357) (23 LOC)

```python
def compute_contained_fraction(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — The fraction (0.0..1.0) of the body's volume lying in the region.

**Implementation Details:**
- Key calls: `trimesh.boolean.intersection`, `local_region_mesh.copy().apply_transform`, `local_region_mesh.copy`, `self.region.global_transform.to_np`, `local_body_mesh.copy().apply_transform`, `local_body_mesh.copy`, `self.body.global_transform.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:333 (InsideRegion.__call__)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:478 (test_body_in_region)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:479 (test_body_in_region)`

#### `InsideRegion._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L360-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L360-L373) (14 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the body is inside the region"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — Returns `clause(Noun(content=fields['body']), Copula(), Prepositions.INSIDE, Noun(content=fields['region']))`.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple._verbalization_fragment_`, `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `KinematicStructureEntitySpatialRelation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L377-L393`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L377-L393) | **Bases:** `Predicate`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Base class for spatial relations between two KinematicStructureEntity instances.

Implementations typically compare the centers of mass computed from the KSE's
collision geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `KinematicStructureEntity` | *(required)* | The KSE for which the check should be done. |
| `other` | `KinematicStructureEntity` | *(required)* | The other KSE. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PointSpatialRelation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L397-L410`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L397-L410) | **Bases:** `Predicate`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Check if the point is spatially related to the other point.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point` | `Point3` | *(required)* | The point for which the check should be done. |
| `other` | `Point3` | *(required)* | The other point. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ViewDependentSpatialRelation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L414-L476`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L414-L476) | **Bases:** `PointSpatialRelation`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 3 test

A spatial relation between two points, read from somewhere in particular.

Which way is left, above or in front depends on where it is being seen from, so the
relation carries that spot as an operand of its own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point_of_view` | `HomogeneousTransformationMatrix` | *(required)* | The reference spot from where to look at the bodies. |
| `eps` | `float` | `1e-12` | A small value to avoid division by zero. |
| `spatial_relation_result` | `bool` | `False` |  |

#### `ViewDependentSpatialRelation._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L423-L440`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L423-L440) (18 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the point is left of the other point, seen from the point of view"*,
with the direction taken from the relation's own name.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Adjective`, `camel_case_to_words(cls.__name__).lower`, `camel_case_to_words`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

#### `ViewDependentSpatialRelation._signed_distance_along_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L452-L476`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L452-L476) (25 LOC)

```python
def _signed_distance_along_direction(self, index: int) -> float
```

**Explanation:** Projects `self.point` and `self.other` onto a unit axis vector extracted from column `index` of `self.point_of_view.to_np()[:3, index]` and returns their compiled scalar difference `s_body - s_other`. Normalizing with `+ self.eps` guards against zero-length vectors; subclasses such as `LeftOf`, `RightOf`, `InFrontOf`, `Behind`, `Above`, and `Below` delegate to this helper to evaluate view-relative orderings.

**Contract (Docstring):** Calculate the spatial relation between self.point and self.other with respect to
a given reference point (self.point_of_semantic_annotation) and a specified axis
index. This function computes the signed distance along a specified direction
derived from the reference point to compare the positions.

**Parameters:**
- `index`: `int` — The index of the axis in the transformation matrix along which the spatial relation is computed.

**Returns:** `float` — The signed distance between the first and the second points along the given direction.

**Implementation Details:**
- Key calls: `(s_body - s_other).compile()`, `(s_body - s_other).compile`, `front_norm.dot`, `Vector3`, `np.linalg.norm`, `self.point_of_view.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:487 (LeftOf.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:499 (RightOf.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:511 (Above.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:523 (Below.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:535 (Behind.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:547 (InFrontOf.__call__)`

### Class `LeftOf`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L480-L488`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L480-L488) | **Bases:** `ViewDependentSpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 6 test

The "left" direction is taken as the -Y axis of the given point of
semantic_annotation.

#### `LeftOf.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L486-L488`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L486-L488) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.spatial_relation_result`.

**Implementation Details:**
- Mutates state: `self.spatial_relation_result`
- Key calls: `self._signed_distance_along_direction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `RightOf`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L492-L500`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L492-L500) | **Bases:** `ViewDependentSpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 3 test

The "right" direction is taken as the +Y axis of the given point of
semantic_annotation.

#### `RightOf.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L498-L500`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L498-L500) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.spatial_relation_result`.

**Implementation Details:**
- Mutates state: `self.spatial_relation_result`
- Key calls: `self._signed_distance_along_direction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `Above`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L504-L512`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L504-L512) | **Bases:** `ViewDependentSpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 4 test

The "above" direction is taken as the +Z axis of the given point of
semantic_annotation.

#### `Above.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L510-L512`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L510-L512) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.spatial_relation_result`.

**Implementation Details:**
- Mutates state: `self.spatial_relation_result`
- Key calls: `self._signed_distance_along_direction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `Below`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L516-L524`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L516-L524) | **Bases:** `ViewDependentSpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 4 test

The "below" direction is taken as the -Z axis of the given point of
semantic_annotation.

#### `Below.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L522-L524`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L522-L524) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.spatial_relation_result`.

**Implementation Details:**
- Mutates state: `self.spatial_relation_result`
- Key calls: `self._signed_distance_along_direction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `Behind`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L528-L536`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L528-L536) | **Bases:** `ViewDependentSpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

The "behind" direction is defined as the -X axis of the given point of semantic
annotation.

#### `Behind.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L534-L536`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L534-L536) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.spatial_relation_result`.

**Implementation Details:**
- Mutates state: `self.spatial_relation_result`
- Key calls: `self._signed_distance_along_direction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `InFrontOf`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L540-L548`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L540-L548) | **Bases:** `ViewDependentSpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

The "in front of" direction is defined as the +X axis of the given point of semantic
annotation.

#### `InFrontOf.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L546-L548`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L546-L548) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.result`.

**Implementation Details:**
- Mutates state: `self.result`
- Key calls: `self._signed_distance_along_direction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

### Class `InsideOf`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L552-L625`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L552-L625) | **Bases:** `KinematicStructureEntitySpatialRelation` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 11 test

Whether one thing lies inside another, by what fraction of its volume falls within
the other's bounding box.

How much counts as inside is a judgement rather than a measurement, so the fraction
is what `compute_containment_ratio` answers and
`minimum_containment_ratio` is where the judgement is stated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_containment_ratio` | `float` | `0.5` | How much of the body has to lie inside the other before it counts as being in it.  Half by default: a thing more than half swallowed is in, and one less than half swallowed is merely overlapping. Callers that want the fraction itself rather than a verdict read `compute_containment_ratio`. |
| `containment_ratio` | `float` | `0.0` | What the last call measured, kept so a caller can read it off the relation it just evaluated. |

#### `InsideOf.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L577-L579`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L577-L579) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.containment_ratio >= self.minimum_containment_ratio`.

**Implementation Details:**
- Mutates state: `self.containment_ratio`
- Key calls: `self.compute_containment_ratio`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `InsideOf.compute_containment_ratio`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L581-L609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L581-L609) (29 LOC)

```python
def compute_containment_ratio(self) -> float
```

**Explanation:** Calculates the fraction (0.0 to 1.0) of `self.body`'s combined mesh vertices that fall inside the world-axis-aligned bounding box of `self.other`. It transforms both `combined_mesh` vertex sets into the world frame via `global_transform.to_np()`, returns `0.0` if either mesh is missing/empty or `other`'s bounding box is degenerate (`upper <= lower`), and computes `float(inside.mean())`. Actively used cross-package by `coraplex` (`DrawerOpening`) and `segmind` (`ContainmentDetector`).

**Returns:** `float` — The fraction of the vertices of `body` that lie within the world-aligned bounding box of `other`, or 0 when either has no mesh or that box encloses no volume.

**Implementation Details:**
- Key calls: `float`, `inside.mean`, `np.all`, `trimesh.transform_points`, `self.body.global_transform.to_np`, `np.any`, `other_vertices.max`, `other_vertices.min`, `self.other.global_transform.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 1, tests: 7)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:188 (DrawerOpening._closed_drawers_containing)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:156 (ContainmentDetector.containers_still_holding)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:189 (ContainmentDetector.get_containment_pairs)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:578 (InsideOf.__call__)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1211 (test_containment_reports_the_fraction_it_measured)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1210 (test_containment_reports_the_fraction_it_measured)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1224 (test_the_threshold_is_what_turns_the_measurement_into_a_verdict)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1246 (test_containment_is_the_fraction_of_vertices_within_the_other_s_bounding_box)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1263 (test_containment_is_measured_against_the_world_aligned_bounding_box)` (+2 more)

#### `InsideOf._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L612-L625`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L612-L625) (14 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the body is inside the other"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `ContainsType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L629-L655`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L629-L655) | **Bases:** `Predicate` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Predicate that checks if any object in the iterable is of the given type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `iterable` | `Iterable` | *(required)* | Iterable to check for objects of the given type. |
| `obj_type` | `type` | *(required)* | Object type to check for. |

#### `ContainsType.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L644-L645`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L644-L645) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `any((isinstance(obj, self.obj_type) for obj in self.iterable))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `ContainsType._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L648-L655`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L648-L655) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `PlaceIsOccupied`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L659-L729`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L659-L729) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 5 test

Whether anything already stands in a stretch of the world.

The stretch is a box at a pose, tested against every collidable body's own collision
mesh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `box` | `VolumetricBoundingBox` | *(required)* | The stretch of space asked about, in its own local frame. |
| `pose` | `Pose` | *(required)* | Where that box stands. |
| `world` | `World` | *(required)* | The world whose collidable bodies are tested against it. |
| `allowed_bodies` | `list[Body] \| None` | `None` | Bodies that may stand there without the place counting as occupied. |

#### `PlaceIsOccupied.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L687-L718`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L687-L718) (32 LOC)

```python
def __call__(self) -> bool
```

**Explanation:** Evaluates whether any collidable body in `self.world` (excluding `self.allowed_bodies`) intersects `self.box` placed at `self.pose`. It transforms the box mesh into `self.world.root`, inserts it into a `trimesh.collision.CollisionManager`, and tests each collidable body's transformed `combined_mesh` via `cm.in_collision_single`, returning `True` on the first hit or `False` if clear.

**Inherited Contract (`krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `getattr`, `mesh_local.copy`, `body_mesh.apply_transform`, `body.global_pose.to_np`, `cm.in_collision_single`, `cm.add_object`, `CollisionManager`, `region_mesh.apply_transform`, `self.world.transform(self.pose, self.world.root).to_np`, `self.world.transform` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `PlaceIsOccupied._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L721-L729`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py#L721-L729) (9 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the place is occupied"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Adjective`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
