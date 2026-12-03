[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.reasoning.world_rdr.rules`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py) (932 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 11 classes, 29 top-level functions, 47 total functions/methods (47 active, 0 test-only, 0 unreferenced)

## Overview

Implements the EQL-based semantic-annotation inference rules invoked by the world MCRDR classifier. Recognizes `Handle`, `Door` (with or without handles), `Drawer`, containers (`Cabinet`, `Fridge`, `Dishwasher`, `Wardrobe`), and named furniture/appliances using kinematic joint structure first and compound-noun disambiguation (`asserted_kind`) where needed.

> **Module docstring:** The rules of the world semantic-annotation classifier.

Each rule returns every annotation of one type. Everything that opens is recognised from
the kinematic structure alone, as a query over the joints; body names are read only for
the kinds no joint distinguishes, and then through the annotation classes' own vocabulary
(`semantic_digital_twin.world_description.world_entity.WorldEntity.class_name_tokens`
and `_synonyms`) rather than through literals spelled here.

> **Note:** The rules live beside the classifier rather than inside it because the
    classifier rebuilds each rule from the imports of
    `world_semantic_annotations_mcrdr_defs`, so a rule has to be importable to be
    callable from there.

## Contents

- **Top-Level Functions:** [`_name_words`](#_name_words), [`_match_name`](#_match_name), [`asserted_kind`](#asserted_kind), [`_holder_of`](#_holder_of), [`_parts_held_by`](#_parts_held_by), [`drawers_of`](#drawers_of), [`doors_of`](#doors_of), [`handles`](#handles), [`drawers_with_a_handle`](#drawers_with_a_handle), [`drawers_without_a_handle`](#drawers_without_a_handle), [`doors_with_a_handle`](#doors_with_a_handle), [`doors_without_a_handle`](#doors_without_a_handle), [`_containers_of_kind`](#_containers_of_kind), [`cabinets`](#cabinets), [`wardrobes`](#wardrobes), [`dishwashers`](#dishwashers), [`fridges`](#fridges), [`_furniture_named_after`](#_furniture_named_after), [`ovens`](#ovens), [`sinks`](#sinks), [`cooktops`](#cooktops), [`counter_tops`](#counter_tops), [`sofas`](#sofas), [`walls`](#walls), [`shelf_layers`](#shelf_layers), [`coffee_machines`](#coffee_machines), [`tables`](#tables), [`coffee_tables`](#coffee_tables), [`side_tables`](#side_tables)
- **Classes:** [`NamedKind`](#class-namedkind) (2 methods), [`ContainerKind`](#class-containerkind) (0 methods), [`NameMatch`](#class-namematch) (0 methods), [`IsNamedAfter`](#class-isnamedafter) (2 methods), [`NamesARecognisedKind`](#class-namesarecognisedkind) (2 methods), [`IsNamedAfterFurniture`](#class-isnamedafterfurniture) (2 methods), [`NamedContainerKind`](#class-namedcontainerkind) (2 methods), [`IsPartOfARobot`](#class-ispartofarobot) (2 methods), [`HasCollisionGeometry`](#class-hascollisiongeometry) (2 methods), [`HasAnotherAnnotation`](#class-hasanotherannotation) (2 methods), [`HoldsOpenableParts`](#class-holdsopenableparts) (2 methods)

## Top-Level Functions

### `_name_words`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L155-L170`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L155-L170) (16 LOC)

```python
def _name_words(body: Body, word_separator: str='_') -> list[str]
```

**Explanation:** The words of a body's name, in order, with numbering removed.

Numbering distinguishes repetitions of the same thing, so `shelf_level4` says the
same about what the body *is* as `shelf_level` does.

**Parameters:**
- `body`: `Body` — The body whose name is read.
- `word_separator`: `str` = `'_'` — What separates the words of a name in the world model being read, as in `handle_cabinet5_top`.

