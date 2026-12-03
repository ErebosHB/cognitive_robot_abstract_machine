[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.property_descriptor.property_descriptor_relation`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py) (585 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 5 classes, 0 top-level functions, 26 total functions/methods (24 active, 2 test-only, 0 unreferenced)

## Overview

Implements `PropertyDescriptorRelation` (a `PredicateClassRelation` edge in `SymbolGraph`) along with provenance dataclasses (`InferredThrough`, `RelationExplanation`, `Declaration`, `RelationPath`). Resolves multi-object individuals across a root role taker and its `Role` instances (`objects_of_individual`, `declaring_object`), eagerly materializes forward-chained OWL implications (equivalent properties, superproperties, inverses, symmetry, transitivity, and arbitrary property chains) onto both Python attributes and `SymbolGraph`, and formats recursive derivation trees via `explain`.

> **Module docstring:** Relations between instances held by property descriptors, what each one implies, and how an implied one was derived.

## Contents

- **Classes:** [`InferredThrough`](#class-inferredthrough) (0 methods), [`RelationExplanation`](#class-relationexplanation) (0 methods), [`Declaration`](#class-declaration) (0 methods), [`RelationPath`](#class-relationpath) (0 methods), [`PropertyDescriptorRelation`](#class-propertydescriptorrelation) (26 methods)

## Classes

### Class `InferredThrough`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L37-L65`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L37-L65) | **Bases:** `Enum` | **Class references:** 12 prod, 8 test

The rule a relation was inferred through.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RelationExplanation`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L69-L82`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L69-L82) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 9 prod, 8 test

How an inferred relation was derived.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rule` | `InferredThrough` | *(required)* | The rule the relation was inferred through. |
| `premises` | `tuple[PropertyDescriptorRelation, ...]` | *(required)* | The relations the rule was applied to, see `InferredThrough`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Declaration`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L89-L102`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L89-L102) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

An object of an individual whose class declares a property, with the descriptor of the declaration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `holder` | `Symbol` | *(required)* | The object holding the field of the property. |
| `descriptor` | `PropertyDescriptor` | *(required)* | The descriptor managing that field. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RelationPath`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L106-L124`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L106-L124) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 0 test

A path of relations in the symbol graph, from its first node to its last.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first` | `WrappedInstance` | *(required)* | The node the path starts from. |
| `last` | `WrappedInstance` | *(required)* | The node the path ends in, the first node for an empty path. |
| `relations` | `tuple[PropertyDescriptorRelation, ...]` | `()` | The relations of the path, in order. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PropertyDescriptorRelation`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L131-L585`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L131-L585) | **Bases:** `PredicateClassRelation` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 4 prod, 22 test

Edge data representing a relation between two wrapped instances that is represented structurally by a property
descriptor attached to the source instance.

