[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.property_descriptor.monitored_container`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py) (257 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 3 classes, 0 top-level functions, 24 total functions/methods (18 active, 0 test-only, 6 unreferenced)

## Overview

Implements `MonitoredContainer` and concrete subclasses `MonitoredList` and `MonitoredSet` that automatically register themselves in `monitored_type_map` via `__init_subclass__`. Intercepts container mutations (`append`, `extend`, `insert`, `__setitem__`, `add`, `update`), holds a weak reference to the owning `Symbol`, wraps inferred items in weak references with auto-removal callbacks, and delegates relation recording and OWL implication inference to the attached `PropertyDescriptor`.

## Contents

- **Classes:** [`MonitoredContainer`](#class-monitoredcontainer) (10 methods), [`MonitoredList`](#class-monitoredlist) (8 methods), [`MonitoredSet`](#class-monitoredset) (6 methods)

## Classes

### Class `MonitoredContainer`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L27-L181`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L27-L181) | **Bases:** `Generic[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, init=False)` | **Class references:** 10 prod, 0 test

A container abstract class to be inherited from for specific container types to invoke the on-add
callback of the descriptor. This is used by the
`krrood.ontomatic.property_descriptor.PropertyDescriptor` to apply
implicit inferences.

For example like here, the Set[Person] will be internally replaced with a MonitoredSet[Person] by the
descriptor, this allows for catching additions/insertions/removals to the Set and applying implicit inferences:
>>> from krrood.symbol_graph.symbol_graph import Symbol
>>> from dataclasses import dataclass, field
>>> from typing_extensions import Set
>>> from krrood.ontomatic.property_descriptor.property_descriptor import PropertyDescriptor
...
>>> @dataclass
>>> class Person(Symbol):
>>>     name: str
...
>>> @dataclass
>>> class Company(Symbol):
>>>     name: str
>>>     members: Set[Person] = field(default_factory=set)
...
>>> @dataclass
>>> class Member(PropertyDescriptor):
>>>     pass
...
>>> Company.members = Member(Company, "members")
>>> company = Company("Company")
>>> person = Person("Person")
>>> company.members.add(person)
>>> assert isinstance(company.members, MonitoredSet)

#### `MonitoredContainer.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L61-L66`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L61-L66) (6 LOC)

```python
def __init_subclass__(cls, **kwargs)
```

**Explanation:** Hook to update the monitored_type_map with the monitored type of the subclass.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `cls._get_monitored_type`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredContainer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L68-L71`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L68-L71) (4 LOC)

```python
def __init__(self, *args, descriptor: PropertyDescriptor, **kwargs)
```

**Explanation:** Initializes a monitored container instance by binding its managing `PropertyDescriptor` to `self._descriptor`, setting `self._owner_ref` to `None` until bound via `_bind_owner`, and forwarding remaining `*args`/`**kwargs` through `super().__init__` to the underlying builtin container (`list` or `set`). Invoked by `PropertyDescriptor._ensure_monitored_type` whenever a descriptor wraps an iterable field.

**Parameters:**
- `*args`
- `descriptor`: `PropertyDescriptor`
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._descriptor`, `self._owner_ref`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredContainer._bind_owner`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L73-L78`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L73-L78) (6 LOC)

```python
def _bind_owner(self, *, owner) -> MonitoredContainer
```

**Explanation:** Bind the owning instance via a weak reference and return self.

**Parameters:**
- `owner`

**Returns:** `MonitoredContainer` — Returns `self`.

**Implementation Details:**
- Mutates state: `self._owner_ref`
- Key calls: `weakref_ref`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:333 (PropertyDescriptor._bind_owner_if_container_type)`

#### `MonitoredContainer._owner`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L81-L85`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L81-L85) (5 LOC)

```python
@property
def _owner(self)
```

**Explanation:** Get the owner instance via the weak reference.

**Returns:** Returns `self._owner_ref() if self._owner_ref is not None else None`.

**Implementation Details:**
- Key calls: `self._owner_ref`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:106 (MonitoredContainer._on_add)`

#### `MonitoredContainer._on_add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L87-L111`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L87-L111) (25 LOC)

```python
def _on_add(self, *, value: Symbol, inferred: bool=False, add_relation_to_the_graph: bool=True) -> Symbol | weakref.ref[Symbol]
```

**Explanation:** Intercepts an element insertion into a `MonitoredContainer` before delegating to the underlying collection. If `inferred` is `True`, wraps `value` in a `weakref.ref` whose finalizer calls `self._remove_item` so garbage-collected inferred symbols do not leak stale references; if an owner is currently bound and `add_relation_to_the_graph` is `True`, invokes `self._descriptor.add_relation_to_the_graph_and_apply_implications` to record the edge in `SymbolGraph` and trigger forward-chained OWL inferences.

**Contract (Docstring):** Call the descriptor on_add with the concrete owner instance.

**Parameters:**
- `value`: `Symbol` — The value to be added to the container
- `inferred`: `bool` = `False` — Whether the value is inferred or not
- `add_relation_to_the_graph`: `bool` = `True` — Whether to add the relation to the graph or not.

**Returns:** `Symbol | weakref.ref[Symbol]` — The value with a weakref if inferred is True, otherwise the value itself

**Implementation Details:**
- Key calls: `self._descriptor.add_relation_to_the_graph_and_apply_implications`, `weakref.ref`, `self._remove_item`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:204 (MonitoredList._add_item)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:212 (MonitoredList.__setitem__)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:216 (MonitoredList.insert)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:246 (MonitoredSet._add_item)`

