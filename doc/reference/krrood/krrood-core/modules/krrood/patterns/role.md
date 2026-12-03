[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.role`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py) (325 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 19 total functions/methods (16 active, 1 test-only, 2 unreferenced)

## Overview

Implements CRAM's pure-composition Role design pattern via `Role(Symbol, Generic[T], SubClassSafeGeneric)`. A `Role` wraps an underlying `role_taker: T` without conflating identity (`__eq__` is strict `is`), delegates undeclared attribute reads to `role_taker` while guarding against accidental delegation of `@factory_method` constructors (`DelegatedFactoryMethodError`), restricts attribute writes to its own declared fields or private names (`RoleAttributeNotDeclaredError`), registers itself transitively in `_role_registry` on initialization, and provides membership and semantic-identity queries (`has_role`, `roles_for`, `is_same_semantic_entity`, `root_persistent_entity`, `all_role_takers`).

> **Module docstring:** The Role design pattern: objects that extend another object for one context.

## Contents

- **Classes:** [`Role`](#class-role) (18 methods)

## Classes

### Class `Role`

**Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L27-L325`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L27-L325) | **Bases:** `Symbol`, `Generic[T]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 23 prod, 50 test

Context-specific attributes and behaviour added to an existing object, the *role taker*,
without changing the taker's identity: a role is never equal to its taker. An
undeclared attribute is read from the taker, and assigning one raises
`krrood.patterns.exceptions.RoleAttributeNotDeclaredError`.

>>> from dataclasses import dataclass
>>> @dataclass(unsafe_hash=True)
... class Person:
...     name: str
>>> @dataclass(eq=False)
... class Student(Role[Person]):
...     major: str = ""
>>> person = Person(name="Alice")
>>> student = Student(role_taker=person)
>>> student.name is person.name
True
>>> person == student
False
>>> person is student
False
>>> len({person, student})
2
>>> Role.is_same_semantic_entity(first_entity=person, second_entity=student)
True

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_cache_instances_` | `ClassVar[bool]` | `False` | Roles are not cached as instances in the :class:`SymbolGraph <krrood.symbol_graph.symbol_graph.SymbolGraph>`. Membership queries use `_role_registry` and persistence uses the role's own ORM mapping, so a role need not be a graph node. Role classes still take part in the class diagram and ORM through `Symbol` subclassing.  A subclass that needs its instances enumerable through the SymbolGraph (for example to match an entity-query-language query) may override this to `True` for itself; the override applies to that subclass and its descendants and does not affect membership queries. |
| `_role_registry` | `ClassVar[RoleRegistry]` | `RoleRegistry()` | Inverse index from takers to roles, shared by all role types, that backs the membership queries (`has_role`, `roles_for`).  Replace it with a fresh `RoleRegistry` to isolate state. |
| `role_taker` | `T` | `field(kw_only=True)` | The role taker instance wrapped by this role.  Keyword-only and required: constructing a role always passes the taker explicitly as `role_taker=...`. Reading an undeclared attribute delegates to this taker; assigning `role_taker` rebinds the underlying entity. |

#### `Role.role_taker_field_name`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L87-L92`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L87-L92) (6 LOC)

```python
@classmethod
def role_taker_field_name(cls) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The name of the field that holds the role taker instance.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:481 (WrappedField.is_role_taker)`

#### `Role.get_role_taker_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L95-L110`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L95-L110) (16 LOC)

```python
@classmethod
def get_role_taker_type(cls) -> type[T]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[T]` — The concrete type of this role's role taker.

**Implementation Details:**
- Key calls: `isinstance`, `ValueError`, `eval`, `get_generic_type_parameters`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role.py:120 (Role.get_root_role_taker_type)`, `krrood/krrood-core/src/krrood/patterns/role.py:130 (Role.is_role_for)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:435 (test_aggregation_statistic_role_taker_type_is_the_bound_domain_type)`

#### `Role.get_root_role_taker_type`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L114-L121`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L114-L121) (8 LOC)

```python
@classmethod
@lru_cache
def get_root_role_taker_type(cls) -> type[T]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[T]` — The type of the non-role entity at the bottom of this role's taker chain.

**Implementation Details:**
- Key calls: `issubclass`, `current_cls.get_role_taker_type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Role.is_role_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L124-L135`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L124-L135) (12 LOC)