An individual is represented by its root role taker and the roles of it; a fact about the individual is stored on
the first of these objects whose class declares the property (see `declaring_object`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `explanation` | `RelationExplanation \| None` | `field(default=None, compare=False, hash=False)` | How the relation was derived, or None if it was asserted. |

#### `PropertyDescriptorRelation.objects_of_individual`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L150-L159`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L150-L159) (10 LOC)

```python
@classmethod
def objects_of_individual(cls, *, instance: Symbol) -> list[Symbol]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `Symbol` — An object of the individual.

**Returns:** `list[Symbol]` — The objects representing the individual of the instance: its root role taker followed by the roles of the root in the order they were created.

**Implementation Details:**
- Key calls: `Role.roles_for`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:178 (PropertyDescriptorRelation.declaring_object)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:185 (PropertyDescriptorRelation.declaring_object)`
- Test references: `test/krrood_test/test_ontomatic/test_fact_placement.py:67 (test_objects_of_individual_lists_the_root_first_and_tells_roles_apart)`

#### `PropertyDescriptorRelation.declaring_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L162-L196`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L162-L196) (35 LOC)

```python
@classmethod
def declaring_object(cls, *, instance: Symbol, property_descriptor_class: type[PropertyDescriptor], value: Symbol) -> Declaration | None
```

**Explanation:** Resolves which Python object belonging to an individual (its root role taker or any of its `Role` objects in `objects_of_individual` order) should store a fact for `property_descriptor_class` and `value`. Builds candidate `Declaration(holder, descriptor)` pairs via `property_descriptor_class.declared_by`, then prefers the first declaration whose `descriptor.range` matches any object of `value`'s individual, falling back to the first declaring object or `None` if no object of the individual declares the property.

**Contract (Docstring):** Find the object of the individual of the instance on which a fact of the property with the value is stored:
the first object, in the order of `objects_of_individual`, whose most specific class declaring the
property admits the value; else the first object declaring the property.

**Parameters:**
- `instance`: `Symbol`
- `property_descriptor_class`: `type[PropertyDescriptor]`
- `value`: `Symbol`

**Returns:** `Declaration | None` — The declaration, or None if no object of the individual declares the property.

**Implementation Details:**
- Key calls: `next`, `any`, `isinstance`, `iter`, `cls.objects_of_individual`, `Declaration`, `property_descriptor_class.declared_by`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:229 (PropertyDescriptorRelation.update_source_wrapped_field_value)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:257 (PropertyDescriptorRelation.add_inferred_relation)`
- Test references: `test/krrood_test/test_ontomatic/test_fact_placement.py:90 (test_declaring_object_chooses_the_first_declaration_whose_range_admits_the_value)`, `test/krrood_test/test_ontomatic/test_fact_placement.py:85 (test_declaring_object_chooses_the_first_declaration_whose_range_admits_the_value)`, `test/krrood_test/test_ontomatic/test_fact_placement.py:107 (test_declaring_object_falls_back_to_the_first_declaration)`, `test/krrood_test/test_ontomatic/test_fact_placement.py:120 (test_declaring_object_is_none_without_a_declaration)`

#### `PropertyDescriptorRelation.update_source_and_add_to_graph_and_apply_implications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L200-L207`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L200-L207) (8 LOC)

```python
def update_source_and_add_to_graph_and_apply_implications(self)
```

**Explanation:** Update the source wrapped-field value, add this relation to the graph, and apply all implications of adding
this relation.

**Implementation Details:**
- Key calls: `self.add_to_graph_and_apply_implications`, `self.update_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:264 (PropertyDescriptorRelation.add_inferred_relation)`

#### `PropertyDescriptorRelation.add_to_graph_and_apply_implications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L209-L214`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L209-L214) (6 LOC)

```python
def add_to_graph_and_apply_implications(self)
```

**Explanation:** Add this relation to the graph and apply all implications of this relation.

**Implementation Details:**
- Key calls: `self.add_to_graph`, `self.infer_and_apply_implications`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:307 (PropertyDescriptor.add_relation_to_the_graph_and_apply_implications)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:207 (PropertyDescriptorRelation.update_source_and_add_to_graph_and_apply_implications)`

#### `PropertyDescriptorRelation.update_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L216-L220`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L216-L220) (5 LOC)

```python
def update_source(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the relation is asserted, or is inferred and changed the value of the field holding it.

**Implementation Details:**
- Key calls: `self.update_source_wrapped_field_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:205 (PropertyDescriptorRelation.update_source_and_add_to_graph_and_apply_implications)`

#### `PropertyDescriptorRelation.update_source_wrapped_field_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L222-L241`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L222-L241) (20 LOC)

```python
def update_source_wrapped_field_value(self) -> bool
```

**Explanation:** Store the target in the field of the object of the source's individual that declares the property.

**Returns:** `bool` — Whether the value of the field changed.

**Implementation Details:**
- Key calls: `declaration.descriptor.update_value`, `NoObjectOfIndividualDeclaresProperty`, `self.declaring_object`
- Raises: `NoObjectOfIndividualDeclaresProperty` (If no object of the individual declares the property.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:220 (PropertyDescriptorRelation.update_source)`

#### `PropertyDescriptorRelation.add_inferred_relation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L244-L270`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L244-L270) (27 LOC)

```python
@classmethod
def add_inferred_relation(cls, *, source_instance: Symbol, property_descriptor_class: type[PropertyDescriptor], target: WrappedInstance, explanation: RelationExplanation)
```

**Explanation:** Classmethod used by every OWL inference rule to materialize a derived triple `(source_instance, property_descriptor_class, target)` with its `RelationExplanation`. Resolves the holding object via `declaring_object` (silently returning if no object of `source_instance`'s individual declares the property), wraps the holder in `SymbolGraph().ensure_wrapped_instance`, constructs an inferred `PropertyDescriptorRelation`, and invokes `update_source_and_add_to_graph_and_apply_implications` to mutate the attribute, add the edge, and recursively propagate downstream implications.

**Contract (Docstring):** Store an inferred fact of the property about the individual of the source instance on the object of the
individual that declares the property, add it to the graph and apply its implications. Nothing is stored if
no object of the individual declares the property.

**Parameters:**
- `source_instance`: `Symbol`
- `property_descriptor_class`: `type[PropertyDescriptor]`
- `target`: `WrappedInstance`
- `explanation`: `RelationExplanation`

**Implementation Details:**
- Key calls: `cls(source=SymbolGraph().ensure_wrapped_instance(instance=declaration.holder), target=target, wrapped_field=declaration.`, `cls`, `SymbolGraph().ensure_wrapped_instance`, `SymbolGraph`, `cls.declaring_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:296 (PropertyDescriptorRelation.infer_equivalent_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:310 (PropertyDescriptorRelation.infer_super_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:324 (PropertyDescriptorRelation.infer_inverse_relation)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:340 (PropertyDescriptorRelation.infer_symmetric_relation)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:361 (PropertyDescriptorRelation.infer_transitive_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:374 (PropertyDescriptorRelation.infer_transitive_relations)` (+1 more)

#### `PropertyDescriptorRelation.infer_and_apply_implications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L274-L283`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L274-L283) (10 LOC)

```python
def infer_and_apply_implications(self)
```

**Explanation:** Infer all implications of adding this relation and apply them to the corresponding objects.

**Implementation Details:**
- Key calls: `self.infer_symmetric_relation`, `self.infer_chained_relations`, `self.infer_transitive_relations`, `self.infer_inverse_relation`, `self.infer_super_relations`, `self.infer_equivalent_relations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:214 (PropertyDescriptorRelation.add_to_graph_and_apply_implications)`

#### `PropertyDescriptorRelation.infer_equivalent_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L285-L303`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L285-L303) (19 LOC)

```python
def infer_equivalent_relations(self)
```

**Explanation:** Infer the relations of every property equivalent to this relation's property.

**Implementation Details:**
- Key calls: `self.property_descriptor_class.get_equivalent_properties`, `self.add_inferred_relation`, `RelationExplanation`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:278 (PropertyDescriptorRelation.infer_and_apply_implications)`

#### `PropertyDescriptorRelation.infer_super_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L305-L317`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L305-L317) (13 LOC)

```python
def infer_super_relations(self)
```

**Explanation:** Infer the relations of the superproperties of this relation's property.

**Implementation Details:**
- Key calls: `self.property_descriptor_class.super_properties`, `self.add_inferred_relation`, `RelationExplanation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:279 (PropertyDescriptorRelation.infer_and_apply_implications)`

#### `PropertyDescriptorRelation.infer_inverse_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L319-L331`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L319-L331) (13 LOC)

```python
def infer_inverse_relation(self)
```

**Explanation:** Infer the relation of the inverse property from the target back to the source.

**Implementation Details:**
- Key calls: `self.add_inferred_relation`, `RelationExplanation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:280 (PropertyDescriptorRelation.infer_and_apply_implications)`

#### `PropertyDescriptorRelation.infer_symmetric_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L333-L347`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L333-L347) (15 LOC)

```python
def infer_symmetric_relation(self)
```

**Explanation:** Infer the relation back from the target to the source if the property is symmetric.

**Implementation Details:**
- Key calls: `issubclass`, `self.add_inferred_relation`, `RelationExplanation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:283 (PropertyDescriptorRelation.infer_and_apply_implications)`

#### `PropertyDescriptorRelation.infer_transitive_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L349-L381`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L349-L381) (33 LOC)

```python
def infer_transitive_relations(self)
```

**Explanation:** Applies OWL transitivity when `self.is_transitive` is `True` (i.e., the descriptor inherits `TransitiveProperty`). Scans both outgoing relations of the same descriptor class from `self.target` (composing `self -> relation` to infer `(self.source, relation.target)`) and incoming relations into `self.source` (composing `relation -> self` to infer `(relation.source, self.target)`), calling `add_inferred_relation` with `InferredThrough.TRANSITIVE` and the two-premise tuple.

**Contract (Docstring):** Infer the relations composing this relation with the relations of its property before and after it, if the
property is transitive.

**Implementation Details:**
- Key calls: `list`, `self.incoming_relations_of_descriptor`, `self.add_inferred_relation`, `RelationExplanation`, `self.outgoing_relations_of_descriptor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:281 (PropertyDescriptorRelation.infer_and_apply_implications)`

#### `PropertyDescriptorRelation.infer_chained_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L383-L408`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L383-L408) (26 LOC)

```python
def infer_chained_relations(self)
```

**Explanation:** Applies OWL property chain axioms (`HasChainAxioms`) whenever a relation is added to the graph. Looks up every `PropertyChainPosition` containing `self.property_descriptor_class`, searches backward via `paths_to` for matching prefix paths ending at `self.source` and forward via `paths_from` for suffix paths starting at `self.target`, and materializes each completed chain via `add_inferred_relation` on `chain_position.implied_descriptor` with `InferredThrough.CHAIN` provenance spanning the full premise sequence.

**Contract (Docstring):** Infer the relations implied by every property chain this relation completes, together with the relations
before and after it in the graph.

**Implementation Details:**
- Key calls: `self.property_descriptor_class.chain_positions`, `self.paths_to`, `self.paths_from`, `self.add_inferred_relation`, `RelationExplanation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:282 (PropertyDescriptorRelation.infer_and_apply_implications)`

#### `PropertyDescriptorRelation.paths_to`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L411-L434`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L411-L434) (24 LOC)

```python
@classmethod
def paths_to(cls, *, end: WrappedInstance, descriptor_classes: tuple[type[PropertyDescriptor], ...]) -> Iterator[RelationPath]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `end`: `WrappedInstance` — The node the paths end in.
- `descriptor_classes`: `tuple[type[PropertyDescriptor], ...]` — The descriptor classes of the relations of a path, in order.

**Returns:** `Iterator[RelationPath]` — Every path of relations of the descriptor classes ending in the node.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `list`, `cls.incoming_relations_of_descriptor`, `cls.paths_to`, `tuple`, `RelationPath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:389 (PropertyDescriptorRelation.infer_chained_relations)`

#### `PropertyDescriptorRelation.paths_from`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L437-L460`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L437-L460) (24 LOC)

