[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.property_descriptor.property_descriptor`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py) (444 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 3 classes, 0 top-level functions, 23 total functions/methods (19 active, 1 test-only, 3 unreferenced)

## Overview

Implements `PropertyDescriptor` (subclassing `Symbol` and `DataclassFieldDescriptor`), `PropertyChain`, and `PropertyChainPosition` to manage OWL-style object-property fields on dataclasses. Maintains class-level domain/range registries (`domain_range_map`, `all_domains`, `all_ranges`), transparently wraps iterable fields in `MonitoredContainer` instances, synchronizes field mutations with `SymbolGraph` via `PropertyDescriptorRelation`, and exposes memoized `ClassDiagram` association queries.

> **Module docstring:** Descriptors that manage the fields relating symbols and keep the relations in the symbol graph.

## Contents

- **Classes:** [`PropertyChain`](#class-propertychain) (1 methods), [`PropertyChainPosition`](#class-propertychainposition) (2 methods), [`PropertyDescriptor`](#class-propertydescriptor) (19 methods)

## Classes

### Class `PropertyChain`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L51-L69`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L51-L69) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 10 test

Properties whose statements follow each other, each starting where the previous one ends.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `properties` | `tuple[type[PropertyDescriptor], ...]` | *(required)* | The descriptor classes of the chain, in order. |

#### `PropertyChain.positions_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L61-L69`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L61-L69) (9 LOC)

```python
def positions_of(self, *, descriptor_class: type[PropertyDescriptor]) -> list[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `descriptor_class`: `type[PropertyDescriptor]`

**Returns:** `list[int]` — The indices at which the descriptor class appears in the chain.

**Implementation Details:**
- Key calls: `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:235 (PropertyDescriptor.chain_positions)`
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:82 (test_a_chain_finds_every_place_of_a_property_in_it)`, `test/krrood_test/test_ontomatic/test_property_chains.py:83 (test_a_chain_finds_every_place_of_a_property_in_it)`

### Class `PropertyChainPosition`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L73-L103`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L73-L103) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 6 test

The place of a descriptor class in a property chain that implies another descriptor class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `implied_descriptor` | `type[PropertyDescriptor]` | *(required)* | The descriptor class the chain implies. |
| `chain` | `PropertyChain` | *(required)* | The chain. |
| `index` | `int` | *(required)* | The index of the descriptor class in the chain. |

#### `PropertyChainPosition.descriptors_before`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L92-L96`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L92-L96) (5 LOC)

```python
@property
def descriptors_before(self) -> tuple[type[PropertyDescriptor], ...]
```

**Explanation:** The descriptor classes of the chain that come before this position.

**Returns:** `tuple[type[PropertyDescriptor], ...]` — Returns `self.chain.properties[:self.index]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:390 (PropertyDescriptorRelation.infer_chained_relations)`
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:72 (test_a_position_knows_the_properties_before_and_after_it)`

#### `PropertyChainPosition.descriptors_after`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L99-L103`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L99-L103) (5 LOC)

```python
@property
def descriptors_after(self) -> tuple[type[PropertyDescriptor], ...]
```

**Explanation:** The descriptor classes of the chain that come after this position.

**Returns:** `tuple[type[PropertyDescriptor], ...]` — Returns `self.chain.properties[self.index + 1:]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:394 (PropertyDescriptorRelation.infer_chained_relations)`
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:73 (test_a_position_knows_the_properties_before_and_after_it)`

### Class `PropertyDescriptor`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L107-L444`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L107-L444) | **Bases:** `Symbol`, `DataclassFieldDescriptor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 29 prod, 21 test

Descriptor managing a data class field while giving it metadata like superproperties,
sub-properties, inverse, transitivity, ...etc.

The descriptor injects a hidden dataclass-managed attribute (backing storage) into the owner class
and collects domain and range types for introspection. Writing a value adds its relations to the symbol graph,
and a container value is kept as a monitored container bound to its owner.

The way this should be used is after defining your dataclasses you declare either in the same file or in a separate
file the descriptors for each field that is considered a relation between two symbol types.

Example:
    >>> from krrood.ontomatic.property_descriptor.mixins import HasInverseProperty
    >>> from dataclasses import dataclass
    >>> from krrood.ontomatic.property_descriptor.property_descriptor import PropertyDescriptor
    >>> @dataclass
    ... class Company(Symbol):
    ...     name: str
    ...     members: Set[Person] = field(default_factory=set)
    ...
    >>> @dataclass
    ... class Person(Symbol):
    ...     name: str
    ...     works_for: Set[Company] = field(default_factory=set)
    ...
    >>> @dataclass
    >>> class Member(PropertyDescriptor):
    ...     pass
    ...
    >>> @dataclass
    ... class MemberOf(PropertyDescriptor, HasInverseProperty):
    ...     @classmethod
    ...     def get_inverse(cls) -> Type[PropertyDescriptor]:
    ...         return Member
    ...
    >>> @dataclass
    >>> class WorksFor(MemberOf):
    ...     pass
    ...
    >>> Person.works_for = WorksFor(Person, "works_for")
    >>> Company.members = Member(Company, "members")

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `domain` | `SymbolType` | *(required)* | The domain type for this descriptor instance. |
| `field_name` | `str` | *(required)* | The name of the field on the domain type that this descriptor instance manages. |
| `wrapped_field` | `WrappedField` | `field(init=False)` | The wrapped field instance that this descriptor instance manages. |
| `domain_range_map` | `ClassVar[defaultdict[type[PropertyDescriptor], DomainRangeMap]]` | `defaultdict(dict)` | A mapping from descriptor class to the mapping from domain types to range types for that descriptor class. |
| `all_domains` | `ClassVar[dict[type[PropertyDescriptor], set[SymbolType]]]` | `defaultdict(set)` | A set of all domain types for this descriptor class. |
| `all_ranges` | `ClassVar[dict[type[PropertyDescriptor], set[SymbolType]]]` | `defaultdict(set)` | A set of all range types for this descriptor class. |

#### `PropertyDescriptor.declared_by`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L182-L192`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L182-L192) (11 LOC)

