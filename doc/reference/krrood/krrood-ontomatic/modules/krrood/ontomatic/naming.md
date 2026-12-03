[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../README.md)

# Module `krrood.ontomatic.naming`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py) (576 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 17 classes, 0 top-level functions, 49 total functions/methods (49 active, 0 test-only, 0 unreferenced)

## Overview

Maps OWL IRIs and anonymous RDF blank-node class expressions into deterministic Python identifiers via `HasRDFGraph` and the `ClassExpression` hierarchy. Supports list-based expressions (`IntersectionOf`, `UnionOf`, `OneOf`), negation (`ComplementOf`, using `owl:disjointWith` union names when declared), property filler restrictions (`SomeValuesFrom`, `AllValuesFrom`, `HasValue`, `HasSelf`), and qualified/unqualified cardinality restrictions (`MinCardinality`, `MaxCardinality`, `ExactCardinality`), dispatching dynamically over leaf subclasses in `ClassExpression.from_node`.

> **Module docstring:** Python names for the IRIs and anonymous class expressions of an OWL ontology, and the
RDF graph that describes them.

## Contents

- **Classes:** [`HasRDFGraph`](#class-hasrdfgraph) (6 methods), [`ClassExpression`](#class-classexpression) (4 methods), [`ListOfMembers`](#class-listofmembers) (4 methods), [`IntersectionOf`](#class-intersectionof) (3 methods), [`UnionOf`](#class-unionof) (3 methods), [`OneOf`](#class-oneof) (3 methods), [`ComplementOf`](#class-complementof) (2 methods), [`Restriction`](#class-restriction) (2 methods), [`FillerRestriction`](#class-fillerrestriction) (1 methods), [`SomeValuesFrom`](#class-somevaluesfrom) (2 methods), [`AllValuesFrom`](#class-allvaluesfrom) (2 methods), [`HasValue`](#class-hasvalue) (2 methods), [`HasSelf`](#class-hasself) (3 methods), [`CardinalityRestriction`](#class-cardinalityrestriction) (3 methods), [`MinCardinality`](#class-mincardinality) (3 methods), [`MaxCardinality`](#class-maxcardinality) (3 methods), [`ExactCardinality`](#class-exactcardinality) (3 methods)

## Classes

### Class `HasRDFGraph`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L26-L96`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L26-L96) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 7 test

Reads what an RDF graph states about its nodes: their names, labels and comments,
and the members of its lists.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `rdflib.Graph` | *(required)* | The graph that describes the nodes. |

#### `HasRDFGraph.uri_to_python_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L38-L46`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L38-L46) (9 LOC)

```python
@staticmethod
def uri_to_python_name(*, uri: Any) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `uri`: `Any` — A named class, individual or property.

**Returns:** `str` — A valid Python identifier for it, or the text of anything else, such as a literal or a blank node.

**Implementation Details:**
- Key calls: `str`, `isinstance`, `re.sub`, `HasRDFGraph.local_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:71 (HasRDFGraph.python_name_of_node)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:308 (ComplementOf.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:330 (Restriction.property_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:43 (RDFGraphExtractor.related_names)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:58 (RDFGraphExtractor.mutually_related_names)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:84 (RDFClassExtractor.extract)` (+7 more)

#### `HasRDFGraph.local_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L50-L58`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L50-L58) (9 LOC)

```python
@staticmethod
@lru_cache(maxsize=None)
def local_name(*, uri: Union[str, rdflib.URIRef]) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `uri`: `Union[str, rdflib.URIRef]` — An IRI.

**Returns:** `str` — The part of the IRI after the last `#`, or else after the last `/`.

**Implementation Details:**
- Key calls: `text.rstrip('/').rsplit`, `text.rstrip`, `text.rsplit`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:45 (HasRDFGraph.uri_to_python_name)`
- Test references: `test/krrood_test/test_ontomatic/test_naming.py:25 (test_the_local_name_follows_a_hash)`, `test/krrood_test/test_ontomatic/test_naming.py:35 (test_the_local_name_follows_the_last_slash)`

#### `HasRDFGraph.python_name_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L60-L71`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L60-L71) (12 LOC)

```python
def python_name_of_node(self, *, node: rdflib.term.Node) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `rdflib.term.Node` — A class, individual, literal or anonymous class expression.

**Returns:** `str` — A valid Python identifier for a named node, the name built from its kind and what it refers to for an anonymous class expression, and the text of a literal.

**Implementation Details:**
- Key calls: `self.uri_to_python_name`, `isinstance`, `ClassExpression.from_node`
- Raises: `UnsupportedClassExpression` (When a blank node is no known kind of anonymous class expression.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:195 (ListOfMembers.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:313 (ComplementOf.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:353 (FillerRestriction.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:487 (CardinalityRestriction.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:79 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:124 (RDFClassExtractor.description_names)` (+3 more)
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:181 (test_an_anonymous_union_superclass_is_a_description_of_the_class)`, `test/krrood_test/test_ontomatic/test_naming.py:101 (test_an_anonymous_class_expression_is_named_for_what_it_describes)`, `test/krrood_test/test_ontomatic/test_naming.py:115 (test_a_node_that_is_no_class_expression_is_refused)`

#### `HasRDFGraph.list_members`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L73-L78`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L73-L78) (6 LOC)

```python
def list_members(self, *, head: rdflib.term.Node) -> list[rdflib.term.Node]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `head`: `rdflib.term.Node` — The first cell of an RDF list.

**Returns:** `list[rdflib.term.Node]` — The members of the list, in order.

**Implementation Details:**
- Key calls: `list`, `Collection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:191 (ListOfMembers.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:206 (RDFClassExtractor.named_conjuncts_of)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:369 (RDFOntologyExtractor.extract)`

#### `HasRDFGraph.label`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L80-L87`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L80-L87) (8 LOC)

```python
def label(self, *, uri: rdflib.term.Node) -> Optional[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `uri`: `rdflib.term.Node` — A class, property or ontology.

**Returns:** `Optional[str]` — Its first `rdfs:label`, if any.

**Implementation Details:**
- Key calls: `self.graph.objects`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:95 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:263 (RDFPropertyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:332 (RDFOntologyExtractor.extract)`

#### `HasRDFGraph.comment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L89-L96`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L89-L96) (8 LOC)

```python
def comment(self, *, uri: rdflib.term.Node) -> Optional[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `uri`: `rdflib.term.Node` — A class, property or ontology.

**Returns:** `Optional[str]` — Its first `rdfs:comment`, if any.

**Implementation Details:**
- Key calls: `self.graph.objects`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:96 (RDFClassExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:264 (RDFPropertyExtractor.extract)`

### Class `ClassExpression`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L103-L152`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L103-L152) | **Bases:** `HasRDFGraph`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

An anonymous OWL class expression, which names itself for what it describes.

Each kind of expression is a subclass without subclasses of its own, which
recognises its own blank nodes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `rdflib.BNode` | *(required)* | The blank node of the expression. |

#### `ClassExpression.from_node`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L117-L129`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L117-L129) (13 LOC)

```python
@classmethod
def from_node(cls, *, graph: rdflib.Graph, node: rdflib.BNode) -> ClassExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graph`: `rdflib.Graph` — The graph that describes the expression.
- `node`: `rdflib.BNode` — The blank node of the expression.

**Returns:** `ClassExpression` — The expression, of the kind the node is.

**Implementation Details:**
- Key calls: `UnsupportedClassExpression`, `sorted`, `set`, `graph.predicates`, `recursive_subclasses`, `kind.__subclasses__`, `kind.is_kind_of`, `kind`
- Raises: `UnsupportedClassExpression` (When the node is no known kind.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:70 (HasRDFGraph.python_name_of_node)`

#### `ClassExpression.defining_predicate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L133-L136`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L133-L136) (4 LOC)

```python
@classproperty
@abstractmethod
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** The predicate that makes a blank node an expression of this kind.

**Returns:** `rdflib.URIRef`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.naming.IntersectionOf.defining_predicate`, `krrood.ontomatic.naming.UnionOf.defining_predicate`, `krrood.ontomatic.naming.OneOf.defining_predicate`, `krrood.ontomatic.naming.ComplementOf.defining_predicate`, `krrood.ontomatic.naming.SomeValuesFrom.defining_predicate`, `krrood.ontomatic.naming.AllValuesFrom.defining_predicate`, `krrood.ontomatic.naming.HasValue.defining_predicate`, `krrood.ontomatic.naming.HasSelf.defining_predicate` (+3 more)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:145 (ClassExpression.is_kind_of)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:192 (ListOfMembers.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:352 (FillerRestriction.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:480 (CardinalityRestriction.python_name)`

#### `ClassExpression.is_kind_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L139-L145`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L139-L145) (7 LOC)

```python
@classmethod
def is_kind_of(cls, *, graph: rdflib.Graph, node: rdflib.BNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graph`: `rdflib.Graph` — The graph that describes the node.
- `node`: `rdflib.BNode` — A blank node.

**Returns:** `bool` — Whether the node is an expression of this kind.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.ontomatic.naming.CardinalityRestriction.is_kind_of`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:470 (CardinalityRestriction.is_kind_of)`

#### `ClassExpression.python_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L149-L152`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L149-L152) (4 LOC)

```python
@property
@abstractmethod
def python_name(self) -> str
```

**Explanation:** The name of the expression, built from its kind and what it refers to.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.naming.ListOfMembers.python_name`, `krrood.ontomatic.naming.ComplementOf.python_name`, `krrood.ontomatic.naming.FillerRestriction.python_name`, `krrood.ontomatic.naming.HasSelf.python_name`, `krrood.ontomatic.naming.CardinalityRestriction.python_name`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:70 (HasRDFGraph.python_name_of_node)`

### Class `ListOfMembers`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L159-L196`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L159-L196) | **Bases:** `ClassExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A class expression over an RDF list of members, named by joining their names.

#### `ListOfMembers.name_prefix`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L166-L169`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L166-L169) (4 LOC)

```python
@classproperty
@abstractmethod
def name_prefix(cls) -> str
```

**Explanation:** The text the name starts with.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.naming.IntersectionOf.name_prefix`, `krrood.ontomatic.naming.UnionOf.name_prefix`, `krrood.ontomatic.naming.OneOf.name_prefix`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:184 (ListOfMembers.join_member_names)`

#### `ListOfMembers.member_separator`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L173-L176`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L173-L176) (4 LOC)

```python
@classproperty
@abstractmethod
def member_separator(cls) -> str
```

**Explanation:** The text between the names of the members.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.naming.IntersectionOf.member_separator`, `krrood.ontomatic.naming.UnionOf.member_separator`, `krrood.ontomatic.naming.OneOf.member_separator`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:184 (ListOfMembers.join_member_names)`

#### `ListOfMembers.join_member_names`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L179-L184`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L179-L184) (6 LOC)

```python
@classmethod
def join_member_names(cls, *, member_names: list[str]) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `member_names`: `list[str]` — The names of the members.

**Returns:** `str` — The prefix and the member names, joined by the separator.

**Implementation Details:**
- Key calls: `cls.member_separator.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:194 (ListOfMembers.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:311 (ComplementOf.python_name)`

#### `ListOfMembers.python_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L187-L196`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L187-L196) (10 LOC)

```python
@property
def python_name(self) -> str
```

**Explanation:** The prefix and the names of the members, joined by the separator.

**Returns:** `str` — Returns `self.join_member_names(member_names=[self.python_name_of_node(node=member) for member in members])`.

**Implementation Details:**
- Key calls: `self.join_member_names`, `self.python_name_of_node`, `self.list_members`, `self.graph.value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.python_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.python_name`

### Class `IntersectionOf`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L200-L224`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L200-L224) | **Bases:** `ListOfMembers` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals of every one of the member classes (`owl:intersectionOf`).

#### `IntersectionOf.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L206-L210`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L206-L210) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:intersectionOf`, which states the list of member classes.

**Returns:** `rdflib.URIRef` — Returns `OWL.intersectionOf`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `IntersectionOf.name_prefix`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L213-L217`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L213-L217) (5 LOC)

```python
@classproperty
def name_prefix(cls) -> str
```

**Explanation:** Nothing: the name is the members' names alone.

**Returns:** `str` — Returns `''`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ListOfMembers.name_prefix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ListOfMembers.name_prefix`

#### `IntersectionOf.member_separator`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L220-L224`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L220-L224) (5 LOC)

```python
@classproperty
def member_separator(cls) -> str
```

**Explanation:** `AND`, as an individual is of every member.

**Returns:** `str` — Returns `'AND'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ListOfMembers.member_separator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ListOfMembers.member_separator`

### Class `UnionOf`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L228-L252`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L228-L252) | **Bases:** `ListOfMembers` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The individuals of any of the member classes (`owl:unionOf`).

#### `UnionOf.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L234-L238`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L234-L238) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:unionOf`, which states the list of member classes.

**Returns:** `rdflib.URIRef` — Returns `OWL.unionOf`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `UnionOf.name_prefix`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L241-L245`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L241-L245) (5 LOC)

```python
@classproperty
def name_prefix(cls) -> str
```

**Explanation:** Nothing: the name is the members' names alone.

**Returns:** `str` — Returns `''`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ListOfMembers.name_prefix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ListOfMembers.name_prefix`

#### `UnionOf.member_separator`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L248-L252`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L248-L252) (5 LOC)

```python
@classproperty
def member_separator(cls) -> str
```

**Explanation:** `OR`, as an individual is of any member.

**Returns:** `str` — Returns `'OR'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ListOfMembers.member_separator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ListOfMembers.member_separator`

### Class `OneOf`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L256-L280`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L256-L280) | **Bases:** `ListOfMembers` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Exactly the member individuals (`owl:oneOf`).

#### `OneOf.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L262-L266`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L262-L266) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:oneOf`, which states the list of member individuals.

**Returns:** `rdflib.URIRef` — Returns `OWL.oneOf`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `OneOf.name_prefix`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L269-L273`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L269-L273) (5 LOC)

```python
@classproperty
def name_prefix(cls) -> str
```

**Explanation:** `OneOf`, which marks an enumeration of individuals.

**Returns:** `str` — Returns `'OneOf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ListOfMembers.name_prefix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ListOfMembers.name_prefix`

#### `OneOf.member_separator`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L276-L280`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L276-L280) (5 LOC)

```python
@classproperty
def member_separator(cls) -> str
```

**Explanation:** Nothing: the individuals' names follow each other.

**Returns:** `str` — Returns `''`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ListOfMembers.member_separator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ListOfMembers.member_separator`

### Class `ComplementOf`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L287-L313`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L287-L313) | **Bases:** `ClassExpression` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals not of a class (`owl:complementOf`), named for the classes that
class is declared disjoint with, or else as its negation.

#### `ComplementOf.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L294-L298`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L294-L298) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:complementOf`, which states the complemented class.

**Returns:** `rdflib.URIRef` — Returns `OWL.complementOf`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `ComplementOf.python_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L301-L313`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L301-L313) (13 LOC)

```python
@property
def python_name(self) -> str
```

**Explanation:** The names of the classes the complemented class is disjoint with, joined as
their `UnionOf`, or else `Not` and its name.

**Returns:** `str` — Returns `UnionOf.join_member_names(member_names=disjoint_names) or 'Not' + self.python_name_of_node(node=complemented)`.

**Implementation Details:**
- Key calls: `UnionOf.join_member_names`, `self.python_name_of_node`, `self.uri_to_python_name`, `self.graph.objects`, `self.graph.value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.python_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.python_name`

### Class `Restriction`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L320-L337`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L320-L337) | **Bases:** `ClassExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The individuals whose values of a property (`owl:onProperty`) satisfy a condition.

#### `Restriction.property_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L326-L330`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L326-L330) (5 LOC)

```python
@property
def property_name(self) -> str
```

**Explanation:** The name of the restricted property.

**Returns:** `str` — Returns `self.uri_to_python_name(uri=self.graph.value(self.node, OWL.onProperty))`.

**Implementation Details:**
- Key calls: `self.uri_to_python_name`, `self.graph.value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:353 (FillerRestriction.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:444 (HasSelf.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:489 (CardinalityRestriction.python_name)`

#### `Restriction.condition_word`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L334-L337`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L334-L337) (4 LOC)

```python
@classproperty
@abstractmethod
def condition_word(cls) -> str
```

**Explanation:** The word between the property and the condition in the name.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.naming.SomeValuesFrom.condition_word`, `krrood.ontomatic.naming.AllValuesFrom.condition_word`, `krrood.ontomatic.naming.HasValue.condition_word`, `krrood.ontomatic.naming.HasSelf.condition_word`, `krrood.ontomatic.naming.MinCardinality.condition_word`, `krrood.ontomatic.naming.MaxCardinality.condition_word`, `krrood.ontomatic.naming.ExactCardinality.condition_word`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:353 (FillerRestriction.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:489 (CardinalityRestriction.python_name)`

### Class `FillerRestriction`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L341-L353`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L341-L353) | **Bases:** `Restriction`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A restriction of the values of a property to a class, an individual or a literal,
the filler stated under the defining predicate.

#### `FillerRestriction.python_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L348-L353`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L348-L353) (6 LOC)

```python
@property
def python_name(self) -> str
```

**Explanation:** The property's name, the condition word and the filler's name.

**Returns:** `str` — Returns `f'{self.property_name}{self.condition_word}{self.python_name_of_node(node=filler)}'`.

**Implementation Details:**
- Key calls: `self.python_name_of_node`, `self.graph.value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.python_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.python_name`

### Class `SomeValuesFrom`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L357-L374`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L357-L374) | **Bases:** `FillerRestriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals with at least one value of the property in the filler class.

#### `SomeValuesFrom.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L363-L367`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L363-L367) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:someValuesFrom`, which states the filler class.

**Returns:** `rdflib.URIRef` — Returns `OWL.someValuesFrom`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `SomeValuesFrom.condition_word`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L370-L374`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L370-L374) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `SOME`, as some value is in the filler class.

**Returns:** `str` — Returns `'SOME'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.Restriction.condition_word) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`

### Class `AllValuesFrom`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L378-L395`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L378-L395) | **Bases:** `FillerRestriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals whose values of the property are all in the filler class.

#### `AllValuesFrom.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L384-L388`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L384-L388) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:allValuesFrom`, which states the filler class.

**Returns:** `rdflib.URIRef` — Returns `OWL.allValuesFrom`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `AllValuesFrom.condition_word`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L391-L395`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L391-L395) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `ALL`, as all values are in the filler class.

**Returns:** `str` — Returns `'ALL'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.Restriction.condition_word) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`

### Class `HasValue`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L399-L416`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L399-L416) | **Bases:** `FillerRestriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals with the filler individual or literal as a value of the property.

#### `HasValue.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L405-L409`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L405-L409) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:hasValue`, which states the filler individual or literal.

**Returns:** `rdflib.URIRef` — Returns `OWL.hasValue`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `HasValue.condition_word`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L412-L416`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L412-L416) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `HAS`, as the filler is one of the values.

**Returns:** `str` — Returns `'HAS'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.Restriction.condition_word) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`

### Class `HasSelf`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L420-L444`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L420-L444) | **Bases:** `Restriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals that are a value of the property for themselves.

#### `HasSelf.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L426-L430`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L426-L430) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:hasSelf`, which states that the individual relates to itself.

**Returns:** `rdflib.URIRef` — Returns `OWL.hasSelf`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `HasSelf.condition_word`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L433-L437`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L433-L437) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `SELF`, as the individual is its own value.

**Returns:** `str` — Returns `'SELF'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:444 (HasSelf.python_name)`

#### `HasSelf.python_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L440-L444`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L440-L444) (5 LOC)

```python
@property
def python_name(self) -> str
```

**Explanation:** The property's name and the condition word.

**Returns:** `str` — Returns `f'{self.property_name}{self.condition_word}'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.python_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.python_name`

### Class `CardinalityRestriction`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L451-L489`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L451-L489) | **Bases:** `Restriction`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A bound on the number of values of a property, of any class or, when qualified, of
one class (`owl:onClass`) or data range (`owl:onDataRange`).