**Returns:** `list[str]` — The name's words, in the order they are spoken.

**Implementation Details:**
- Key calls: `re.sub`, `body.name.name.lower().split`, `body.name.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:264 (IsNamedAfter.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:294 (NamesARecognisedKind.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:323 (IsNamedAfterFurniture.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:353 (NamedContainerKind.__call__)`

### `_match_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L195-L212`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L195-L212) (18 LOC)

```python
def _match_name(words: Sequence[str], kind: AnnotationKind) -> NameMatch | None
```

**Explanation:** What `words` say about `kind`, or `None` when they do not mention it.

A name mentions a kind by spelling out every word of the kind's own name, or by
using one of its synonyms.

**Parameters:**
- `words`: `Sequence[str]` — The words of a body's name, in order.
- `kind`: `AnnotationKind` — The kind the words are read against.

**Returns:** `NameMatch | None` — What the words say about the kind, or `None` when they do not mention it.

**Implementation Details:**
- Key calls: `NameMatch`, `len`, `max`, `enumerate`, `set`, `annotation_type.class_name_tokens`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:231 (asserted_kind)`

### `asserted_kind`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L215-L243`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L215-L243) (29 LOC)

```python
def asserted_kind(words: Sequence[str], candidates: Iterable[AnnotationKind]) -> AnnotationKind | None
```

**Explanation:** Determines which `AnnotationKind` from `candidates` a tokenized body name (`words`) refers to, returning `None` if none match. Following left-modifying English compound-noun semantics, it scores all `_match_name` matches and picks the one reaching the rightmost `last_word_index`, breaking ties by greater `covered_words` and then deeper MRO specificity (`len(match.kind.value.__mro__)`).

**Contract (Docstring):** The kind a name settles on, or `None` when it mentions none of `candidates`.

A compound name qualifies from the left, so the kind still being spoken about at the
end of the name is the one the body is; among kinds that reach equally far, the one
accounting for more of the name wins, and then the more specific one.

**Parameters:**
- `words`: `Sequence[str]` — The words of a body's name, in order.
- `candidates`: `Iterable[AnnotationKind]` — The kinds the name is read against.

**Returns:** `AnnotationKind | None` — The kind the name settles on, or `None` when it mentions none of them.

**Implementation Details:**
- Key calls: `max`, `len`, `_match_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:264 (IsNamedAfter.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:294 (NamesARecognisedKind.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:323 (IsNamedAfterFurniture.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:353 (NamedContainerKind.__call__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:185 (test_a_compound_name_settles_on_the_kind_it_ends_on)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:193 (test_a_name_spelling_out_a_specific_kind_settles_on_it_over_its_base)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:203 (test_a_name_using_a_synonym_settles_on_the_kind_declaring_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:210 (test_a_name_mentioning_no_kind_settles_on_nothing)`

### `_holder_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L503-L518`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L503-L518) (16 LOC)

```python
def _holder_of(body: Body) -> Body | None
```

**Explanation:** The nearest body above this one that is a real part of the furniture.

Bodies without geometry are skipped, because world models use them to carry a joint
and nothing else, so a door reached through a pop-out helper still resolves to the
container it belongs to.

**Parameters:**
- `body`: `Body` — The body to look above.

**Returns:** `Body | None` — The nearest such body, or `None` when nothing above this one has geometry.

**Implementation Details:**
- Key calls: `holder.has_collision`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:540 (_parts_held_by)`

### `_parts_held_by`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L521-L541`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L521-L541) (21 LOC)

```python
def _parts_held_by(body: Body, annotations: Sequence[SemanticAnnotation], part_type: type[SemanticAnnotation]) -> list
```

**Explanation:** The annotations of `part_type` whose body opens out of `body`.

Rules read the annotations inferred so far from what they are given rather than from
the world, because a rule runs before its conclusions reach the world.