```python
@classmethod
def declared_by(cls, *, domain_type: SymbolType) -> PropertyDescriptor | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `domain_type`: `SymbolType` — A class.

**Returns:** `PropertyDescriptor | None` — The descriptor of exactly this descriptor class managing a field of the class, declared on the class or else on the nearest class it inherits the field from; None if no such class declares one.

**Implementation Details:**
- Key calls: `vars(declaring_type).values`, `vars`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:180 (PropertyDescriptorRelation.declaring_object)`
- Test references: `test/krrood_test/test_ontomatic/test_fact_placement.py:44 (test_a_class_declares_a_property_through_the_nearest_class_declaring_it)`, `test/krrood_test/test_ontomatic/test_fact_placement.py:48 (test_a_class_declares_a_property_through_the_nearest_class_declaring_it)`, `test/krrood_test/test_ontomatic/test_fact_placement.py:51 (test_a_class_declares_a_property_through_the_nearest_class_declaring_it)`

#### `PropertyDescriptor.super_properties`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L195-L203`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L195-L203) (9 LOC)

```python
@classmethod
def super_properties(cls) -> list[type[PropertyDescriptor]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type[PropertyDescriptor]]` — The descriptor classes this descriptor class directly inherits from, its superproperties.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:309 (PropertyDescriptorRelation.infer_super_relations)`

#### `PropertyDescriptor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L205-L208`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L205-L208) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that registers a newly instantiated `PropertyDescriptor` for `(self.domain, self.field_name)`. Executes three validation and registration steps in order: `_validate_non_redundant_domain` (preventing duplicate descriptor bindings on the same domain class), `_update_wrapped_field` (creating the `WrappedField` for the target dataclass field), and `_update_domain_and_range` (recording the range `Symbol` subtype in `domain_range_map`, `all_domains`, and `all_ranges` across the descriptor's MRO).

**Implementation Details:**
- Key calls: `self._update_domain_and_range`, `self._update_wrapped_field`, `self._validate_non_redundant_domain`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PropertyDescriptor.from_eql_attribute`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L211-L219`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L211-L219) (9 LOC)

```python
@classmethod
def from_eql_attribute(cls, *, attribute: Attribute) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute`: `Attribute` — The field as an attribute of a symbolic variable of its class, e.g. `a(Person).parent_of`.

**Returns:** `Self` — A descriptor of this class managing that field of that class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/krrood_test/dataset/role_and_ontology/hobbies.py:115 (<module>)`, `test/krrood_test/dataset/role_and_ontology/hobbies.py:116 (<module>)`, `test/krrood_test/dataset/role_and_ontology/hobbies.py:117 (<module>)`, `test/krrood_test/dataset/role_and_ontology/property_chains.py:62 (<module>)`, `test/krrood_test/dataset/role_and_ontology/property_chains.py:65 (<module>)` (+9 more)

#### `PropertyDescriptor.chain_positions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L222-L236`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L222-L236) (15 LOC)

```python
@classmethod
def chain_positions(cls) -> list[PropertyChainPosition]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[PropertyChainPosition]` — The positions this descriptor class takes in the property chains that imply descriptor classes.