#### `CardinalityRestriction.qualified_predicate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L459-L462`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L459-L462) (4 LOC)

```python
@classproperty
@abstractmethod
def qualified_predicate(cls) -> rdflib.URIRef
```

**Explanation:** The predicate that states the bound on the values of one class or data range.

**Returns:** `rdflib.URIRef`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.ontomatic.naming.MinCardinality.qualified_predicate`, `krrood.ontomatic.naming.MaxCardinality.qualified_predicate`, `krrood.ontomatic.naming.ExactCardinality.qualified_predicate`
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:471 (CardinalityRestriction.is_kind_of)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:482 (CardinalityRestriction.python_name)`

#### `CardinalityRestriction.is_kind_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L465-L472`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L465-L472) (8 LOC)

```python
@classmethod
def is_kind_of(cls, *, graph: rdflib.Graph, node: rdflib.BNode) -> bool
```

**Explanation:** Whether the node states the bound qualified or not, extending
`ClassExpression.is_kind_of`.

**Parameters:**
- `graph`: `rdflib.Graph` — The graph that describes the node.
- `node`: `rdflib.BNode` — A blank node.

**Returns:** `bool` — Whether the node is an expression of this kind.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().is_kind_of`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.is_kind_of`
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:125 (ClassExpression.from_node)`

#### `CardinalityRestriction.python_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L475-L489`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L475-L489) (15 LOC)

```python
@property
def python_name(self) -> str
```

**Explanation:** The property's name, the condition word, the bound and the name of the
qualifying class or data range, if any.

**Returns:** `str` — Returns `f'{self.property_name}{self.condition_word}{bound}{qualifier_name}'`.

**Implementation Details:**
- Key calls: `self.python_name_of_node`, `self.graph.value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.python_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.python_name`

### Class `MinCardinality`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L493-L518`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L493-L518) | **Bases:** `CardinalityRestriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals with at least the bound number of values of the property.

#### `MinCardinality.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L499-L503`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L499-L503) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:minCardinality`, which states the lower bound.