```python
@classmethod
def paths_from(cls, *, start: WrappedInstance, descriptor_classes: tuple[type[PropertyDescriptor], ...]) -> Iterator[RelationPath]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `start`: `WrappedInstance` — The node the paths start from.
- `descriptor_classes`: `tuple[type[PropertyDescriptor], ...]` — The descriptor classes of the relations of a path, in order.

**Returns:** `Iterator[RelationPath]` — Every path of relations of the descriptor classes starting from the node.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `list`, `cls.outgoing_relations_of_descriptor`, `cls.paths_from`, `tuple`, `RelationPath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:392 (PropertyDescriptorRelation.infer_chained_relations)`

#### `PropertyDescriptorRelation.incoming_relations_of_descriptor`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L465-L477`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L465-L477) (13 LOC)

```python
@staticmethod
def incoming_relations_of_descriptor(*, node: WrappedInstance, descriptor_class: type[PropertyDescriptor]) -> Iterator[PropertyDescriptorRelation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `WrappedInstance`
- `descriptor_class`: `type[PropertyDescriptor]`

**Returns:** `Iterator[PropertyDescriptorRelation]` — The relations of the descriptor class, or of a subclass of it, that end in the node.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `SymbolGraph().get_incoming_relations_with_condition`, `SymbolGraph`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:370 (PropertyDescriptorRelation.infer_transitive_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:427 (PropertyDescriptorRelation.paths_to)`