```python
@classmethod
def is_role_for(cls, *, taker_classes: tuple[type, ...]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `taker_classes`: `tuple[type, ...]` — The classes to check against.

**Returns:** `bool` — Whether this role is a role for any of *taker_classes*: its role takers, or those of any role along its taker chain, are of a subclass of one.

**Implementation Details:**
- Key calls: `issubclass`, `taker_type.is_role_for`, `cls.get_role_taker_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:93 (IsSubClassOrRole.holds)`
- Test references: `test/krrood_test/test_patterns/test_is_role_for.py:25 (test_a_role_for_a_class_is_a_role_for_the_class_itself)`, `test/krrood_test/test_patterns/test_is_role_for.py:32 (test_a_role_for_a_subclass_is_a_role_for_its_superclass)`, `test/krrood_test/test_patterns/test_is_role_for.py:39 (test_a_role_for_a_class_is_not_one_for_an_unrelated_class)`, `test/krrood_test/test_patterns/test_is_role_for.py:46 (test_a_role_is_one_for_a_tuple_when_it_is_one_for_any_member)`, `test/krrood_test/test_patterns/test_is_role_for.py:56 (test_a_role_taken_by_a_role_is_one_for_that_role)` (+2 more)

#### `Role.root_persistent_entity`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L138-L145`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L138-L145) (8 LOC)

```python
@property
def root_persistent_entity(self) -> Any
```

**Explanation:** Read-only property returning `current`.

**Returns:** `Any` — The non-role entity at the bottom of this role's taker chain.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/role.py:296 (Role.is_same_semantic_entity)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:157 (PropertyDescriptorRelation.objects_of_individual)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:423 (test_aggregation_statistic_is_a_distinct_object_from_its_domain_object)`, `test/krrood_test/test_patterns/test_role.py:338 (test_factory_method_still_callable_on_taker_and_root_persistent_entity)`

#### `Role.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L147-L152`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L147-L152) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that cooperatively forwards to `super().__post_init__()` when defined by a base class (such as `SubClassSafeGeneric` or mixins) and then registers `self` in `type(self)._role_registry.register(role=self)`. Ensures every newly constructed `Role` instance is immediately discoverable via `Role.has_role` and `Role.roles_for` across its entire taker chain.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `type(self)._role_registry.register`, `type`, `hasattr`, `super`, `super().__post_init__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Role.__getattr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L154-L175`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L154-L175) (22 LOC)

```python
def __getattr__(self, item: str) -> Any
```

**Explanation:** Delegate attribute reads that are not role-native to the role taker.

`__getattr__` only runs when normal attribute lookup fails, so role-native
attributes never reach here.

**Parameters:**
- `item`: `str` — The attribute name being read.

**Returns:** `Any` — The attribute value taken from the role taker.

**Implementation Details:**
- Key calls: `getattr`, `isinstance`, `is_factory_method`, `type`, `self._delegated_factory_guard`, `object.__getattribute__`, `AttributeError`, `type(self).role_taker_field_name`
- Raises: `AttributeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Role._delegated_factory_guard`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L177-L196`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L177-L196) (20 LOC)

```python
def _delegated_factory_guard(self, *, role_taker: T, item: str)
```

**Explanation:** Build a callable that refuses to run a role-taker factory method delegated
through a role.

**Parameters:**
- `role_taker`: `T` — The role taker that declares the factory method.
- `item`: `str` — The name of the factory method.

**Returns:** A callable that raises `DelegatedFactoryMethodError` when invoked.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role.py:174 (Role.__getattr__)`

##### `Role._delegated_factory_guard.<locals>.guard`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L188-L193`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L188-L193) (6 LOC)

```python
def guard(*args: Any, **kwargs: Any)
```

**Explanation:** Callable returned by `Role._delegated_factory_guard` whenever code reads a `@factory_method` attribute from a `Role` that belongs to its underlying `role_taker`. Calling it unconditionally raises `DelegatedFactoryMethodError(role_type=type(self), taker_type=type(role_taker), method_name=item)` so callers never silently construct an unwrapped role taker and drop the role.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Implementation Details:**
- Key calls: `DelegatedFactoryMethodError`, `type`
- Raises: `DelegatedFactoryMethodError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_delegated_factory_guard` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Role._declared_field_names`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L200-L204`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L200-L204) (5 LOC)