**Parameters:**
- `body`: `Body` — The body the parts have to open out of.
- `annotations`: `Sequence[SemanticAnnotation]` — The annotations inferred so far.
- `part_type`: `type[SemanticAnnotation]` — The type of part to collect.

**Returns:** `list` — The parts of that type the body holds.

**Implementation Details:**
- Key calls: `isinstance`, `_holder_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:551 (drawers_of)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:561 (doors_of)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:583 (HoldsOpenableParts.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:582 (HoldsOpenableParts.__call__)`

### `drawers_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L545-L551`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L545-L551) (7 LOC)

```python
@symbolic_function
def drawers_of(body: Body, annotations: Sequence[SemanticAnnotation]) -> list[Drawer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body the drawers have to slide out of.
- `annotations`: `Sequence[SemanticAnnotation]` — The annotations inferred so far.

**Returns:** `list[Drawer]` — The drawers that slide out of the body.

**Implementation Details:**
- Key calls: `_parts_held_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:776 (_containers_of_kind)`

### `doors_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L555-L561`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L555-L561) (7 LOC)

```python
@symbolic_function
def doors_of(body: Body, annotations: Sequence[SemanticAnnotation]) -> list[Door]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body the doors have to swing off.
- `annotations`: `Sequence[SemanticAnnotation]` — The annotations inferred so far.

**Returns:** `list[Door]` — The doors that swing off the body.

**Implementation Details:**
- Key calls: `_parts_held_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:777 (_containers_of_kind)`

### `handles`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L605-L635`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L605-L635) (31 LOC)

```python
def handles(world: World) -> list[Handle]
```

**Explanation:** EQL inference rule returning a `Handle` annotation for every non-robot body with collision geometry that is rigidly mounted (`FixedConnection`) onto a parent moved by an `ActiveConnection`. It excludes bodies named after furniture (`IsNamedAfterFurniture`) or already carrying another non-`Handle` semantic annotation (`HasAnotherAnnotation`), distinguishing passive grips from actuated levers.

**Contract (Docstring):** Every body that is a grip for opening something.

A handle is a body of its own fixed to a part that an active joint moves, so it
travels with what it opens without moving by itself. A lever that swings on a joint
of its own, such as a tap's, is part of the mechanism rather than a grip on it.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Handle]` — Every handle in it.