**Implementation Details:**
- Key calls: `PropertyChainPosition`, `dict.fromkeys`, `recursive_subclasses`, `issubclass`, `implied_descriptor.get_chain_axioms`, `chain.positions_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:388 (PropertyDescriptorRelation.infer_chained_relations)`
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:36 (test_a_property_takes_a_position_in_every_chain_it_is_part_of)`, `test/krrood_test/test_ontomatic/test_property_chains.py:53 (test_the_implied_property_takes_a_position_in_a_chain_it_is_part_of)`

#### `PropertyDescriptor.private_attr_name`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L239-L243`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L239-L243) (5 LOC)

```python
@cached_property
def private_attr_name(self) -> str
```

**Explanation:** The name of the private attribute that stores the values on the owner instance.

**Returns:** `str` — Returns `f'_{self.wrapped_field.name}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:315 (PropertyDescriptor.read)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:361 (PropertyDescriptor.write)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:365 (PropertyDescriptor.write)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:371 (PropertyDescriptor.write)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:387 (PropertyDescriptor.update_value)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:392 (PropertyDescriptor.update_value)`

#### `PropertyDescriptor._validate_non_redundant_domain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L245-L253`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L245-L253) (9 LOC)

```python
def _validate_non_redundant_domain(self)
```

**Explanation:** Validate that this exact descriptor type has not already been defined for this domain type.

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:206 (PropertyDescriptor.__post_init__)`

#### `PropertyDescriptor._update_wrapped_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L255-L264`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L255-L264) (10 LOC)

```python
def _update_wrapped_field(self)
```

**Explanation:** Set the wrapped field attribute using the domain type and field name.

**Implementation Details:**
- Mutates state: `self.wrapped_field`
- Key calls: `WrappedField`, `WrappedClass`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:207 (PropertyDescriptor.__post_init__)`

#### `PropertyDescriptor.is_iterable`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L267-L269`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L267-L269) (3 LOC)

```python
@cached_property
def is_iterable(self)
```

**Explanation:** Whether the field is iterable or not

**Returns:** Returns `self.wrapped_field.is_iterable`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:345 (PropertyDescriptor._ensure_monitored_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:362 (PropertyDescriptor.write)`

#### `PropertyDescriptor._update_domain_and_range`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L271-L284`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L271-L284) (14 LOC)

```python
def _update_domain_and_range(self)
```

**Explanation:** Update the domain and range sets and the domain-range map for this descriptor type.

**Implementation Details:**
- Key calls: `issubclass`, `self.all_domains[super_class].add`, `self.all_ranges[super_class].add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:208 (PropertyDescriptor.__post_init__)`

#### `PropertyDescriptor.range`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L287-L291`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L287-L291) (5 LOC)

```python
@cached_property
def range(self) -> SymbolType
```

**Explanation:** Cached property returning the target `Symbol` range class registered for `(self.__class__, self.domain)` in `PropertyDescriptor.domain_range_map`. Used during multi-role individual resolution in `PropertyDescriptorRelation.declaring_object` and cross-package introspection to verify which range type a descriptor field accepts.

**Contract (Docstring):** The range type for this descriptor instance.

**Returns:** `SymbolType`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:236 (RDFPropertyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:191 (PropertyDescriptorRelation.declaring_object)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3536 (MujocoBuilder._build_tendons)`

#### `PropertyDescriptor.add_relation_to_the_graph_and_apply_implications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L293-L312`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L293-L312) (20 LOC)

```python
def add_relation_to_the_graph_and_apply_implications(self, *, domain_value: Symbol, range_value: Symbol, inferred: bool=False) -> None
```

**Explanation:** Add the relation between the domain_value and the range_value to the symbol graph and apply all implications of
the relation.

**Parameters:**
- `domain_value`: `Symbol` — The domain value (i.e., the instance that this descriptor is attached to).
- `range_value`: `Symbol` — The range value (i.e., the value to set on the managed attribute, and is the target of the relation).
- `inferred`: `bool` = `False` — Whether the relation is inferred or not.

**Returns:** `None`

**Implementation Details:**
- Key calls: `make_set`, `PropertyDescriptorRelation(source=domain_value, target=v, wrapped_field=self.wrapped_field, inferred=inferred).add_to_gr`, `PropertyDescriptorRelation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:372 (PropertyDescriptor.write)`

#### `PropertyDescriptor.read`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L314-L317`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L314-L317) (4 LOC)