```python
@classmethod
@lru_cache
def _declared_field_names(cls) -> tuple[str, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[str, ...]` — The names of the dataclass fields declared on the role class.

**Implementation Details:**
- Key calls: `tuple`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/role.py:220 (Role.__setattr__)`

#### `Role.__setattr__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L206-L223`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L206-L223) (18 LOC)

```python
def __setattr__(self, key: str, value: Any) -> None
```

**Explanation:** Set an attribute on the role itself; assignment never modifies the role taker.

Only the role's own declared fields and private (underscore-prefixed) attributes
may be assigned. Any other name raises `RoleAttributeNotDeclaredError`,
so a write cannot silently shadow a role-taker attribute. To change the role
taker, assign through `role_taker`.

**Parameters:**
- `key`: `str` — The attribute name being set.
- `value`: `Any` — The value to set.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `RoleAttributeNotDeclaredError`, `type`, `key.startswith`, `type(self)._declared_field_names`, `super().__setattr__`, `super`
- Raises: `RoleAttributeNotDeclaredError` (If *key* is neither a declared field nor private.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/caching.py:212 (MemoizationCache.attach)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:108 (DomainObjectFinisher._finish_association_collections)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:135 (DomainObjectFinisher._restore_container_types)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:148 (ObjectInheritingFromAlternativeMapping.copy_inherited_attributes)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:274 (FromDataAccessObjectState.resolve_alternative_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:340 (FromDataAccessObjectState.allocate_and_memoize)` (+7 more)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:422 (test_ansi_formatter_wrap_link_osc8_enabled)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:433 (test_ansi_formatter_wrap_link_osc8_disabled_returns_text)`

#### `Role.has_role`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L226-L236`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L226-L236) (11 LOC)

```python
@classmethod
def has_role(cls, *, role_taker: T, role_types: type[Role] | tuple[type[Role], ...]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `role_taker`: `T` — The role taker instance to query.
- `role_types`: `type[Role] | tuple[type[Role], ...]` — The type or tuple of types of roles to check for.

**Returns:** `bool` — Whether the role taker has any of the given role type(s).

**Implementation Details:**
- Key calls: `any`, `cls.yield_taker_roles_of_type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_patterns/test_role.py:91 (test_role_is_not_an_instance_of_its_taker)`, `test/krrood_test/test_patterns/test_role.py:92 (test_role_is_not_an_instance_of_its_taker)`, `test/krrood_test/test_patterns/test_role.py:250 (test_has_role)`, `test/krrood_test/test_patterns/test_role.py:251 (test_has_role)`, `test/krrood_test/test_patterns/test_role.py:252 (test_has_role)` (+4 more)

#### `Role.roles_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L239-L250`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L239-L250) (12 LOC)

```python
@classmethod
def roles_for(cls, *, role_taker: T, role_type: type[Role] | None=None) -> list[Role]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `role_taker`: `T` — The role taker instance to query.
- `role_type`: `type[Role] | None` = `None` — The type of roles to check for.

**Returns:** `list[Role]` — All roles of the given type for the role taker instance.

**Implementation Details:**
- Key calls: `list`, `cls.yield_taker_roles_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 17)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:159 (PropertyDescriptorRelation.objects_of_individual)`
- Test references: `test/krrood_test/test_eql/test_backends.py:665 (test_a_sampled_row_is_a_role_of_the_operation_result_of_its_bindings)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:412 (test_aggregation_statistic_is_a_role_of_its_domain_object)`, `test/krrood_test/test_patterns/test_role.py:98 (test_role_native_attr_accessible_from_roles_dict)`, `test/krrood_test/test_patterns/test_role.py:99 (test_role_native_attr_accessible_from_roles_dict)`, `test/krrood_test/test_patterns/test_role.py:120 (test_getting_and_setting_attribute_between_sibling_roles)` (+12 more)

#### `Role.role_taker_roles`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L253-L257`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L253-L257) (5 LOC)

```python
@property
def role_taker_roles(self) -> list[Role]
```

**Explanation:** Read-only property returning `self.get_taker_roles_of_type(role_taker=self.role_taker, role_type=Role)`.

**Returns:** `list[Role]` — All roles of this role's role taker instance.