**Implementation Details:**
- Key calls: `entity(inference(Handle)(root=grip)).where(joint.child == mount.parent, HasCollisionGeometry(body=grip), not_(IsPartOfAR`, `entity(inference(Handle)(root=grip)).where`, `entity`, `inference(Handle)`, `inference`, `HasCollisionGeometry`, `not_`, `IsPartOfARobot`, `IsNamedAfterFurniture`, `HasAnotherAnnotation` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 15)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:71 (conclusion_111115858654502671279494400838612635168.get_handles)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:222 (test_a_grip_fixed_to_a_moving_part_is_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:237 (test_a_body_fixed_to_something_that_cannot_move_is_not_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:247 (test_a_body_the_world_already_identifies_is_not_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:269 (test_a_body_named_after_furniture_is_not_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:279 (test_a_case_a_slider_pulls_out_is_a_drawer_with_its_grip)` (+10 more)

### `drawers_with_a_handle`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L641-L659`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L641-L659) (19 LOC)

```python
def drawers_with_a_handle(world: World) -> list[Drawer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Drawer]` — Every body a slider pulls straight out of a container, opened by a handle.

**Implementation Details:**
- Key calls: `entity(inference(Drawer)(root=slider.child, handle=handle)).where(slider.behaves_like_a_prismatic_connection, HasCollisi`, `entity(inference(Drawer)(root=slider.child, handle=handle)).where`, `entity`, `inference(Drawer)`, `inference`, `HasCollisionGeometry`, `not_`, `IsPartOfARobot`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:151 (conclusion_326953014145210418398679055851359282662.get_drawers_with_a_handle)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:281 (test_a_case_a_slider_pulls_out_is_a_drawer_with_its_grip)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:315 (test_a_drawer_offering_a_handle_is_claimed_by_only_one_rule)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:438 (test_a_robots_own_parts_are_not_furniture)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:451 (test_a_body_things_open_out_of_is_a_container)`

### `drawers_without_a_handle`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L662-L685`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L662-L685) (24 LOC)

```python
def drawers_without_a_handle(world: World) -> list[Drawer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Drawer]` — Every body a slider pulls straight out of a container that offers nothing to pull it by.

**Implementation Details:**
- Key calls: `entity(inference(Drawer)(root=slider.child)).where(slider.behaves_like_a_prismatic_connection, HasCollisionGeometry(body`, `entity(inference(Drawer)(root=slider.child)).where`, `entity`, `inference(Drawer)`, `inference`, `HasCollisionGeometry`, `not_`, `IsPartOfARobot`, `exists`, `and_` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:101 (conclusion_248676565933633239858802311504377126882.get_drawers_without_a_handle)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:303 (test_a_case_with_nothing_to_pull_it_by_is_still_a_drawer)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:316 (test_a_drawer_offering_a_handle_is_claimed_by_only_one_rule)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:438 (test_a_robots_own_parts_are_not_furniture)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:507 (test_a_container_takes_its_kind_from_the_part_that_names_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:532 (test_a_container_naming_no_kind_is_a_plain_cabinet)`

### `doors_with_a_handle`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L688-L706`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L688-L706) (19 LOC)

```python
def doors_with_a_handle(world: World) -> list[Door]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Door]` — Every body a hinge swings to uncover an opening, opened by a handle.

**Implementation Details:**
- Key calls: `entity(inference(Door)(root=hinge.child, handle=handle)).where(hinge.behaves_like_a_revolute_connection, HasCollisionGeo`, `entity(inference(Door)(root=hinge.child, handle=handle)).where`, `entity`, `inference(Door)`, `inference`, `HasCollisionGeometry`, `not_`, `IsPartOfARobot`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:171 (conclusion_218985522231414995632246132988515574217.get_doors_with_a_handle)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:336 (test_a_leaf_a_hinge_swings_is_a_door_with_its_grip)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:395 (test_a_container_is_not_opened_by_the_handle_on_its_own_door)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:423 (test_a_linkage_with_no_grip_anywhere_holds_no_door)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:483 (test_a_container_holds_a_part_reached_through_a_shapeless_helper)`

### `doors_without_a_handle`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L709-L754`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L709-L754) (46 LOC)

```python
def doors_without_a_handle(world: World, independent_joint_multiplier: float=1.0) -> list[Door]
```

**Explanation:** EQL inference rule that identifies secondary folding-door leaves (`Door`) which lack their own handle but are driven by a mimic follower joint (`ActiveConnection1DOF` with `multiplier != independent_joint_multiplier`) whose child carries a `Handle`. It requires the leaf to hang on a revolute-behaving `ScrewAxisConnection`, have collision geometry, not belong to a robot, and not already have a `FixedConnection` directly to a `Handle`.

**Contract (Docstring):** Every leaf of a folding front that carries no handle itself, but that another leaf
follows and is opened by.

A front of several leaves is jointed so that the others only repeat the motion of the
one they hang off, and is opened by a single handle on one of them. Asking for that
keeps two things out: the linkages of a mechanism, such as a tap's joints, where
nothing is a grip at all, and a container, whose door opens by its own joint rather
than by following it.

**Parameters:**
- `world`: `World` — The world to read.
- `independent_joint_multiplier`: `float` = `1.0` — The multiplier of a joint that moves on its own. Any other value means the joint only repeats another joint's motion - what URDF calls a mimic - so the part it moves is a leaf of the same front.

**Returns:** `list[Door]` — Every such leaf.

**Implementation Details:**
- Key calls: `entity(inference(Door)(root=hinge.child)).where(hinge.behaves_like_a_revolute_connection, HasCollisionGeometry(body=hing`, `entity(inference(Door)(root=hinge.child)).where`, `entity`, `inference(Door)`, `inference`, `HasCollisionGeometry`, `not_`, `IsPartOfARobot`, `exists`, `and_` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:131 (conclusion_317079062995625045064213599855869838805.get_doors_without_a_handle)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:366 (test_a_leaf_another_follows_is_opened_by_that_leafs_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:395 (test_a_container_is_not_opened_by_the_handle_on_its_own_door)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:423 (test_a_linkage_with_no_grip_anywhere_holds_no_door)`

### `_containers_of_kind`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L760-L787`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L760-L787) (28 LOC)

```python
def _containers_of_kind(world: World, kind: ContainerKind | None) -> list[Cabinet]
```

**Explanation:** EQL inference rule returning container annotations of type `Cabinet` (when `kind is None`) or `kind.value` for every non-robot body attached via a `FixedConnection` that holds openable parts (`HoldsOpenableParts`). It filters bodies whose resolved `NamedContainerKind` matches `kind` without matching a more specific recognized non-container kind, and populates each inferred container with `drawers_of` and `doors_of`.

**Parameters:**
- `world`: `World` — The world to read.
- `kind`: `ContainerKind | None` — The kind the body must resolve to, or `None` for a container that names no kind more specific than a cabinet, which is inferred as a plain `Cabinet`.

**Returns:** `list[Cabinet]` — Every body that things open out of and whose name speaks for the kind.

**Implementation Details:**
- Key calls: `entity(inference(container_type)(root=container, drawers=drawers_of(container, annotations), doors=doors_of(container, a`, `entity(inference(container_type)(root=container, drawers=drawers_of(container, annotations), doors=doors_of(container, a`, `entity`, `inference(container_type)`, `inference`, `drawers_of`, `doors_of`, `not_`, `IsPartOfARobot`, `HoldsOpenableParts` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:795 (cabinets)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:803 (wardrobes)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:811 (dishwashers)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:819 (fridges)`

### `cabinets`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L790-L795`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L790-L795) (6 LOC)