#### `MonitoredContainer._update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L113-L136`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L113-L136) (24 LOC)

```python
def _update(self, *, value: Symbol, inferred: bool=False, add_relation_to_the_graph: bool=False) -> bool
```

**Explanation:** Only add the value if it is not already in the container.

**Parameters:**
- `value`: `Symbol` — The value to be added to the container
- `inferred`: `bool` = `False` — If the value is inferred or not
- `add_relation_to_the_graph`: `bool` = `False` — Whether to add the relation to the graph or not

**Returns:** `bool` — Whether the value was added or not

**Implementation Details:**
- Key calls: `self._add_item`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:390 (PropertyDescriptor.update_value)`

#### `MonitoredContainer._remove_item`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L139-L146`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L139-L146) (8 LOC)

```python
@abstractmethod
def _remove_item(self, *, item)
```

**Explanation:** This method is called when an item is removed from the container.

It should be implemented by subclasses.

**Parameters:**
- `item` — The item to be removed

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredList._remove_item`, `krrood.ontomatic.property_descriptor.monitored_container.MonitoredSet._remove_item`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:105 (MonitoredContainer._on_add)`

#### `MonitoredContainer._add_item`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L149-L166`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L149-L166) (18 LOC)

```python
@abstractmethod
def _add_item(self, *, item: Symbol, inferred: bool=False, add_relation_to_the_graph: bool=True)
```

**Explanation:** This method is called when an item is added to the container.

It should be implemented by subclasses. In addition, this method should call the
descriptor on_add method.

**Parameters:**
- `item`: `Symbol` — The item to be added
- `inferred`: `bool` = `False` — Whether the value is inferred or not
- `add_relation_to_the_graph`: `bool` = `True` — Whether to call the descriptor on_add or not

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredList._add_item`, `krrood.ontomatic.property_descriptor.monitored_container.MonitoredSet._add_item`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:131 (MonitoredContainer._update)`

#### `MonitoredContainer._get_monitored_type`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L170-L174`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L170-L174) (5 LOC)

```python
@classmethod
@abstractmethod
def _get_monitored_type(cls) -> type
```

**Explanation:** Get the monitored container type (i.e., the original container type)

**Returns:** `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredList._get_monitored_type`, `krrood.ontomatic.property_descriptor.monitored_container.MonitoredSet._get_monitored_type`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:66 (MonitoredContainer.__init_subclass__)`

#### `MonitoredContainer._clear`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L177-L181`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L177-L181) (5 LOC)

```python
@abstractmethod
def _clear(self) -> None
```

**Explanation:** Clear the container.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredList._clear`, `krrood.ontomatic.property_descriptor.monitored_container.MonitoredSet._clear`
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:367 (PropertyDescriptor.write)`

### Class `MonitoredList`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L185-L223`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L185-L223) | **Bases:** `MonitoredContainer`, `list` | **Decorators:** `@dataclass(kw_only=True, init=False)` | **Class references:** 0 prod, 0 test

A list that invokes the descriptor on_add for further implicit inferences.

#### `MonitoredList._get_monitored_type`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L191-L192`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L191-L192) (2 LOC)

```python
@classmethod
def _get_monitored_type(cls)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._get_monitored_type`):** Get the monitored container type (i.e., the original container type)

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Returns `list`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._get_monitored_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._get_monitored_type`

#### `MonitoredList.extend`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L194-L196`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L194-L196) (3 LOC)

```python
def extend(self, items)
```

**Explanation:** Overrides `list.extend` to iterate over `items` and insert each element through `self._add_item`, ensuring every appended element passes through `_on_add` and triggers `SymbolGraph` updates and OWL implication rules rather than bypassing descriptor monitoring.

**Parameters:**
- `items`

**Implementation Details:**
- Key calls: `self._add_item`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredList.append`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L198-L199`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L198-L199) (2 LOC)

```python
def append(self, item)
```

**Explanation:** Overrides `list.append` to delegate insertion to `self._add_item(item=item)`, routing the added `Symbol` through `_on_add` so the corresponding `PropertyDescriptorRelation` and its logical implications are recorded before appending to the underlying list.

**Parameters:**
- `item`

