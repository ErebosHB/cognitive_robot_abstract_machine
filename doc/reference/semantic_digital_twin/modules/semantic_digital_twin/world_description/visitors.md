[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.visitors`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py) (53 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (2 active, 0 test-only, 3 unreferenced)

## Overview

Provides `rustworkx` graph traversal visitors (`CollisionBodyCollector`, `ConnectionCollector`) for collecting bodies with collision geometry or connections while walking the kinematic DAG.

## Contents

- **Classes:** [`CollisionBodyCollector`](#class-collisionbodycollector) (3 methods), [`ConnectionCollector`](#class-connectioncollector) (2 methods)

## Classes

### Class `CollisionBodyCollector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L13-L37`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L13-L37) | **Bases:** `rx.visit.DFSVisitor` | **Class references:** 2 prod, 0 test

Collects all bodies with collision geometries in the kinematic structure of the
world.

#### `CollisionBodyCollector.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L19-L21`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L19-L21) (3 LOC)

```python
def __init__(self, world: World)
```

**Explanation:** Initializes a kinematic-tree visitor bound to `world` with an empty `self.bodies` list to accumulate bodies with collision geometry during traversal.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Mutates state: `self.bodies`, `self.world`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionBodyCollector.discover_vertex`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L23-L29`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L23-L29) (7 LOC)

```python
def discover_vertex(self, node_index: int, time: int) -> None
```

**Explanation:** Called for each vertex during DFS traversal.

**Parameters:**
- `node_index`: `int`
- `time`: `int`

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `body.has_collision`, `self.bodies.append`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionBodyCollector.tree_edge`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L31-L37`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L31-L37) (7 LOC)

```python
def tree_edge(self, args: tuple[int, int, Connection]) -> None
```

**Explanation:** Called for each tree edge during DFS traversal.

**Parameters:**
- `args`: `tuple[int, int, Connection]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `rx.visit.PruneSearch`
- Raises: `rx.visit.PruneSearch`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ConnectionCollector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L40-L53`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L40-L53) | **Bases:** `rx.visit.DFSVisitor` | **Class references:** 2 prod, 0 test

Collects all connections in the kinematic structure of the world.

#### `ConnectionCollector.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L45-L47`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L45-L47) (3 LOC)

```python
def __init__(self, world: World)
```

**Explanation:** Initializes a kinematic-tree visitor bound to `world` with an empty `self.connections` list to collect traversed connections.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Mutates state: `self.connections`, `self.world`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ConnectionCollector.tree_edge`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L49-L53`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py#L49-L53) (5 LOC)

```python
def tree_edge(self, edge: tuple[int, int, Connection])
```

**Explanation:** Called for each tree edge during DFS traversal.

**Parameters:**
- `edge`: `tuple[int, int, Connection]`

**Implementation Details:**
- Key calls: `self.connections.append`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