```python
def cabinets(world: World) -> list[Cabinet]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Cabinet]` — Every container whose name says nothing more than that it holds things.

**Implementation Details:**
- Key calls: `_containers_of_kind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:255 (conclusion_273868058932563223747162125459578705794.get_cabinets)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:441 (test_a_robots_own_parts_are_not_furniture)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:453 (test_a_body_things_open_out_of_is_a_container)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:486 (test_a_container_holds_a_part_reached_through_a_shapeless_helper)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:514 (test_a_container_takes_its_kind_from_the_part_that_names_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:536 (test_a_container_naming_no_kind_is_a_plain_cabinet)`

### `wardrobes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L798-L803`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L798-L803) (6 LOC)

```python
def wardrobes(world: World) -> list[Wardrobe]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Wardrobe]` — Every container named as a wardrobe.

**Implementation Details:**
- Key calls: `_containers_of_kind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:192 (conclusion_26541319268144667585806659965812960774.get_wardrobes)`

### `dishwashers`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L806-L811`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L806-L811) (6 LOC)

```python
def dishwashers(world: World) -> list[Dishwasher]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Dishwasher]` — Every container named as a dishwasher, by itself or by one of its parts.

**Implementation Details:**
- Key calls: `_containers_of_kind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:213 (conclusion_158937834096912333482822714868490776940.get_dishwashers)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:513 (test_a_container_takes_its_kind_from_the_part_that_names_it)`

### `fridges`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L814-L819`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L814-L819) (6 LOC)

```python
def fridges(world: World) -> list[Fridge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Fridge]` — Every container named as a fridge, by itself or by one of its parts.