**Implementation Details:**
- Key calls: `self._add_item`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredList._add_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L201-L209`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L201-L209) (9 LOC)

```python
def _add_item(self, *, item, inferred: bool=False, add_relation_to_the_graph: bool=True)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._add_item`):** This method is called when an item is added to the container.

It should be implemented by subclasses. In addition, this method should call the
descriptor on_add method.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `item` — The item to be added
- `inferred`: `bool` = `False` — Whether the value is inferred or not
- `add_relation_to_the_graph`: `bool` = `True` — Whether to call the descriptor on_add or not

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().append`, `super`, `self._on_add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._add_item`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:196 (MonitoredList.extend)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:199 (MonitoredList.append)`

#### `MonitoredList.__setitem__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L211-L213`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L211-L213) (3 LOC)

```python
def __setitem__(self, idx, value)
```

**Explanation:** Overrides indexed assignment on `MonitoredList` by first passing `value` through `self._on_add(value=value)` and then delegating to `super().__setitem__(idx, value)`. Ensures index-based replacement records the new relation in `SymbolGraph` and applies descriptor implications.

**Parameters:**
- `idx`
- `value`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__setitem__`, `super`, `self._on_add`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredList.insert`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L215-L217`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L215-L217) (3 LOC)

```python
def insert(self, idx, item)
```

**Explanation:** Overrides `list.insert` to pass `item` through `self._on_add(value=item)` before delegating to `super().insert(idx, item)`, guaranteeing that positional insertions register their `PropertyDescriptorRelation` and trigger ontology inferences.

**Parameters:**
- `idx`
- `item`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().insert`, `super`, `self._on_add`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredList._remove_item`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L219-L220`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L219-L220) (2 LOC)

```python
def _remove_item(self, *, item)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._remove_item`):** This method is called when an item is removed from the container.

It should be implemented by subclasses.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `item` — The item to be removed

**Implementation Details:**
- Key calls: `self.remove`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._remove_item) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._remove_item`

#### `MonitoredList._clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L222-L223`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L222-L223) (2 LOC)

```python
def _clear(self)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._clear`):** Clear the container.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._clear`
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:367 (PropertyDescriptor.write)`

### Class `MonitoredSet`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L227-L257`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L227-L257) | **Bases:** `MonitoredContainer`, `set` | **Decorators:** `@dataclass(kw_only=True, init=False)` | **Class references:** 0 prod, 0 test

A set that invokes the descriptor on_add for further implicit inferences.

#### `MonitoredSet._get_monitored_type`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L233-L234`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L233-L234) (2 LOC)

```python
@classmethod
def _get_monitored_type(cls)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._get_monitored_type`):** Get the monitored container type (i.e., the original container type)

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Returns `set`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._get_monitored_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._get_monitored_type`

#### `MonitoredSet.add`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L236-L237`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L236-L237) (2 LOC)

```python
def add(self, value)
```

**Explanation:** Overrides `set.add` to delegate to `self._add_item(item=value)`, ensuring set insertions invoke `_on_add`, add the relation edge to `SymbolGraph`, and materialize all inverse, symmetric, transitive, superproperty, equivalent, and chain implications.

**Parameters:**
- `value`

**Implementation Details:**
- Key calls: `self._add_item`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredSet.update`

- **Kind:** `method` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L239-L241`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L239-L241) (3 LOC)

```python
def update(self, values)
```

**Explanation:** Overrides `set.update` to iterate over `values` and call `self._add_item(item=value)` for each element so bulk set updates trigger per-element relation recording and OWL inference propagation instead of bypassing descriptor hooks.

**Parameters:**
- `values`

**Implementation Details:**
- Key calls: `self._add_item`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredSet._add_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L243-L251`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L243-L251) (9 LOC)

```python
def _add_item(self, *, item, inferred: bool=False, add_relation_to_the_graph: bool=True)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._add_item`):** This method is called when an item is added to the container.

It should be implemented by subclasses. In addition, this method should call the
descriptor on_add method.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `item` — The item to be added
- `inferred`: `bool` = `False` — Whether the value is inferred or not
- `add_relation_to_the_graph`: `bool` = `True` — Whether to call the descriptor on_add or not

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().add`, `super`, `self._on_add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._add_item`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:237 (MonitoredSet.add)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:241 (MonitoredSet.update)`

#### `MonitoredSet._remove_item`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L253-L254`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L253-L254) (2 LOC)

```python
def _remove_item(self, *, item)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._remove_item`):** This method is called when an item is removed from the container.

It should be implemented by subclasses.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `item` — The item to be removed

**Implementation Details:**
- Key calls: `self.remove`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._remove_item) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._remove_item`

#### `MonitoredSet._clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L256-L257`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py#L256-L257) (2 LOC)

```python
def _clear(self)
```

**Explanation (Inherited from `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._clear`):** Clear the container.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ontomatic.property_descriptor.monitored_container.MonitoredContainer._clear`
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:367 (PropertyDescriptor.write)`