**Implementation Details:**
- Key calls: `self.get_taker_roles_of_type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Role.get_taker_roles_of_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L260-L270`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L260-L270) (11 LOC)

```python
@classmethod
def get_taker_roles_of_type(cls, *, role_taker: T, role_type: type[Role[T]]) -> list[Role[T]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `role_taker`: `T` — The role taker instance to query.
- `role_type`: `type[Role[T]]` — The type of roles to return.

**Returns:** `list[Role[T]]` — All roles of the given type for the role taker instance.

**Implementation Details:**
- Key calls: `list`, `cls.yield_taker_roles_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role.py:257 (Role.role_taker_roles)`
- Test references: `test/krrood_test/test_patterns/test_role.py:263 (test_get_roles_of_type)`, `test/krrood_test/test_patterns/test_role.py:267 (test_get_roles_of_type)`, `test/krrood_test/test_patterns/test_role.py:273 (test_get_roles_of_type)`, `test/krrood_test/test_patterns/test_role.py:277 (test_get_roles_of_type)`

#### `Role.yield_taker_roles_of_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L273-L285`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L273-L285) (13 LOC)

```python
@classmethod
def yield_taker_roles_of_type(cls, *, role_taker: T, role_types: type[Role[T]] | tuple[type[Role[T]], ...]) -> Iterator[Role[T]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `role_taker`: `T` — The role taker instance to query.
- `role_types`: `type[Role[T]] | tuple[type[Role[T]], ...]` — The type or tuple of types of roles to yield.

**Returns:** `Iterator[Role[T]]` — All roles of the given type(s) for the role taker instance.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `cls._role_registry.roles_of`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role.py:235 (Role.has_role)`, `krrood/krrood-core/src/krrood/patterns/role.py:249 (Role.roles_for)`, `krrood/krrood-core/src/krrood/patterns/role.py:269 (Role.get_taker_roles_of_type)`

#### `Role.is_same_semantic_entity`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L288-L299`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L288-L299) (12 LOC)

```python
@staticmethod
def is_same_semantic_entity(*, first_entity: Any, second_entity: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first_entity`: `Any` — A role or any other object.
- `second_entity`: `Any` — A role or any other object.

**Returns:** `bool` — Whether both resolve to the same object, a role resolving to its `root_persistent_entity` and any other object to itself.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 13)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:43 (IsSameSemanticEntity.__call__)`
- Test references: `test/krrood_test/test_patterns/test_role.py:159 (test_roles_are_distinct_objects_but_share_same_entity)`, `test/krrood_test/test_patterns/test_role.py:160 (test_roles_are_distinct_objects_but_share_same_entity)`, `test/krrood_test/test_patterns/test_role.py:161 (test_roles_are_distinct_objects_but_share_same_entity)`, `test/krrood_test/test_patterns/test_role.py:162 (test_roles_are_distinct_objects_but_share_same_entity)`, `test/krrood_test/test_patterns/test_role.py:181 (test_multiple_roles_of_same_type_on_same_taker)` (+8 more)

#### `Role.all_role_takers`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L302-L312`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L302-L312) (11 LOC)

```python
@property
def all_role_takers(self) -> list[Any]
```

**Explanation:** Read-only property returning `takers`.

**Returns:** `list[Any]` — This role's taker and every transitive taker beneath it, ending at the root entity.

**Implementation Details:**
- Key calls: `takers.append`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role_registry.py:43 (RoleRegistry.register)`
- Test references: `test/krrood_test/test_patterns/test_role.py:228 (test_mappings_between_roles_and_role_takers)`, `test/krrood_test/test_patterns/test_role.py:231 (test_mappings_between_roles_and_role_takers)`, `test/krrood_test/test_patterns/test_role.py:236 (test_mappings_between_roles_and_role_takers)`, `test/krrood_test/test_patterns/test_role.py:239 (test_mappings_between_roles_and_role_takers)`

#### `Role.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/role.py:L314-L319`](../../../../../../../krrood/krrood-core/src/krrood/patterns/role.py#L314-L319) (6 LOC)

```python
def __eq__(self, other: Any) -> bool
```

**Explanation:** A role is equal only to itself (identity), never to its taker; "same underlying
entity?" is answered by `is_same_semantic_entity` instead.

**Parameters:**
- `other`: `Any`

**Returns:** `bool` — Returns `self is other`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