**Implementation Details:**
- Key calls: `_containers_of_kind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:234 (conclusion_316106723856289315485855687643584759560.get_fridges)`

### `_furniture_named_after`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L825-L844`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L825-L844) (20 LOC)

```python
def _furniture_named_after(world: World, annotation_type: type[SemanticAnnotation]) -> list
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.
- `annotation_type`: `type[SemanticAnnotation]` — The type the name must settle on.

**Returns:** `list` — Every body with geometry that nothing moves and whose name speaks for that type.

**Implementation Details:**
- Key calls: `entity(inference(annotation_type)(root=body)).where(HasCollisionGeometry(body=body), not_(IsPartOfARobot(body=body)), Is`, `entity(inference(annotation_type)(root=body)).where`, `entity`, `inference(annotation_type)`, `inference`, `HasCollisionGeometry`, `not_`, `IsPartOfARobot`, `IsNamedAfter`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:852 (ovens)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:860 (sinks)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:868 (cooktops)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:876 (counter_tops)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:884 (sofas)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:892 (walls)` (+5 more)

### `ovens`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L847-L852`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L847-L852) (6 LOC)

```python
def ovens(world: World) -> list[Oven]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Oven]` — Every oven.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:275 (conclusion_48470732943666389031275241446759040158.get_ovens)`

### `sinks`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L855-L860`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L855-L860) (6 LOC)

```python
def sinks(world: World) -> list[Sink]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Sink]` — Every sink.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:295 (conclusion_30511584820652557323555645212699735534.get_sinks)`

### `cooktops`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L863-L868`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L863-L868) (6 LOC)

```python
def cooktops(world: World) -> list[Cooktop]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Cooktop]` — Every cooktop.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:315 (conclusion_53140626725687000784569602523600018998.get_cooktops)`

### `counter_tops`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L871-L876`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L871-L876) (6 LOC)

```python
def counter_tops(world: World) -> list[CounterTop]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[CounterTop]` — Every worktop.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:335 (conclusion_91766461504596272560719260519280649820.get_counter_tops)`

### `sofas`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L879-L884`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L879-L884) (6 LOC)

```python
def sofas(world: World) -> list[Sofa]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Sofa]` — Every sofa.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:355 (conclusion_64426787522073749385484386687820455248.get_sofas)`

### `walls`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L887-L892`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L887-L892) (6 LOC)

```python
def walls(world: World) -> list[Wall]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Wall]` — Every wall.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:375 (conclusion_127273513110689344453536255694523763442.get_walls)`

### `shelf_layers`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L895-L900`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L895-L900) (6 LOC)

```python
def shelf_layers(world: World) -> list[ShelfLayer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[ShelfLayer]` — Every board that things are stored on.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:395 (conclusion_66825188434526833455942009106856873396.get_shelf_layers)`

### `coffee_machines`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L903-L908`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L903-L908) (6 LOC)

```python
def coffee_machines(world: World) -> list[CoffeeMachine]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[CoffeeMachine]` — Every coffee machine.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:415 (conclusion_129346935101384221720160031395011916810.get_coffee_machines)`

### `tables`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L911-L916`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L911-L916) (6 LOC)

```python
def tables(world: World) -> list[Table]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[Table]` — Every table that is no more specific kind of table.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:475 (conclusion_289159079186754023252507394066467767351.get_tables)`

### `coffee_tables`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L919-L924`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L919-L924) (6 LOC)

```python
def coffee_tables(world: World) -> list[CoffeeTable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[CoffeeTable]` — Every coffee table.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:435 (conclusion_269752152718035292505919835246449120303.get_coffee_tables)`

### `side_tables`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L927-L932`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L927-L932) (6 LOC)

```python
def side_tables(world: World) -> list[SideTable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world to read.

**Returns:** `list[SideTable]` — Every table that stands beside something.

**Implementation Details:**
- Key calls: `_furniture_named_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:455 (conclusion_206298218301184229027724450338144229416.get_side_tables)`

## Classes

### Class `NamedKind`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L88-L130`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L88-L130) | **Bases:** `Enum` | **Class references:** 4 prod, 5 test

