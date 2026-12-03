[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.deserialized_object_tracker`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py) (93 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DeserializedObjectTracker[KeyType, TrackedType]`, a generic `SerializationKeywordArgument` carried through nested `from_json` calls to preserve object identity across JSON documents. Deserializers register reconstructed objects by key via `add()` and resolve subsequent references via `get()`/`has()`, with overridable `_has_untracked()` and `_get_untracked()` hooks for external fallback lookup (raising `UntrackedObjectError` by default). Heavily used across `coraplex`, `cramph`, `semantic_digital_twin`, and `robokudo`.

## Contents

- **Classes:** [`DeserializedObjectTracker`](#class-deserializedobjecttracker) (6 methods)

## Classes

### Class `DeserializedObjectTracker`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L16-L93`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L16-L93) | **Bases:** `Generic[KeyType, TrackedType]`, `SubClassSafeGeneric`, `SerializationKeywordArgument` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 9 test

The objects created while deserializing one JSON document, by the key the document
refers to them with.

A document holds an object once for every place that refers to it; resolving each of
these through one tracker turns them back into a single instance. The tracker
travels through nested `from_json` calls in their keyword arguments: the top-level
caller passes `create_kwargs`, and every `_from_json` that creates or needs
a tracked object retrieves the tracker with `from_kwargs`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tracked_objects` | `dict[KeyType, TrackedType]` | `field(default_factory=dict)` | The objects deserialized so far, by their key. |

#### `DeserializedObjectTracker.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L36-L47`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L36-L47) (12 LOC)

```python
@classmethod
def from_kwargs(cls, *, from_json_kwargs: dict[str, Any]) -> Self
```

**Explanation:** Looks up the tracker's unique class-derived key (`cls._keyword()`) inside `from_json_kwargs`, lazily instantiating and storing a fresh `cls()` in the dictionary if absent, and returns the shared tracker instance. Because the dictionary is mutated in place, all sibling and nested `_from_json` calls receiving the same kwargs share one deduplication registry (called across 20 cross-package production sites in `coraplex`, `cramph`, `semantic_digital_twin`, and `robokudo`).

**Contract (Docstring):** Retrieves the tracker from the keyword arguments of a `from_json` call, and
adds a new one to them if there is none, so that calls receiving them share it.

**Parameters:**
- `from_json_kwargs`: `dict[str, Any]` — The keyword arguments of a `from_json` call.

**Returns:** `Self` — The tracker of the document being deserialized.

**Implementation Details:**
- Key calls: `cls`, `cls._keyword`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (20 sites) (cross-pkg: 20, intra-pkg: 2, dynamic: 0, tests: 9)
- Cross-package callers: `coraplex/src/coraplex/perception.py:136 (PerceptionQuery._from_json)`, `cramph/src/cramph/node.py:484 (TransitionCondition._from_json)`, `cramph/src/cramph/node.py:1307 (StatechartNode._from_json)`, `cramph/src/cramph/statechart.py:1213 (Statechart._register_nodes_from_json)`, `cramph/src/cramph/statechart_changes.py:229 (ChangeOfNode._from_json)`, `cramph/src/cramph/statechart_changes.py:359 (ChangeNamingChildren._from_json)` (+14 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1087 (ExpressionGraph._from_json)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1451 (FloatVariable._from_json)`
- Test references: `test/krrood_test/dataset/identified_objects.py:59 (LandmarkReference.resolve)`, `test/krrood_test/dataset/referenced_objects.py:62 (ReaderOwnedElementReference._from_json)`, `test/krrood_test/dataset/shared_references.py:31 (KeyedElement._from_json)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:116 (test_transformation_matrix_json_serialization)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:130 (test_point3_json_serialization)` (+4 more)

#### `DeserializedObjectTracker.add`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L49-L56`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L49-L56) (8 LOC)

```python
def add(self, *, key: KeyType, tracked_object: TrackedType) -> None
```

**Explanation:** Registers a freshly deserialized `tracked_object` in `self.tracked_objects[key]` so subsequent reference lookups for `key` within the same JSON document return the exact same object instance. Used by entity deserializers such as `StatechartNode._from_json` and `WorldEntityWithID._from_json` immediately upon constructing an object with an ID.

**Contract (Docstring):** Makes an object available to every later reference to its key.

**Parameters:**
- `key`: `KeyType` — The key the document refers to the object with.
- `tracked_object`: `TrackedType` — The deserialized object.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 14)
- Cross-package callers: `cramph/src/cramph/node.py:1319 (StatechartNode._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:206 (WorldEntityWithID._track_object_in_from_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:224 (WorldEntityWithID._from_json)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1456 (FloatVariable._from_json)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:117 (test_transformation_matrix_json_serialization)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:118 (test_transformation_matrix_json_serialization)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:131 (test_point3_json_serialization)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:170 (test_an_entity_a_reference_cannot_be_resolved_to_is_named)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:189 (test_a_reference_resolves_to_the_entity_it_names)` (+9 more)

#### `DeserializedObjectTracker.has`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L58-L63`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L58-L63) (6 LOC)

```python
def has(self, *, key: KeyType) -> bool
```

**Explanation:** Checks whether `key` can be resolved by this tracker, returning `True` if `key` is already stored in `self.tracked_objects` or if the subclass hook `self._has_untracked(key=key)` reports an external fallback match.

**Parameters:**
- `key`: `KeyType` — The key the document refers to an object with.

**Returns:** `bool` — Whether `get` finds an object for the key.

**Implementation Details:**
- Key calls: `self._has_untracked`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 5)
- Cross-package callers: `cramph/src/cramph/node.py:1309 (StatechartNode._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:222 (WorldEntityWithID._from_json)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1453 (FloatVariable._from_json)`
- Test references: `test/cramph_test/test_statechart/test_node_lookup_by_id.py:157 (test_a_tracker_finds_a_node_of_its_statechart_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:170 (test_a_tracker_does_not_find_a_node_removed_from_its_statechart)`, `test/krrood_test/dataset/shared_references.py:33 (KeyedElement._from_json)`, `test/krrood_test/test_utils/test_deserialized_object_tracker.py:47 (test_has_is_true_only_after_add)`, `test/krrood_test/test_utils/test_deserialized_object_tracker.py:49 (test_has_is_true_only_after_add)`

