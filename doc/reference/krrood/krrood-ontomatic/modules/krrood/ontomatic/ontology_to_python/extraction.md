[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.ontology_to_python.extraction`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py) (455 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 4 classes, 0 top-level functions, 16 total functions/methods (15 active, 1 test-only, 0 unreferenced)

## Overview

Implements RDF-to-metadata extraction through `RDFGraphExtractor`, `RDFClassExtractor`, `RDFPropertyExtractor`, and `RDFOntologyExtractor`. Traverses an `rdflib.Graph` to harvest named OWL classes, attached anonymous intersections/unions, superclasses (including conjuncts of `owl:equivalentClass` definitions), disjoint/equivalent axioms, and object/datatype/transitive properties into an `OntologyInfo` intermediate representation ready for Python class generation.

> **Module docstring:** Reading classes and properties, with their labels and comments, out of an RDF graph.

## Contents

- **Classes:** [`RDFGraphExtractor`](#class-rdfgraphextractor) (2 methods), [`RDFClassExtractor`](#class-rdfclassextractor) (9 methods), [`RDFPropertyExtractor`](#class-rdfpropertyextractor) (1 methods), [`RDFOntologyExtractor`](#class-rdfontologyextractor) (4 methods)

## Classes

### Class `RDFGraphExtractor`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L29-L61`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L29-L61) | **Bases:** `HasRDFGraph` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Reads the information about the classes or properties of an RDF graph.

#### `RDFGraphExtractor.related_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L34-L46`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L34-L46) (13 LOC)

```python
def related_names(self, *, node: rdflib.URIRef | rdflib.BNode, relation: rdflib.URIRef) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `rdflib.URIRef | rdflib.BNode` — The class or property the relation is stated on.
- `relation`: `rdflib.URIRef` — The relation, such as `owl:disjointWith`.

**Returns:** `list[str]` — The names of the named classes or properties the node is related to.

**Implementation Details:**
- Key calls: `self.uri_to_python_name`, `self.graph.objects`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:57 (RDFGraphExtractor.mutually_related_names)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:90 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:89 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:108 (RDFClassExtractor.named_superclasses)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:267 (RDFPropertyExtractor.extract)`

#### `RDFGraphExtractor.mutually_related_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L48-L61`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L48-L61) (14 LOC)

```python
def mutually_related_names(self, *, node: rdflib.URIRef | rdflib.BNode, relation: rdflib.URIRef) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `rdflib.URIRef | rdflib.BNode` — A class or property.
- `relation`: `rdflib.URIRef` — A symmetric relation, such as `owl:equivalentProperty`.

**Returns:** `list[str]` — The names of the named classes or properties the relation is stated between the node and, in either direction.

**Implementation Details:**
- Key calls: `self.related_names`, `self.uri_to_python_name`, `self.graph.subjects`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:238 (RDFPropertyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:260 (RDFPropertyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:257 (RDFPropertyExtractor.extract)`

### Class `RDFClassExtractor`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L65-L220`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L65-L220) | **Bases:** `RDFGraphExtractor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Extractor for OWL Class information from an RDF graph.

#### `RDFClassExtractor.extract`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L70-L98`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L70-L98) (29 LOC)

```python
def extract(self, *, class_uri: rdflib.URIRef | rdflib.BNode) -> ClassInfo
```

**Explanation:** Extracts a `ClassInfo` record for a named `rdflib.URIRef` or anonymous `rdflib.BNode` class expression from the RDF graph. Computes named superclasses via `named_superclasses` (falling back to `named_conjuncts_of` for unattached blank nodes and defaulting to `['Symbol']` when empty), identifies `is_description_for` via `described_class`, and collects `owl:disjointWith`, `owl:equivalentClass`, anonymous intersection/union `has_descriptions`, `rdfs:label`, and `rdfs:comment` metadata.

**Parameters:**
- `class_uri`: `rdflib.URIRef | rdflib.BNode` — A named class or an anonymous class expression.

**Returns:** `ClassInfo` — The information about the class. An anonymous class expression describing no named class is a subclass of the named classes it intersects.