A kind a body name can mention.

A compound name mentions more than one: `sink_area_left_drawer` says where the body
is before it says what it is. Every kind that can appear in a name has to be a member
here for `asserted_kind` to work out which one the name settles on, including
the kinds the rules recognise from the joints rather than from a name.

> **Note:** `Handle` is deliberately absent, because a handle is recognised
    entirely from how it is jointed. See `handles`.

#### `NamedKind.recognised_from_the_joints`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L116-L123`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L116-L123) (8 LOC)

```python
@classmethod
def recognised_from_the_joints(cls) -> tuple[NamedKind, ...]
```

**Explanation:** The kinds a joint gives away, which a name is therefore never asked to decide.

They still take part in reading a name, so that a name mentioning one of them
settles on it rather than on the furniture it also mentions.

**Returns:** `tuple[NamedKind, ...]` — Returns `(cls.DOOR, cls.DRAWER)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:130 (NamedKind.is_furniture)`

#### `NamedKind.is_furniture`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L126-L130`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L126-L130) (5 LOC)

```python
@property
def is_furniture(self) -> bool
```

**Explanation:** Whether nothing but a name gives this kind away.

**Returns:** `bool` — Returns `self not in self.recognised_from_the_joints()`.

**Implementation Details:**
- Key calls: `self.recognised_from_the_joints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:324 (IsNamedAfterFurniture.__call__)`

### Class `ContainerKind`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L133-L143`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L133-L143) | **Bases:** `Enum` | **Class references:** 7 prod, 2 test

The kinds of container that are more specific than a plain `Cabinet`.

A container is named after its kind either directly or through one of its parts, so
an appliance whose front carries the name is still recognised.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NameMatch`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L174-L192`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L174-L192) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

What a body's name says about one kind.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `AnnotationKind` | *(required)* | The kind the name mentions. |
| `covered_words` | `int` | *(required)* | How many of the name's words the kind accounts for. |
| `last_word_index` | `int` | *(required)* | How far into the name the kind is still being spoken about. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IsNamedAfter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L247-L277`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L247-L277) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Whether the body's name settles on one annotation type rather than on any other kind
it mentions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose name is read. |
| `annotation_type` | `type[SemanticAnnotation]` | *(required)* | The type the name has to settle on. |

#### `IsNamedAfter.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L263-L265`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L263-L265) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `kind is not None and kind.value is self.annotation_type`.

**Implementation Details:**
- Key calls: `asserted_kind`, `_name_words`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsNamedAfter._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L268-L277`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L268-L277) (10 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> is named after <annotation type>"*.

**Implementation Details:**
- Key calls: `predicate_clause`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `NamesARecognisedKind`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L281-L304`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L281-L304) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Whether the body's name claims one of the kinds the rules recognise by name.

A body whose name claims none of them is left to be decided by how it is jointed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose name is read. |

#### `NamesARecognisedKind.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L293-L294`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L293-L294) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `asserted_kind(_name_words(self.body), NamedKind) is not None`.

**Implementation Details:**
- Key calls: `asserted_kind`, `_name_words`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NamesARecognisedKind._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L297-L304`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L297-L304) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> names a recognised kind"*.

**Implementation Details:**
- Key calls: `predicate_clause`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `IsNamedAfterFurniture`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L308-L334`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L308-L334) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Whether the body's name claims a kind of furniture.

Nothing about how a body is jointed tells a shelf board mounted inside a drawer
apart from the drawer's handle, so a body the model calls furniture is left to the
rules that go by name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose name is read. |

#### `IsNamedAfterFurniture.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L322-L324`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L322-L324) (3 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `kind is not None and kind.is_furniture`.

**Implementation Details:**
- Key calls: `asserted_kind`, `_name_words`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsNamedAfterFurniture._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L327-L334`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L327-L334) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> is named after furniture"*.