#### `DeserializedObjectTracker.get`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L65-L74`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L65-L74) (10 LOC)

```python
def get(self, *, key: KeyType, name: Any=None) -> TrackedType
```

**Explanation:** Returns the object previously registered under `key` in `self.tracked_objects`, or delegates to `self._get_untracked(key=key, name=name)` (which raises `UntrackedObjectError` by default unless overridden by a domain tracker). Heavily used across CRAM (`23` cross-package production call sites) to resolve ID-based references in `coraplex`, `cramph`, and `semantic_digital_twin`.

**Parameters:**
- `key`: `KeyType` — The key the document refers to an object with.
- `name`: `Any` = `None` — The name the reference to the object went by, which says which object was meant when it cannot be found.

**Returns:** `TrackedType` — The object added for the key, or else the one `_get_untracked` finds.

**Implementation Details:**
- Key calls: `self._get_untracked`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (23 sites) (cross-pkg: 23, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/perception.py:140 (PerceptionQuery._from_json)`, `cramph/src/cramph/node.py:494 (TransitionCondition._from_json)`, `cramph/src/cramph/node.py:863 (ConditionVariableReference.resolve)`, `cramph/src/cramph/node.py:1310 (StatechartNode._from_json)`, `cramph/src/cramph/statechart_changes.py:230 (ChangeOfNode._from_json)`, `cramph/src/cramph/statechart_changes.py:363 (ChangeNamingChildren._from_json)` (+17 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1454 (FloatVariable._from_json)`
- Test references: `test/cramph_test/test_statechart/test_node_lookup_by_id.py:158 (test_a_tracker_finds_a_node_of_its_statechart_by_its_id)`, `test/cramph_test/test_statechart/test_node_lookup_by_id.py:172 (test_a_tracker_does_not_find_a_node_removed_from_its_statechart)`

#### `DeserializedObjectTracker._has_untracked`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L76-L81`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L76-L81) (6 LOC)

```python
def _has_untracked(self, *, key: KeyType) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `KeyType` — A key no object was added for.

**Returns:** `bool` — Whether `_get_untracked` finds an object for the key.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.DeserializedNodeTracker._has_untracked`, `krrood.symbolic_math.symbolic_math.FloatVariableTracker._has_untracked`, `semantic_digital_twin.adapters.world_entity_kwargs_tracker.WorldEntityWithIDKwargsTracker._has_untracked`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:63 (DeserializedObjectTracker.has)`

#### `DeserializedObjectTracker._get_untracked`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:L83-L93`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py#L83-L93) (11 LOC)

```python
def _get_untracked(self, *, key: KeyType, name: Any=None) -> TrackedType
```

**Explanation:** Finds an object that was not deserialized from the document, for trackers that
know another source of objects.

**Parameters:**
- `key`: `KeyType` — A key no object was added for.
- `name`: `Any` = `None` — The name the reference to the object went by.

**Returns:** `TrackedType` — The object for the key.

**Implementation Details:**
- Key calls: `UntrackedObjectError`
- Raises: `UntrackedObjectError` (If there is no such object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.DeserializedNodeTracker._get_untracked`, `krrood.symbolic_math.symbolic_math.FloatVariableTracker._get_untracked`, `semantic_digital_twin.adapters.world_entity_kwargs_tracker.WorldEntityWithIDKwargsTracker._get_untracked`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:74 (DeserializedObjectTracker.get)`