**Implementation Details:**
- Key calls: `ClassInfo`, `str`, `self.related_names`, `self.description_names`, `self.label`, `self.comment`, `isinstance`, `self.python_name_of_node`, `self.described_class`, `self.named_conjuncts_of` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 32)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:382 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:371 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:365 (RDFOntologyExtractor.extract)`
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:68 (test_a_class_records_its_named_superclass)`, `test/krrood_test/test_ontomatic/test_extraction.py:77 (test_a_class_without_a_superclass_derives_from_symbol)`, `test/krrood_test/test_ontomatic/test_extraction.py:86 (test_a_class_keeps_its_label_and_comment)`, `test/krrood_test/test_ontomatic/test_extraction.py:132 (test_a_class_records_the_named_classes_it_is_disjoint_with)`, `test/krrood_test/test_ontomatic/test_extraction.py:143 (test_a_class_records_the_named_classes_it_is_equivalent_to)` (+27 more)

#### `RDFClassExtractor.named_superclasses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L100-L113`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L100-L113) (14 LOC)

```python
def named_superclasses(self, *, class_uri: rdflib.URIRef | rdflib.BNode) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_uri`: `rdflib.URIRef | rdflib.BNode` — A named class or an anonymous class expression.

**Returns:** `list[str]` — The names of the named classes the class is declared under, each once, and for a named class those its definitions intersect.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`, `isinstance`, `superclasses.extend`, `self.named_conjuncts_of_definitions`, `self.related_names`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:76 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:140 (RDFClassExtractor.described_class)`

#### `RDFClassExtractor.description_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L115-L131`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L115-L131) (17 LOC)

```python
def description_names(self, *, class_uri: rdflib.URIRef | rdflib.BNode) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_uri`: `rdflib.URIRef | rdflib.BNode` — A named class or an anonymous class expression.

**Returns:** `list[str]` — The names of the anonymous intersections and unions the class is declared under.

**Implementation Details:**
- Key calls: `self.python_name_of_node`, `self.graph.objects`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:94 (RDFClassExtractor.extract)`

#### `RDFClassExtractor.described_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L133-L151`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L133-L151) (19 LOC)

```python
def described_class(self, *, class_expression: rdflib.BNode) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_expression`: `rdflib.BNode` — An anonymous class expression.

**Returns:** `str | None` — The name of the named class the expression describes: the one it is declared under, else the one declared under it, else the one it defines.

**Implementation Details:**
- Key calls: `self.defined_class`, `len`, `AmbiguousDescribedClass`, `self.python_name_of_node`, `self.named_superclasses`, `self.uri_to_python_name`, `self.graph.subjects`
- Raises: `AmbiguousDescribedClass` (When it is declared under, or over, several.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:80 (RDFClassExtractor.extract)`

#### `RDFClassExtractor.defined_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L153-L165`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L153-L165) (13 LOC)

```python
def defined_class(self, *, class_expression: rdflib.BNode) -> Optional[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_expression`: `rdflib.BNode` — An anonymous class expression.

**Returns:** `Optional[str]` — The name of the named class the expression is the `owl:equivalentClass` of, or None when it is the definition of no named class.

**Implementation Details:**
- Key calls: `self.graph.subjects`, `self.graph.objects`, `isinstance`, `self.uri_to_python_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:151 (RDFClassExtractor.described_class)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:176 (RDFClassExtractor.is_attached_to_a_named_class)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:193 (RDFClassExtractor.named_class_defined_alike)`

#### `RDFClassExtractor.is_attached_to_a_named_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L167-L177`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L167-L177) (11 LOC)

```python
def is_attached_to_a_named_class(self, *, class_expression: rdflib.BNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_expression`: `rdflib.BNode` — An anonymous class expression.

**Returns:** `bool` — Whether the expression describes a named class: as its superclass, its subclass or its definition. An expression that only appears inside another one, such as the filler of a restriction, describes none.

**Implementation Details:**
- Key calls: `any`, `self.graph.objects`, `self.graph.subjects`, `self.defined_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:351 (RDFOntologyExtractor.extract)`

#### `RDFClassExtractor.named_class_defined_alike`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L179-L196`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L179-L196) (18 LOC)