**Implementation Details:**
- Key calls: `predicate_clause`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `NamedContainerKind`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L338-L368`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L338-L368) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 3 test

The kind of container the names give away - the body's own and those of its parts -
or `None` when none of them names a kind more specific than a cabinet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose branch is read. |

#### `NamedContainerKind.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L349-L356`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L349-L356) (8 LOC)

```python
def __call__(self) -> ContainerKind | None
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `ContainerKind | None`

**Implementation Details:**
- Key calls: `self.body._world.get_kinematic_structure_entities_of_branch`, `asserted_kind`, `_name_words`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NamedContainerKind._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L359-L368`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L359-L368) (10 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The noun phrase *"the named container kind of <body>"*.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `IsPartOfARobot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L375-L412`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L375-L412) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 0 test

Whether the body belongs to a robot rather than to the environment.

A robot is jointed exactly like furniture - a gripper finger slides as a drawer does,
an arm link swings as a door does, and the link bolted to it looks like the handle
that opens it - so without this a robot's own links would be annotated as furniture
and its kinematic chain rewired around the joints that inserts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose ancestry is walked. |

#### `IsPartOfARobot.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L390-L402`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L390-L402) (13 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.body._world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsPartOfARobot._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L405-L412`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L405-L412) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> is part of a robot"*.

**Implementation Details:**
- Key calls: `predicate_clause`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `HasCollisionGeometry`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L419-L443`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L419-L443) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 0 test

Whether the body carries collision geometry of its own.

World models use a body without geometry to carry a joint and nothing else, so it is
part of the mechanism rather than something that can be annotated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose geometry is read. |

#### `HasCollisionGeometry.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L432-L433`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L432-L433) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.body.has_collision()`.

**Implementation Details:**
- Key calls: `self.body.has_collision`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `HasCollisionGeometry._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L436-L443`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L436-L443) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> has collision geometry"*.

**Implementation Details:**
- Key calls: `predicate_clause`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `HasAnotherAnnotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L450-L497`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L450-L497) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Whether something other than one annotation type has been annotated on the body.

An object put away in a drawer is jointed exactly as a handle is, so a body whose
identity the world already holds keeps it instead of being claimed by a rule that
only looks at the joints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose identity is looked up. |
| `annotation_type` | `type[SemanticAnnotation]` | *(required)* | The type being inferred, which therefore does not count as another one. |
| `annotations` | `Sequence[SemanticAnnotation]` | *(required)* | The annotations to look the body up in. |

#### `HasAnotherAnnotation.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L474-L480`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L474-L480) (7 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `any((annotation.root is self.body for annotation in self.annotations if isinstance(annotation, HasRootKinematicStructureEntity) and (not isinstance(annotation, self.annotation_type`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `HasAnotherAnnotation._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L483-L497`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L483-L497) (15 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> has an annotation besides <annotation type>"*, which names the annotations it was looked up in no more than the rule does.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `HoldsOpenableParts`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L565-L599`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L565-L599) | **Bases:** `Predicate` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Whether anything opens out of the body, which is what makes it a container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body the parts are looked for on. |
| `annotations` | `Sequence[SemanticAnnotation]` | *(required)* | The annotations inferred so far, which the parts are looked up in. |

#### `HoldsOpenableParts.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L580-L584`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L580-L584) (5 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `bool(_parts_held_by(self.body, self.annotations, Drawer) or _parts_held_by(self.body, self.annotations, Door))`.

**Implementation Details:**
- Key calls: `bool`, `_parts_held_by`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `HoldsOpenableParts._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:L587-L599`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py#L587-L599) (13 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<body> holds openable parts"*, which names the annotations it looked them up in no more than the rule does.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Verb`, `Noun.bare`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
