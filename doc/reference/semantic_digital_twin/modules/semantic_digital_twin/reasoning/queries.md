[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.reasoning.queries`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py) (224 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 6 top-level functions, 8 total functions/methods (3 active, 5 test-only, 0 unreferenced)

## Overview

Provides declarative Entity Query Language (EQL) helper queries over `World` semantic annotations, including `annotation_class_by_label` (used cross-package by `robokudo`), `goal_surface_of_object`, `filter_annotations_by_color`, `get_next_object_using_planar_distance`, and `sort_annotations_by_volume`.

## Contents

- **Top-Level Functions:** [`semantic_annotations_on_surfaces`](#semantic_annotations_on_surfaces), [`get_next_object_using_planar_distance`](#get_next_object_using_planar_distance), [`goal_surface_of_object`](#goal_surface_of_object), [`filter_annotations_by_color`](#filter_annotations_by_color), [`annotation_class_by_label`](#annotation_class_by_label), [`sort_annotations_by_volume`](#sort_annotations_by_volume)

## Top-Level Functions

### `semantic_annotations_on_surfaces`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L39-L56`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L39-L56) (18 LOC)

```python
def semantic_annotations_on_surfaces(supporting_surfaces: list[HasSupportingSurface], world: World) -> list[HasRootBody]
```

**Explanation:** Queries a list of Semantic annotations that are on top of a given list of other
annotations (ex.

Tables). param: supporting_surfaces: List of SemanticAnnotations that are supporting other annotations.
return: List of SemanticAnnotations that are supported by the given supporting_surfaces.

**Parameters:**
- `supporting_surfaces`: `list[HasSupportingSurface]`
- `world`: `World` — World object that contains the supporting_surfaces.

**Returns:** `list[HasRootBody]` — Returns `objects`.

**Implementation Details:**
- Key calls: `world.modify_world`, `surface.infer_objects_on_surface`, `objects.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:77 (get_next_object_using_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:119 (goal_surface_of_object)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:91 (test_semantic_annotations_on_surfaces)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:94 (test_semantic_annotations_on_surfaces)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:206 (test_filter_annotations_by_color)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:253 (test_sort_annotations_by_volume)`

### `get_next_object_using_planar_distance`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L59-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L59-L85) (27 LOC)

```python
def get_next_object_using_planar_distance(main_body: Body, supporting_surface, ignore_dimension) -> Entity[SemanticAnnotation]
```

**Explanation:** Constructs an EQL `Entity[SemanticAnnotation]` query returning semantic annotations supported by `supporting_surface`, ordered by ascending planar Euclidean distance to `main_body`. It sources candidates from `semantic_annotations_on_surfaces([supporting_surface], main_body._world)` and orders them using `compute_euclidean_planar_distance` with `ignore_dimension`.

**Contract (Docstring):** Queries the next object based on Euclidean distance in x and y coordinates relative
to the given main body and supporting surface. This function utilizes semantic
annotations of objects and orders them by their Euclidean distances to the main
body.

**Parameters:**
- `main_body`: `Body` — The main body to which the Euclidean distance is computed.
- `supporting_surface` — The surface on which the semantic annotations of interest are queried.
- `ignore_dimension`

**Returns:** `Entity[SemanticAnnotation]` — A `QueryObjectDescriptor` containing semantic annotations ordered by Euclidean distance to the main body.

