[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.world_entity_rebinding`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py) (120 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WorldEntityRebinding`, a memoized recursive graph walker that rebinds arbitrary dataclass/container structures built against one `World` onto the matching `WorldEntityWithID` instances of another `World`.

> **Module docstring:** Rebinding objects built against one world onto the world entities of another.

## Contents

- **Classes:** [`WorldEntityRebinding`](#class-worldentityrebinding) (4 methods)

## Classes

### Class `WorldEntityRebinding`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:L26-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py#L26-L120) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One rebinding of objects onto the world entities of `world`.

Remembers what each object it reached was rebound into, so every object is rebound
once however often, and through however many cycles, it is reached.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world whose own entities the rebound objects refer to. |
| `rebound` | `dict[int, Any]` | `field(default_factory=dict)` | What each object already reached was rebound into, by the id of that object.  Doubles as the memo of the deep copies made on the way, so an object first reached by one of them is not copied a second time either. |

#### `WorldEntityRebinding.rebind`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:L47-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py#L47-L66) (20 LOC)

```python
def rebind(self, obj: RelocatableType) -> RelocatableType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `obj`: `RelocatableType` — The object to rebind, or a value containing world entities.

**Returns:** `RelocatableType` — The equivalent of `obj` referring to `world`, as described in `World.rebind_world_entities`.

**Implementation Details:**
- Recursive implementation.
- Key calls: `id`, `isinstance`, `type(obj)`, `type`, `self.rebind`, `obj.items`, `deepcopy`, `self._is_walked_dataclass`, `self._rebound_dataclass`, `self._rebound_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1790 (World.rebind_world_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:114 (WorldEntityRebinding._rebound_dataclass)`

#### `WorldEntityRebinding._rebound_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:L68-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py#L68-L84) (17 LOC)

```python
def _rebound_entity(self, entity: WorldEntityWithID) -> WorldEntityWithID
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `WorldEntityWithID` — The entity to look up.

**Returns:** `WorldEntityWithID` — `world`'s own instance of `entity`, or `entity` itself if `world` does not contain it.

**Implementation Details:**
- Key calls: `WorldEntityWithIDBelongsToAnotherWorld`, `self.world.get_world_entity_with_id_by_id`
- Raises: `WorldEntityWithIDBelongsToAnotherWorld` (If `world`'s lookup answers with an entity that reports belonging elsewhere.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:54 (WorldEntityRebinding.rebind)`

#### `WorldEntityRebinding._is_walked_dataclass`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:L87-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py#L87-L97) (11 LOC)

```python
@staticmethod
def _is_walked_dataclass(obj: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `obj`: `Any` — The object to rebind.

**Returns:** `bool` — Whether `obj` is a dataclass instance whose fields are rebound one by one, rather than one whose type says itself how it is deep-copied.

**Implementation Details:**
- Key calls: `is_dataclass`, `isinstance`, `hasattr`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:57 (WorldEntityRebinding.rebind)`

#### `WorldEntityRebinding._rebound_dataclass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:L99-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py#L99-L120) (22 LOC)

```python
def _rebound_dataclass(self, obj: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `obj`: `Any` — The dataclass instance to rebind.

**Returns:** `Any` — A copy of `obj` with every field rebound, registered before its fields are rebound so a field referring back to it finds it. Attributes that are not fields are deep-copied.

**Implementation Details:**
- Key calls: `hasattr`, `vars(obj).items`, `vars`, `setattr`, `deepcopy`, `fields`, `field_names.add`, `self.rebind`, `getattr`, `set` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity_rebinding.py:58 (WorldEntityRebinding.rebind)`
