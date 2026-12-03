[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.role_registry`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/role_registry.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role_registry.py) (82 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RoleRegistry`, the runtime inverse index mapping each role taker's `id(role_taker)` to weak references of all `Role` instances layered directly or transitively above it. Uses `weakref.ref` for roles and `weakref.finalize` on takers to prune dead roles on read and drop buckets automatically upon garbage collection without keeping entities alive or conflating value-equal objects.

## Contents

- **Classes:** [`RoleRegistry`](#class-roleregistry) (3 methods)

## Classes

### Class `RoleRegistry`

**Source:** [`krrood/krrood-core/src/krrood/patterns/role_registry.py:L14-L82`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role_registry.py#L14-L82) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Runtime inverse index from a role taker to the roles attached to it.

Roles use pure composition: a role references its taker, but a taker holds no reference
back to its roles. This index maintains that reverse direction so a membership query
("which roles does this entity have?") can be answered without the taker knowing about
roles.

Entries are held weakly and keyed by taker identity, so the index never keeps a role or a
taker alive and never conflates two distinct takers that happen to compare equal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_roles_by_taker_identity` | `dict[int, list[ReferenceType[Role]]]` | `field(default_factory=dict)` | Maps the identity of a taker to weak references to the roles attached to it. |

#### `RoleRegistry.register`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role_registry.py:L34-L44`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role_registry.py#L34-L44) (11 LOC)

```python
def register(self, *, role: Role) -> None
```

**Explanation:** Indexes a `role` instance under every entity returned by `role.all_role_takers` by calling `self._index_role_under_taker(role=role, role_taker=role_taker)`. Registering across the entire transitive taker chain (not just the immediate taker) allows queries against a root persistent entity to find roles layered multiple levels above it.

**Contract (Docstring):** Index *role* under every taker in its taker chain.

Indexing under the whole chain, rather than only the immediate taker, lets a
query from any entity in the chain find the roles layered above it.

**Parameters:**
- `role`: `Role` — The role to index.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._index_role_under_taker`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/role.py:152 (Role.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:136 (MeshFileStorage.__post_init__)`
- Test references: `test/krrood_test/test_patterns/test_role_registry.py:38 (test_a_registered_role_is_retrievable_by_its_taker)`, `test/krrood_test/test_patterns/test_role_registry.py:49 (test_a_role_is_retrievable_by_every_taker_in_its_chain)`, `test/krrood_test/test_patterns/test_role_registry.py:62 (test_roles_are_keyed_by_taker_identity_not_equality)`, `test/krrood_test/test_patterns/test_role_registry.py:72 (test_dead_roles_are_pruned_from_the_index)`

#### `RoleRegistry.roles_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role_registry.py:L46-L62`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role_registry.py#L46-L62) (17 LOC)

```python
def roles_of(self, *, role_taker: Any) -> Iterator[Role]
```

**Explanation:** Yield the live roles attached to *role_taker* directly or transitively.

Dead weak references are pruned from the taker's bucket as a side effect of
reading it.

**Parameters:**
- `role_taker`: `Any` — The taker to query.

**Returns:** `Iterator[Role]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `weakref.ref`, `reference`, `self._roles_by_taker_identity.get`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/role.py:283 (Role.yield_taker_roles_of_type)`
- Test references: `test/krrood_test/test_patterns/test_role_registry.py:40 (test_a_registered_role_is_retrievable_by_its_taker)`, `test/krrood_test/test_patterns/test_role_registry.py:51 (test_a_role_is_retrievable_by_every_taker_in_its_chain)`, `test/krrood_test/test_patterns/test_role_registry.py:52 (test_a_role_is_retrievable_by_every_taker_in_its_chain)`, `test/krrood_test/test_patterns/test_role_registry.py:64 (test_roles_are_keyed_by_taker_identity_not_equality)`, `test/krrood_test/test_patterns/test_role_registry.py:65 (test_roles_are_keyed_by_taker_identity_not_equality)` (+3 more)

#### `RoleRegistry._index_role_under_taker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role_registry.py:L64-L82`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role_registry.py#L64-L82) (19 LOC)

```python
def _index_role_under_taker(self, *, role: Role, role_taker: Any) -> None
```

**Explanation:** Add *role* to the bucket of *role_taker*, creating the bucket on first use.

A finalizer drops the bucket when the taker is garbage collected, so a later
object that reuses the taker's identity never inherits stale roles.

**Parameters:**
- `role`: `Role` — The role to index.
- `role_taker`: `Any` — The taker to index it under.

**Returns:** `None`

**Implementation Details:**
- Key calls: `bucket.append`, `weakref.ref`, `weakref.finalize`, `self._roles_by_taker_identity.get`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role_registry.py:44 (RoleRegistry.register)`