**Returns:** `rdflib.URIRef` — Returns `OWL.minCardinality`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `MinCardinality.qualified_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L506-L511`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L506-L511) (6 LOC)

```python
@classproperty
def qualified_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:minQualifiedCardinality`, which states the lower bound on the values of
one class.

**Returns:** `rdflib.URIRef` — Returns `OWL.minQualifiedCardinality`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.CardinalityRestriction.qualified_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.CardinalityRestriction.qualified_predicate`

#### `MinCardinality.condition_word`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L514-L518`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L514-L518) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `MIN`, as the bound is the least number of values.

**Returns:** `str` — Returns `'MIN'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.Restriction.condition_word) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`

### Class `MaxCardinality`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L522-L547`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L522-L547) | **Bases:** `CardinalityRestriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals with at most the bound number of values of the property.

#### `MaxCardinality.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L528-L532`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L528-L532) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:maxCardinality`, which states the upper bound.

**Returns:** `rdflib.URIRef` — Returns `OWL.maxCardinality`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `MaxCardinality.qualified_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L535-L540`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L535-L540) (6 LOC)

```python
@classproperty
def qualified_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:maxQualifiedCardinality`, which states the upper bound on the values of
one class.

**Returns:** `rdflib.URIRef` — Returns `OWL.maxQualifiedCardinality`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.CardinalityRestriction.qualified_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.CardinalityRestriction.qualified_predicate`

#### `MaxCardinality.condition_word`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L543-L547`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L543-L547) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `MAX`, as the bound is the greatest number of values.

