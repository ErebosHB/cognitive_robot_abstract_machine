[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.property_descriptor.mixins`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py) (146 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 11 classes, 0 top-level functions, 4 total functions/methods (3 active, 0 test-only, 1 unreferenced)

## Overview

Defines marker and interface mixins inheriting from `krrood.patterns.mixin.Mixin` that attach OWL property characteristics and inter-property axioms to `PropertyDescriptor` subclasses. Includes characteristic flags (`TransitiveProperty`, `SymmetricProperty`, `ASymmetricProperty`, `ReflexiveProperty`, `IrreflexiveProperty`), relational axiom mixins (`HasInverseProperty`, `HasEquivalentProperties`, `HasDisjointProperties`, `HasChainAxioms`), and the generated-module base marker `OntologyBaseClass`.

> **Module docstring:** Mixins that give property descriptors the characteristics of OWL properties.

## Contents

- **Classes:** [`OntologyProperty`](#class-ontologyproperty) (0 methods), [`TransitiveProperty`](#class-transitiveproperty) (0 methods), [`SymmetricProperty`](#class-symmetricproperty) (0 methods), [`ASymmetricProperty`](#class-asymmetricproperty) (0 methods), [`ReflexiveProperty`](#class-reflexiveproperty) (0 methods), [`IrreflexiveProperty`](#class-irreflexiveproperty) (0 methods), [`HasInverseProperty`](#class-hasinverseproperty) (1 methods), [`HasEquivalentProperties`](#class-hasequivalentproperties) (1 methods), [`HasDisjointProperties`](#class-hasdisjointproperties) (1 methods), [`HasChainAxioms`](#class-haschainaxioms) (1 methods), [`OntologyBaseClass`](#class-ontologybaseclass) (0 methods)

## Classes

### Class `OntologyProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L23-L27`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L23-L27) | **Bases:** `Mixin` | **Class references:** 9 prod, 0 test

A mixin for descriptors that are properties of an ontology, with the characteristics
and the relations to other properties OWL gives them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TransitiveProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L33-L38`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L33-L38) | **Bases:** `OntologyProperty` | **Class references:** 2 prod, 4 test

A mixin for descriptors that are transitive.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SymmetricProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L41-L47`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L41-L47) | **Bases:** `OntologyProperty` | **Class references:** 2 prod, 2 test

A mixin for descriptors that relate the object of every statement back to its
subject.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ASymmetricProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L50-L56`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L50-L56) | **Bases:** `OntologyProperty` | **Class references:** 0 prod, 0 test

A mixin for descriptors that never relate the object of a statement back to its
subject.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReflexiveProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L59-L64`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L59-L64) | **Bases:** `OntologyProperty` | **Class references:** 0 prod, 0 test

A mixin for descriptors that relate every individual to itself.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IrreflexiveProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L67-L72`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L67-L72) | **Bases:** `OntologyProperty` | **Class references:** 0 prod, 0 test

A mixin for descriptors that never relate an individual to itself.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasInverseProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L78-L89`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L78-L89) | **Bases:** `OntologyProperty` | **Class references:** 2 prod, 3 test

A mixin for descriptors that have an inverse property.

#### `HasInverseProperty.get_inverse`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L85-L89`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L85-L89) (5 LOC)

```python
@classmethod
@abstractmethod
def get_inverse(cls) -> type[PropertyDescriptor]
```

**Explanation:** The inverse of the property.

**Returns:** `type[PropertyDescriptor]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:516 (PropertyDescriptorRelation.inverse_of)`

### Class `HasEquivalentProperties`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L92-L104`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L92-L104) | **Bases:** `OntologyProperty` | **Class references:** 2 prod, 5 test

A mixin for descriptors whose statements are also statements of other properties,
and the other way round.

#### `HasEquivalentProperties.get_equivalent_properties`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L100-L104`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L100-L104) (5 LOC)

```python
@classmethod
@abstractmethod
def get_equivalent_properties(cls) -> list[type[PropertyDescriptor]]
```

**Explanation:** The properties equivalent to this property.

**Returns:** `list[type[PropertyDescriptor]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:295 (PropertyDescriptorRelation.infer_equivalent_relations)`

### Class `HasDisjointProperties`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L107-L119`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L107-L119) | **Bases:** `OntologyProperty` | **Class references:** 0 prod, 0 test

A mixin for descriptors that never relate the same two individuals as certain other
properties.

#### `HasDisjointProperties.get_disjoint_properties`

- **Kind:** `abstract_classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L115-L119`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L115-L119) (5 LOC)

```python
@classmethod
@abstractmethod
def get_disjoint_properties(cls) -> list[type[PropertyDescriptor]]
```

**Explanation:** The properties disjoint with this property.

**Returns:** `list[type[PropertyDescriptor]]`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `HasChainAxioms`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L122-L135`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L122-L135) | **Bases:** `OntologyProperty` | **Class references:** 2 prod, 2 test

A mixin for descriptors implied by chains of properties: a statement of each
property of a chain, each starting where the previous one ends, implies a statement
of this property from the first subject to the last object.

#### `HasChainAxioms.get_chain_axioms`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L131-L135`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L131-L135) (5 LOC)

```python
@classmethod
@abstractmethod
def get_chain_axioms(cls) -> list[PropertyChain]
```

**Explanation:** The chains of properties that imply this property.

**Returns:** `list[PropertyChain]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:234 (PropertyDescriptor.chain_positions)`

### Class `OntologyBaseClass`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L141-L146`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py#L141-L146) | **Bases:** `Mixin` | **Class references:** 0 prod, 0 test

A mixin for the class every class of a generated ontology module inherits from.

*No methods defined directly on this class (pure data/enum/marker class).*