```python
def read(self, *, instance: Symbol) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `Symbol` — The instance that owns the field.

**Returns:** `Any` — The value of the field.

**Implementation Details:**
- Key calls: `self._bind_owner_if_container_type`, `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.read) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.read`

#### `PropertyDescriptor._bind_owner_if_container_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L320-L333`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L320-L333) (14 LOC)

```python
@staticmethod
def _bind_owner_if_container_type(*, value: Iterable[Symbol] | Symbol, owner: Any | None=None)
```

**Explanation:** Bind the owner instance to the monitored container if the value is a MonitoredContainer type.

**Parameters:**
- `value`: `Iterable[Symbol] | Symbol` — The value to check and bind the owner to if it is a MonitoredContainer type.
- `owner`: `Any | None` = `None` — The owner instance.

**Implementation Details:**
- Key calls: `isinstance`, `getattr`, `value._bind_owner`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:316 (PropertyDescriptor.read)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:364 (PropertyDescriptor.write)`

#### `PropertyDescriptor._ensure_monitored_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L335-L358`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L335-L358) (24 LOC)

```python
def _ensure_monitored_type(self, *, value: Iterable[Symbol] | Symbol, obj: Any | None=None) -> MonitoredContainer[Symbol] | Symbol
```

**Explanation:** Ensure that the value is a monitored container type or is not iterable.

**Parameters:**
- `value`: `Iterable[Symbol] | Symbol` — The value to ensure its type.
- `obj`: `Any | None` = `None` — The owner instance.

**Returns:** `MonitoredContainer[Symbol] | Symbol` — The value with a monitored container-type if it is iterable, otherwise the value itself.

**Implementation Details:**
- Key calls: `isinstance`, `type`, `UnMonitoredContainerTypeForDescriptor`, `monitored_type`, `make_set`, `monitored_value._add_item`
- Raises: `UnMonitoredContainerTypeForDescriptor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:363 (PropertyDescriptor.write)`

#### `PropertyDescriptor.write`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L360-L374`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L360-L374) (15 LOC)

```python
def write(self, *, instance: Symbol, value: Any) -> None
```

**Explanation (Inherited from `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write`):** Keep the value of the field.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `instance`: `Symbol` — The instance that owns the field.
- `value`: `Any` — The new value of the field.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `attr._clear`, `make_set`, `attr._add_item`, `setattr`, `self.add_relation_to_the_graph_and_apply_implications`, `self._ensure_monitored_type`, `self._bind_owner_if_container_type`, `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write`

#### `PropertyDescriptor.update_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L376-L394`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L376-L394) (19 LOC)

```python
def update_value(self, *, domain_value: Symbol, range_value: Symbol) -> bool
```

**Explanation:** Update the value of the managed attribute

**Parameters:**
- `domain_value`: `Symbol` — The domain value to update (i.e., the instance that this descriptor is attached to).
- `range_value`: `Symbol` — The range value to update (i.e., the value to set on the managed attribute).

**Returns:** `bool` — Returns `updated`.

**Implementation Details:**
- Key calls: `isinstance`, `v._update`, `setattr`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:239 (PropertyDescriptorRelation.update_source_wrapped_field_value)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:984 (test_synchronized_attribute_modification)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1018 (test_synchronized_attribute_modification)`

#### `PropertyDescriptor.get_association_of_source_type`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L398-L418`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L398-L418) (21 LOC)

```python
@classmethod
@memoize
def get_association_of_source_type(cls, *, domain_type: type[Symbol] | WrappedClass) -> Association | AssociationThroughRoleTaker | None
```

**Explanation:** Get the association that has as a source the given domain type and as a field type this descriptor class.

**Parameters:**
- `domain_type`: `type[Symbol] | WrappedClass` — The domain type that has an associated field with this descriptor class.

**Returns:** `Association | AssociationThroughRoleTaker | None` — Returns `result`.

**Implementation Details:**
- Key calls: `next`, `class_diagram.get_outgoing_associations_with_condition`, `type`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PropertyDescriptor.get_superproperties_associations`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L422-L444`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L422-L444) (23 LOC)

```python
@classmethod
@memoize
def get_superproperties_associations(cls, *, domain_type: SymbolType | WrappedClass) -> tuple[Association, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `domain_type`: `SymbolType | WrappedClass` — The domain type that has the required association(s).

**Returns:** `tuple[Association, ...]` — The associations that have the given domain type as a source and have a descriptor type that is a super class of this descriptor class.

**Implementation Details:**
- Key calls: `tuple`, `class_diagram.get_outgoing_associations_with_condition`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `PropertyDescriptor.get_superproperties_associations.<locals>.association_condition`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L433-L437`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py#L433-L437) (5 LOC)

```python
def association_condition(association: Association) -> bool
```

**Explanation:** Closure predicate passed to `ClassDiagram.get_outgoing_associations_with_condition` inside `get_superproperties_associations`. Returns `True` when an association's `wrapped_field.property_descriptor` has a class that is a strict superclass of `cls` (`issubclass(cls, ...)` and not identical to `cls`), filtering outgoing associations to strict superproperties.

**Parameters:**
- `association`: `Association`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `issubclass`, `type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `get_superproperties_associations` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