```python
def named_class_defined_alike(self, *, class_expression: rdflib.BNode) -> Optional[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_expression`: `rdflib.BNode` — An anonymous intersection.

**Returns:** `Optional[str]` — The name of the named class defined by another intersection of the same members, which the expression therefore stands for, or None.

**Implementation Details:**
- Key calls: `self.graph.subjects`, `self.python_name_of_node`, `self.defined_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:355 (RDFOntologyExtractor.extract)`

#### `RDFClassExtractor.named_conjuncts_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L198-L208`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L198-L208) (11 LOC)

```python
def named_conjuncts_of(self, *, class_expression: rdflib.BNode) -> List[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_expression`: `rdflib.BNode` — An anonymous intersection.

**Returns:** `List[str]` — The names of the named classes among its members.

**Implementation Details:**
- Key calls: `self.uri_to_python_name`, `self.graph.objects`, `self.list_members`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:82 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:219 (RDFClassExtractor.named_conjuncts_of_definitions)`

#### `RDFClassExtractor.named_conjuncts_of_definitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L210-L220`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L210-L220) (11 LOC)

```python
def named_conjuncts_of_definitions(self, *, class_uri: rdflib.URIRef) -> List[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_uri`: `rdflib.URIRef` — A named class.

**Returns:** `List[str]` — The named classes of every intersection the class is defined by (`owl:equivalentClass`), each of which is a superclass of the class.

**Implementation Details:**
- Key calls: `self.graph.objects`, `self.named_conjuncts_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:111 (RDFClassExtractor.named_superclasses)`

### Class `RDFPropertyExtractor`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L224-L279`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L224-L279) | **Bases:** `RDFGraphExtractor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Extractor for OWL Property information from an RDF graph.

#### `RDFPropertyExtractor.extract`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L229-L279`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L229-L279) (51 LOC)

```python
def extract(self, *, property_uri: rdflib.URIRef) -> PropertyInfo
```

**Explanation:** Extracts a `PropertyInfo` record for a named OWL property URI from the RDF graph. Determines `PropertyType.DATA_PROPERTY` vs. `PropertyType.OBJECT_PROPERTY` from `rdf:type` triples, derives snake_case `field_name` and CamelCase `descriptor_name`, gathers domains, ranges, superproperties, mutually related `equivalent_properties`, `disjoint_properties`, and sorted `inverses` (picking the alphabetically first as `inverse_of`), and populates boolean OWL characteristic flags (`is_transitive`, `is_symmetric`, `is_asymmetric`, `is_reflexive`, `is_irreflexive`, `is_functional`).

**Parameters:**
- `property_uri`: `rdflib.URIRef` — A named property.

**Returns:** `PropertyInfo` — The information about the property. Of several inverses, the first by name is its inverse.

**Implementation Details:**
- Key calls: `PropertyInfo`, `str`, `self.uri_to_python_name`, `self.graph.objects`, `self.mutually_related_names`, `self.label`, `self.comment`, `to_snake_case`, `to_camel_case`, `self.related_names` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 32)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:395 (RDFOntologyExtractor.extract)`
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:68 (test_a_class_records_its_named_superclass)`, `test/krrood_test/test_ontomatic/test_extraction.py:77 (test_a_class_without_a_superclass_derives_from_symbol)`, `test/krrood_test/test_ontomatic/test_extraction.py:86 (test_a_class_keeps_its_label_and_comment)`, `test/krrood_test/test_ontomatic/test_extraction.py:132 (test_a_class_records_the_named_classes_it_is_disjoint_with)`, `test/krrood_test/test_ontomatic/test_extraction.py:143 (test_a_class_records_the_named_classes_it_is_equivalent_to)` (+27 more)

### Class `RDFOntologyExtractor`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L283-L455`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L283-L455) | **Bases:** `HasRDFGraph` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Reads the information about a whole ontology out of its RDF graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `predefined_data_types` | `Dict[str, Dict[str, str]]` | `field(default_factory=dict)` | Manual type overrides for properties. |
| `classes` | `Dict[str, ClassInfo]` | `field(default_factory=dict, init=False)` | The named classes read so far, by name. |
| `class_descriptions` | `Dict[str, ClassInfo]` | `field(default_factory=dict, init=False)` | The anonymous classes that describe a named class, by the name of that class. |
| `properties` | `Dict[str, PropertyInfo]` | `field(default_factory=dict, init=False)` | The properties read so far, by name. |
| `ontology_label` | `Optional[str]` | `field(default=None, init=False)` | The label of the ontology. |