**Returns:** `str` — Returns `'MAX'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.Restriction.condition_word) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`

### Class `ExactCardinality`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L551-L576`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L551-L576) | **Bases:** `CardinalityRestriction` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The individuals with exactly the bound number of values of the property.

#### `ExactCardinality.defining_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L557-L561`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L557-L561) (5 LOC)

```python
@classproperty
def defining_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:cardinality`, which states the exact number.

**Returns:** `rdflib.URIRef` — Returns `OWL.cardinality`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.ClassExpression.defining_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.ClassExpression.defining_predicate`

#### `ExactCardinality.qualified_predicate`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L564-L569`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L564-L569) (6 LOC)

```python
@classproperty
def qualified_predicate(cls) -> rdflib.URIRef
```

**Explanation:** `owl:qualifiedCardinality`, which states the exact number of values of one
class.

**Returns:** `rdflib.URIRef` — Returns `OWL.qualifiedCardinality`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.CardinalityRestriction.qualified_predicate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.CardinalityRestriction.qualified_predicate`

#### `ExactCardinality.condition_word`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:L572-L576`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py#L572-L576) (5 LOC)

```python
@classproperty
def condition_word(cls) -> str
```

**Explanation:** `EXACTLY`, as the bound is the exact number of values.

**Returns:** `str` — Returns `'EXACTLY'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ontomatic.naming.Restriction.condition_word) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ontomatic.naming.Restriction.condition_word`