**Implementation Details:**
- Key calls: `entity(supported_semantic_annotations).ordered_by`, `entity`, `compute_euclidean_planar_distance`, `variable_from`, `semantic_annotations_on_surfaces`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:119 (test_get_next_object_using_planar_distance)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:122 (test_get_next_object_using_planar_distance)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:128 (test_get_next_object_using_planar_distance)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:131 (test_get_next_object_using_planar_distance)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:136 (test_get_next_object_using_planar_distance)`

### `goal_surface_of_object`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L88-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L88-L136) (49 LOC)

```python
def goal_surface_of_object(object_of_interest: SemanticAnnotation, supporting_surfaces: list[HasSupportingSurface], threshold: int=1) -> HasSupportingSurface | None
```

**Explanation:** Selects the best `HasSupportingSurface` from `supporting_surfaces` for placing `object_of_interest` based on ontological class similarity. It builds an EQL query finding surfaces supporting objects whose `inheritance_distance` to `object_of_interest` is at most `threshold` (ordered by smallest distance), falling back to the first surface not supporting any body (`not_(Supports(...))`) or `None` if no candidate exists.

**Contract (Docstring):** Finds the most similar object to a given semantic annotation among a list of tables
based on the inheritance path length. If the similarity does not meet the provided
threshold, the method attempts to return the table that is not supporting any
object. The similarity metric leverages the class hierarchy to compute distances.

**Parameters:**
- `object_of_interest`: `SemanticAnnotation` — The semantic annotation to compare.
- `supporting_surfaces`: `list[HasSupportingSurface]` — A list of supporting surfaces semantic annotations to search on top of them for similar objects to the object_of_interest.
- `threshold`: `int` = `1` — The maximum acceptable inheritance path length to classify objects as similar. Defaults to 1.

**Returns:** `HasSupportingSurface | None` — The semantic annotation of the most appropriate surface based on similarity metrics or the non-supporting table when no viable candidate is found, or None if there are no supporting surfaces.

**Implementation Details:**
- Key calls: `next`, `query[supporting_surface].evaluate`, `non_supporting_table.evaluate`, `set_of(obj, supporting_surface).where((distance := inheritance_distance(object_of_interest, type_(obj))) <= threshold, S`, `set_of(obj, supporting_surface).where`, `set_of`, `inheritance_distance`, `type_`, `SupportedBy`, `variable` (+5 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:163 (test_goal_surface_of_object)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:164 (test_goal_surface_of_object)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:166 (test_goal_surface_of_object)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:167 (test_goal_surface_of_object)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:169 (test_goal_surface_of_object)` (+4 more)

### `filter_annotations_by_color`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L139-L163`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L139-L163) (25 LOC)

```python
def filter_annotations_by_color(color: Color, objects: list[SemanticAnnotation]) -> Entity[SemanticAnnotation]
```

**Explanation:** Builds an EQL `Entity[SemanticAnnotation]` query filtering `objects` to those whose primary body has a non-empty `visual.shapes` list whose first shape's `color` equals `color`. It joins matched bodies back to `HasRootBody` annotations in `objects[0]._world.semantic_annotations` (returning an empty entity query when `objects` is empty).

**Contract (Docstring):** Queries and retrieves a list of annotations from another one that match the
specified color based on their visual properties.

**Parameters:**
- `color`: `Color` — The color to filter annotations by.
- `objects`: `list[SemanticAnnotation]` — The list of the unfiltered annotations.

**Returns:** `Entity[SemanticAnnotation]` — A list of annotations from the world whose primary shape's visual color matches the specified color.

**Implementation Details:**
- Key calls: `entity(semantic_annotation).where`, `entity`, `variable`, `entity(body).where`, `length`, `variable_from`, `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:195 (test_filter_annotations_by_color)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:196 (test_filter_annotations_by_color)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:200 (test_filter_annotations_by_color)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:203 (test_filter_annotations_by_color)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:211 (test_filter_annotations_by_color)`

### `annotation_class_by_label`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L166-L190`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L166-L190) (25 LOC)

```python
def annotation_class_by_label(label: str) -> type | None
```

**Explanation:** Resolves a perception string `label` (such as `'bowl_collapsable_yellowgrey'`) to the first `IsPerceivable` subclass whose lowercase class name appears as a substring of `label.lower()`. It queries `recursive_subclasses(IsPerceivable)` via an EQL `an(entity(...).where(contains(...)))` expression and returns the matched class or `None`; used cross-package by `robokudo`'s `ObjectHypothesis.determine_semantic_class`.

**Contract (Docstring):** Finds the class whose name is contained within the given label.

It searches through all subclasses of IsPerceivable.

**Parameters:**
- `label`: `str` — The string input from perception (e.g., "bowl_collapsable_yellowgrey").

**Returns:** `type | None` — The matching class (e.g., Bowl) or None if no match is found.

**Implementation Details:**
- Key calls: `next`, `matching_class.evaluate`, `an`, `entity(semantic_class).where`, `entity`, `contains`, `label.lower`, `class_name_lowercased`, `variable_from`, `recursive_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `robokudo/src/robokudo/types/scene.py:115 (ObjectHypothesis.determine_semantic_class)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:219 (test_annotation_class_by_label)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:220 (test_annotation_class_by_label)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:221 (test_annotation_class_by_label)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:223 (test_annotation_class_by_label)`

#### `annotation_class_by_label.<locals>.class_name_lowercased`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L178-L182`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L178-L182) (5 LOC)

```python
@symbolic_function
def class_name_lowercased(semantic_class: type) -> str
```

**Explanation:** The class's own name, lowercased, for case-insensitive label matching.

**Parameters:**
- `semantic_class`: `type`

**Returns:** `str` — Returns `semantic_class.__name__.lower()`.

**Implementation Details:**
- Key calls: `semantic_class.__name__.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `annotation_class_by_label` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `sort_annotations_by_volume`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L193-L224`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L193-L224) (32 LOC)

```python
def sort_annotations_by_volume(annotations: list[HasRootBody], order: bool | None=True) -> list[HasRootBody]
```

**Explanation:** Constructs an EQL query ordering `annotations` (that have at least one body) by their primary body's axis-aligned collision bounding-box volume (`scale.x * scale.y * scale.z`, or `0.0` when `body.collision` is `None`). The `order` flag controls ascending (`True`) versus descending (`False`) ordering via `descending=not order`.

**Contract (Docstring):** Sorts a list of SemanticAnnotations by volume in descending order (largest to
smallest). Volume is calculated by multiplying the scale dimensions (x * y * z) of
the object's shape.

**Parameters:**
- `annotations`: `list[HasRootBody]` — List of annotations of type HasRootBody to sort.
- `order`: `bool | None` = `True` — Whether to sort in ascending or descending order (default is True).

**Returns:** `list[HasRootBody]` — List of SemanticAnnotation objects sorted by volume (largest to smallest).

**Implementation Details:**
- Key calls: `entity(annotaion_var).ordered_by`, `entity`, `get_volume`, `entity((a := variable_from(annotations))).where`, `variable_from`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:240 (test_sort_annotations_by_volume)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:241 (test_sort_annotations_by_volume)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:242 (test_sort_annotations_by_volume)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:247 (test_sort_annotations_by_volume)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:252 (test_sort_annotations_by_volume)`

#### `sort_annotations_by_volume.<locals>.get_volume`

- **Kind:** `nested_function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L208-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py#L208-L220) (13 LOC)

```python
@symbolic_function
def get_volume(annotation: SemanticAnnotation) -> float
```

**Explanation:** Calculate volume from the annotation's body scale.

**Parameters:**
- `annotation`: `SemanticAnnotation`

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Local helper inside test-only function `sort_annotations_by_volume` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