#### `RDFOntologyExtractor.class_extractor`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L314-L318`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L314-L318) (5 LOC)

```python
@cached_property
def class_extractor(self) -> RDFClassExtractor
```

**Explanation:** Reads the classes of the graph.

**Returns:** `RDFClassExtractor` — Returns `RDFClassExtractor(graph=self.graph)`.

**Implementation Details:**
- Key calls: `RDFClassExtractor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:382 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:371 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:365 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:355 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:351 (RDFOntologyExtractor.extract)`

#### `RDFOntologyExtractor.property_extractor`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L321-L325`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L321-L325) (5 LOC)

```python
@cached_property
def property_extractor(self) -> RDFPropertyExtractor
```

**Explanation:** Reads the properties of the graph.

**Returns:** `RDFPropertyExtractor` — Returns `RDFPropertyExtractor(graph=self.graph)`.

**Implementation Details:**
- Key calls: `RDFPropertyExtractor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:395 (RDFOntologyExtractor.extract)`

#### `RDFOntologyExtractor.extract`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L327-L420`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L327-L420) (94 LOC)

```python
def extract(self) -> OntologyInfo
```

**Explanation:** Entry point that scans the entire `rdflib.Graph` and returns a populated `OntologyInfo` object. Resolves the ontology label from `owl:Ontology` (defaulting to `'Thing'`), iterates over `owl:Class` subjects while filtering unattached anonymous unions and redundant intersections, expands `owl:unionOf` definitions so member classes inherit union superclasses, and merges `owl:ObjectProperty`, `owl:DatatypeProperty`, and `owl:TransitiveProperty` declarations into `self.properties`. Currently exercised directly by tests (33 test calls) as the extraction stage of the ontology-to-Python pipeline.

**Returns:** `OntologyInfo` — The information about the ontology: its classes, its class descriptions and its properties.

**Implementation Details:**
- Mutates state: `self.ontology_label`
- Key calls: `OntologyInfo`, `self.graph.subjects`, `isinstance`, `self.property_extractor.extract`, `sorted`, `set`, `list`, `self.graph.objects`, `self.class_extractor.is_attached_to_a_named_class`, `self.class_extractor.named_class_defined_alike` (+6 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (33 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 33)
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:68 (test_a_class_records_its_named_superclass)`, `test/krrood_test/test_ontomatic/test_extraction.py:77 (test_a_class_without_a_superclass_derives_from_symbol)`, `test/krrood_test/test_ontomatic/test_extraction.py:86 (test_a_class_keeps_its_label_and_comment)`, `test/krrood_test/test_ontomatic/test_extraction.py:132 (test_a_class_records_the_named_classes_it_is_disjoint_with)`, `test/krrood_test/test_ontomatic/test_extraction.py:143 (test_a_class_records_the_named_classes_it_is_equivalent_to)` (+28 more)

#### `RDFOntologyExtractor._register_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L422-L455`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py#L422-L455) (34 LOC)

```python
def _register_class(self, *, class_information: ClassInfo)
```

**Explanation:** Inserts or merges a `ClassInfo` instance into either `self.classes` or `self.class_descriptions`. When a class name already exists in `self.classes`, it merges superclasses (stripping the fallback `'Symbol'` base once concrete superclasses are present), appends missing `declared_properties`, and backfills missing `label` or `comment`; otherwise it routes class expressions with `is_description_for` into `self.class_descriptions` and standalone classes into `self.classes`.

**Contract (Docstring):** Register or update class information.

**Parameters:**
- `class_information`: `ClassInfo`

**Implementation Details:**
- Key calls: `existing.superclasses.append`, `len`, `existing.superclasses.remove`, `existing.declared_properties.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:385 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:378 (RDFOntologyExtractor.extract)`