#### `PropertyDescriptorRelation.outgoing_relations_of_descriptor`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L480-L492`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L480-L492) (13 LOC)

```python
@staticmethod
def outgoing_relations_of_descriptor(*, node: WrappedInstance, descriptor_class: type[PropertyDescriptor]) -> Iterator[PropertyDescriptorRelation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `WrappedInstance`
- `descriptor_class`: `type[PropertyDescriptor]`

**Returns:** `Iterator[PropertyDescriptorRelation]` — The relations of the descriptor class, or of a subclass of it, that start from the node.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `SymbolGraph().get_outgoing_relations_with_condition`, `SymbolGraph`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:357 (PropertyDescriptorRelation.infer_transitive_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:453 (PropertyDescriptorRelation.paths_from)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:578 (PropertyDescriptorRelation.find_relation_for_triple)`

#### `PropertyDescriptorRelation.property_descriptor_class`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L497-L501`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L497-L501) (5 LOC)

```python
@cached_property
def property_descriptor_class(self) -> type[PropertyDescriptor]
```

**Explanation:** The property descriptor class of the relation.

**Returns:** `type[PropertyDescriptor]` — Returns `type(self.wrapped_field.property_descriptor)`.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (15 sites) (cross-pkg: 0, intra-pkg: 15, dynamic: 5, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:231 (PropertyDescriptorRelation.update_source_wrapped_field_value)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:237 (PropertyDescriptorRelation.update_source_wrapped_field_value)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:290 (PropertyDescriptorRelation.infer_equivalent_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:295 (PropertyDescriptorRelation.infer_equivalent_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:309 (PropertyDescriptorRelation.infer_super_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:342 (PropertyDescriptorRelation.infer_symmetric_relation)` (+9 more)

#### `PropertyDescriptorRelation.is_transitive`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L504-L508`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L504-L508) (5 LOC)

```python
@cached_property
def is_transitive(self) -> bool
```

**Explanation:** Whether the property of the relation is transitive.

**Returns:** `bool` — Returns `issubclass(self.property_descriptor_class, TransitiveProperty)`.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:354 (PropertyDescriptorRelation.infer_transitive_relations)`
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:318 (test_a_property_records_its_characteristics)`

#### `PropertyDescriptorRelation.inverse_of`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L511-L517`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L511-L517) (7 LOC)

```python
@cached_property
def inverse_of(self) -> type[PropertyDescriptor] | None
```

**Explanation:** The inverse of the property of the relation, if it has one.

**Returns:** `type[PropertyDescriptor] | None`

**Implementation Details:**
- Key calls: `issubclass`, `self.property_descriptor_class.get_inverse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:326 (PropertyDescriptorRelation.infer_inverse_relation)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:323 (PropertyDescriptorRelation.infer_inverse_relation)`
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:309 (test_an_inverse_is_recorded_on_both_properties)`, `test/krrood_test/test_ontomatic/test_extraction.py:308 (test_an_inverse_is_recorded_on_both_properties)`, `test/krrood_test/test_ontomatic/test_extraction.py:434 (test_a_property_with_several_inverses_records_them_all_and_the_first_by_name)`

#### `PropertyDescriptorRelation.rule`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L522-L526`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L522-L526) (5 LOC)

```python
@property
def rule(self) -> InferredThrough | None
```

**Explanation:** The rule that inferred this relation, or None if it was asserted.

**Returns:** `InferredThrough | None` — Returns `self.explanation.rule if self.explanation else None`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:289 (PropertyDescriptorRelation.infer_equivalent_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:323 (PropertyDescriptorRelation.infer_inverse_relation)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:337 (PropertyDescriptorRelation.infer_symmetric_relation)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:549 (PropertyDescriptorRelation.explanation_lines)`

#### `PropertyDescriptorRelation.statement`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L529-L533`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L529-L533) (5 LOC)

```python
@property
def statement(self) -> str
```

**Explanation:** The fact of the relation: the symbol graph's names of its subject and value around the name of its field.

**Returns:** `str` — Returns `f'{self.source.name} {self.wrapped_field.name} {self.target.name}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 15, tests: 24)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:550 (PropertyDescriptorRelation.explanation_lines)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1705 (test_a_failed_statement_out_of_candidates_fails_its_parallel)`, `test/coraplex_test/test_plan/test_plan_transformations.py:802 (is_grounding)`, `test/coraplex_test/test_plan/test_plan_transformations.py:882 (test_opening_a_drawer_tries_its_standing_pose_with_the_opening)`, `test/coraplex_test/test_plan/test_plan_transformations.py:899 (test_opening_a_drawer_stands_where_it_is_opened_from)`, `test/coraplex_test/test_plan/test_plan_transformations.py:924 (test_opening_a_drawer_faces_the_handle_where_it_is_when_it_opens_it)` (+19 more)

#### `PropertyDescriptorRelation.explain`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L535-L541`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L535-L541) (7 LOC)

```python
def explain(self, *, depth: int=3) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `depth`: `int` = `3` — How many levels of premises to show.

**Returns:** `str` — The fact of this relation and the rule it was inferred through, with the explanations of its premises indented below it, one line per fact.

**Implementation Details:**
- Key calls: `'\n'.join`, `self.explanation_lines`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:168 (test_an_explanation_shows_a_fact_above_the_facts_it_was_inferred_from)`, `test/krrood_test/test_ontomatic/test_property_chains.py:190 (test_an_explanation_shows_premises_only_down_to_its_depth)`

#### `PropertyDescriptorRelation.explanation_lines`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L543-L556`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L543-L556) (14 LOC)

```python
def explanation_lines(self, *, depth: int, indentation: str='') -> Iterator[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `depth`: `int` — How many levels of premises to show.
- `indentation`: `str` = `''` — The indentation of the line of this relation.

**Returns:** `Iterator[str]` — The lines of `explain`.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `premise.explanation_lines`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:541 (PropertyDescriptorRelation.explain)`

#### `PropertyDescriptorRelation.find_relation_for_triple`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L559-L585`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py#L559-L585) (27 LOC)

```python
@classmethod
def find_relation_for_triple(cls, *, source_instance: Symbol, property_descriptor_class: type[PropertyDescriptor], target_instance: Symbol) -> PropertyDescriptorRelation | None
```

**Explanation:** Looks up an existing `PropertyDescriptorRelation` edge in `SymbolGraph` matching the exact triple `(source_instance, property_descriptor_class, target_instance)`. Fetches `source_instance`'s `WrappedInstance` (returning `None` if absent) and iterates over `outgoing_relations_of_descriptor`, returning the first edge whose exact `property_descriptor_class` and `target.instance` identity match. Primarily used in tests (13 test calls) to inspect provenance and verify inferred edges.

**Parameters:**
- `source_instance`: `Symbol` — The object that holds the field.
- `property_descriptor_class`: `type[PropertyDescriptor]` — The property of the fact.
- `target_instance`: `Symbol` — The value.

**Returns:** `PropertyDescriptorRelation | None` — The relation in the symbol graph for the fact; None if there is none.

**Implementation Details:**
- Key calls: `next`, `cls.outgoing_relations_of_descriptor`, `SymbolGraph().get_wrapped_instance`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (13 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:143 (test_an_implied_statement_is_explained_by_the_statements_of_its_chain)`, `test/krrood_test/test_ontomatic/test_property_chains.py:138 (test_an_implied_statement_is_explained_by_the_statements_of_its_chain)`, `test/krrood_test/test_ontomatic/test_property_chains.py:131 (test_an_implied_statement_is_explained_by_the_statements_of_its_chain)`, `test/krrood_test/test_ontomatic/test_property_chains.py:168 (test_an_explanation_shows_a_fact_above_the_facts_it_was_inferred_from)`, `test/krrood_test/test_ontomatic/test_property_chains.py:190 (test_an_explanation_shows_premises_only_down_to_its_depth)` (+8 more)
