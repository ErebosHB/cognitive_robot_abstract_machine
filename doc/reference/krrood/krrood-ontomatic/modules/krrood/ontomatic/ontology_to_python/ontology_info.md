[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.ontology_to_python.ontology_info`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py) (385 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 5 classes, 0 top-level functions, 5 total functions/methods (2 active, 1 test-only, 2 unreferenced)

## Overview

Defines the intermediate representation dataclasses (`RoleTakerInfo`, `HasOntologyInfo`, `ClassInfo`, `PropertyInfo`, and `OntologyInfo`) used when converting an OWL ontology to Python classes and property descriptors. Tracks class inheritance graphs, role-taker metadata, sufficient vs. necessary EQL/Python axioms, property domain/range specializations, OWL characteristics, and property chain axioms, with `DataclassDeepcopyMixin` sharing the owning `OntologyInfo` reference across copies.

> **Module docstring:** The information about an OWL ontology the converter works on: its classes, its properties and the ontology as a whole.

## Contents

- **Classes:** [`RoleTakerInfo`](#class-roletakerinfo) (0 methods), [`HasOntologyInfo`](#class-hasontologyinfo) (0 methods), [`ClassInfo`](#class-classinfo) (0 methods), [`PropertyInfo`](#class-propertyinfo) (0 methods), [`OntologyInfo`](#class-ontologyinfo) (5 methods)

## Classes

### Class `RoleTakerInfo`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L23-L36`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L23-L36) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Information about a class that acts as a role taker.
Used when a class is determined to be a 'role' of another class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* | The name of the role-taker class. |
| `field_name` | `str` | *(required)* | The name of the field holding the role taker. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasOntologyInfo`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L40-L50`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L40-L50) | **Bases:** `DataclassDeepcopyMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Part of an ontology, which a deep copy keeps pointing at.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ontology` | `OntologyInfo \| None` | `field(default=None, repr=False, metadata={DeepCopyOfField: DeepCopyOfField.SHARED})` | The ontology this belongs to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClassInfo`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L54-L142`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L54-L142) | **Bases:** `HasOntologyInfo`, `HashedByIdentity` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 8 prod, 4 test

Maintains all metadata, inheritance, and property associations for an OWL class.
Used during the code generation process to represent a Python class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the generated class. |
| `uri` | `str` | *(required)* | The IRI of the OWL class. |
| `superclasses` | `List[str]` | `field(default_factory=list)` | The names of the classes the class is declared a subclass of. |
| `base_classes` | `List[str]` | `field(default_factory=list)` | The names of the classes the generated class inherits from. |
| `all_base_classes` | `List[str]` | `field(default_factory=list)` | The names of all classes the class inherits from, directly or not. |
| `all_base_classes_including_role_takers` | `List[str]` | `field(default_factory=list)` | The names of all classes the class inherits from or is a role of, directly or not. |
| `base_classes_for_topological_sort` | `List[str]` | `field(default_factory=list)` | The names of the classes that must be generated before the class. |
| `disjoint_with` | `List[str]` | `field(default_factory=list)` | The names of the classes declared disjoint with the class. |
| `equivalent_classes` | `List[str]` | `field(default_factory=list)` | The names of the named classes declared equivalent to the class. |
| `is_description_for` | `Optional[str]` | `None` | The name of the named class this anonymous class expression describes, if it describes one. |
| `has_descriptions` | `List[str]` | `field(default_factory=list)` | The names of the anonymous class expressions describing the class. |
| `label` | `Optional[str]` | `None` | The label of the class, rendered into its docstring. |
| `comment` | `Optional[str]` | `None` | The comment of the class, rendered into its docstring. |
| `add_role_taker` | `bool` | `True` | Whether the generated class is a role and gets its role-taker type as a generic parameter. |
| `role_taker` | `Optional[RoleTakerInfo]` | `None` | The class the class is a role of, if it is a role. |
| `declared_properties` | `List[str]` | `field(default_factory=list)` | The names of the properties whose fields the generated class declares. |
| `axioms` | `List[str]` | `field(default_factory=list)` | EQL conditions of the sufficient conditions (owl:equivalentClass definitions and general class axioms with the class as superclass). Only these are used to classify individuals. |
| `axioms_python` | `List[str]` | `field(default_factory=list)` | Python conditions of the sufficient conditions, see `axioms`. |
| `axioms_setup` | `List[str]` | `field(default_factory=list)` | The statements declaring the variables the entity-query-language conditions of `axioms` quantify over. |
| `necessary_axioms_python` | `List[str]` | `field(default_factory=list)` | Python conditions of the necessary conditions (restrictions in superclass position, i.e. rdfs:subClassOf of the class). They hold for every member of the class but do not make an individual a member, so they are not used for classification. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PropertyInfo`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L146-L291`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L146-L291) | **Bases:** `HasOntologyInfo`, `HashedByIdentity` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 5 test

Maintains metadata, domains, ranges, and inheritance for an OWL property.
Used during the code generation process to represent a Python property or descriptor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the property in the ontology. |
| `uri` | `str` | *(required)* | The IRI of the property. |
| `type` | `PropertyType` | *(required)* | Whether the property relates individuals to individuals or to literals. |
| `domains` | `List[str]` | `field(default_factory=list)` | The names of the classes whose individuals the property relates. |
| `ranges` | `List[str]` | `field(default_factory=list)` | The names of the classes, or of the Python types of the literals, the property relates individuals to. |
| `range_uris` | `List[Any]` | `field(default_factory=list)` | The IRIs of the ranges. |
| `label` | `Optional[str]` | `None` | The label of the property, rendered as a comment of its fields. |
| `comment` | `Optional[str]` | `None` | The comment of the property, rendered as a comment of its fields. |
| `field_name` | `str` | `''` | The name of the field holding the values of the property. |
| `descriptor_name` | `str` | `''` | The name of the descriptor class of the property. |
| `equivalent_properties` | `List[str]` | `field(default_factory=list)` | The names of the properties declared equivalent to the property. |
| `disjoint_properties` | `List[str]` | `field(default_factory=list)` | The names of the properties declared disjoint with the property. |
| `is_symmetric` | `bool` | `False` | Whether the property is symmetric. |
| `is_reflexive` | `bool` | `False` | Whether the property is reflexive. |
| `is_asymmetric` | `bool` | `False` | Whether the property is asymmetric. |
| `is_irreflexive` | `bool` | `False` | Whether the property is irreflexive. |
| `superproperties` | `List[str]` | `field(default_factory=list)` | The names of the properties the property is declared a subproperty of. |
| `all_superproperties` | `List[str]` | `field(default_factory=list)` | The names of all superproperties of the property, directly or not. |
| `inverses` | `List[str]` | `field(default_factory=list)` | The names of the properties declared inverse to the property. |
| `inverse_of` | `Optional[str]` | `None` | The name of the property the property is the inverse of, if any. |
| `inverse_target_is_prior` | `bool` | `False` | Whether the descriptor class of the inverse is rendered before the descriptor class of the property. |
| `is_transitive` | `bool` | `False` | Whether the property is transitive. |
| `is_functional` | `bool` | `False` | Whether the property is functional, so that its field holds one value. |
| `is_specialized` | `bool` | `False` | Whether the property is narrowed for one class, with a range of its own. |
| `declared_domains` | `List[str]` | `field(default_factory=list)` | The names of the classes that declare a field for the property. |
| `rdfs_domains` | `List[str]` | `field(default_factory=list)` | Names of the named classes declared with rdfs:domain for this property in the ontology. |
| `rdfs_ranges` | `List[str]` | `field(default_factory=list)` | Names of the named classes declared with rdfs:range for this property in the ontology. |
| `_overrides_for` | `List[str]` | `field(default_factory=list)` | The names of the classes whose field type of the property is predefined. |
| `_predefined_data_type` | `bool` | `False` | Whether the type of the property's values is predefined instead of inferred. |
| `data_type_hint_inner` | `Optional[str]` | `None` | The Python type of a value of a data property. |
| `object_range_hint` | `Optional[str]` | `None` | The Python type annotation of a value of an object property. |
| `base_descriptors` | `List[str]` | `field(default_factory=list)` | The names of the classes the descriptor class of the property inherits from. |
| `equivalent_properties_descriptor_names` | `List[str]` | `field(default_factory=list)` | The names of the descriptor classes of the equivalent properties. |
| `disjoint_properties_descriptor_names` | `List[str]` | `field(default_factory=list)` | The names of the descriptor classes of the disjoint properties. |
| `chain_axioms` | `List[List[str]]` | `field(default_factory=list)` | The names of the descriptor classes of every property chain implying the property. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OntologyInfo`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L295-L385`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L295-L385) | **Bases:** `HashedByIdentity` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 4 prod, 6 test

Information about the ontology.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `rdflib.Graph` | *(required)* | The RDF graph of the ontology. |
| `classes` | `Dict[str, ClassInfo]` | `field(default_factory=dict)` | The classes to generate, by name. |
| `class_descriptions` | `Dict[str, ClassInfo]` | `field(default_factory=dict)` | The anonymous class expressions describing a named class, by the name of that class. |
| `original_properties` | `Dict[str, PropertyInfo]` | `field(default_factory=dict)` | The properties as the ontology declares them, by name. |
| `predefined_data_types` | `Optional[Dict[str, Dict[str, str]]]` | `None` | The predefined Python types of the fields of classes, by class name and field name. |
| `ontology_label` | `str` | `'Thing'` | The label of the ontology, naming its base class. |
| `role_class_name` | `str` | `Role.__name__` | The name of the role class generated classes take roles from. |
| `_properties` | `Optional[Dict[str, PropertyInfo]]` | `None` | The properties as inferred, computed once from `original_properties`. |
| `property_restrictions` | `Dict[str, Dict[str, set]]` | `field(default_factory=dict)` | The classes each property is restricted to, by the name of the restricted class and of the property. |

#### `OntologyInfo.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L335-L342`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L335-L342) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Link the classes and properties to the ontology.

**Implementation Details:**
- Key calls: `self.classes.values`, `self.original_properties.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OntologyInfo.description_for`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L344-L351`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L344-L351) (8 LOC)

```python
def description_for(self, *, description_name: str) -> Optional[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `description_name`: `str`

**Returns:** `Optional[str]` — The name of the named class the anonymous class expression of this name describes, if any.

**Implementation Details:**
- Key calls: `self.class_descriptions.items`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OntologyInfo.properties`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L354-L363`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L354-L363) (10 LOC)

```python
@property
def properties(self)
```

**Explanation:** The properties as inferred, copies of `original_properties` the inference completes.

**Returns:** Returns `self._properties`.

**Implementation Details:**
- Mutates state: `self._properties`
- Key calls: `deepcopy`, `self.original_properties.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:411 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:399 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:398 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:417 (RDFOntologyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:67 (PropertyChain.positions_of)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:96 (PropertyChainPosition.descriptors_before)` (+1 more)
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:517 (test_the_ontology_holds_its_named_classes_and_its_properties)`, `test/krrood_test/test_ontomatic/test_ontology_info.py:65 (test_a_copied_property_of_an_ontology_shares_only_the_ontology)`

#### `OntologyInfo.base_class_name`

- **Kind:** `cached_property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L366-L375`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L366-L375) (10 LOC)

```python
@cached_property
def base_class_name(self)
```

**Explanation:** The name of the base class every generated class inherits from.

**Returns:** Returns `base_class_name`.

**Implementation Details:**
- Key calls: `base_class_name.endswith`, `to_camel_case`, `re.sub('\\W+', '_', self.ontology_label).strip`, `re.sub`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_ontomatic/test_ontology_info.py:131 (test_the_base_class_is_named_for_the_ontology_label)`

#### `OntologyInfo.class_ancestors`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L378-L385`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py#L378-L385) (8 LOC)

```python
@cached_property
def class_ancestors(self) -> Dict[str, Set[str]]
```

**Explanation:** The class ancestors map as a dictionary mapping class names to their ancestors.

**Returns:** `Dict[str, Set[str]]` — Returns `{name: set(class_information.all_base_classes) for name, class_information in self.classes.items()}`.

**Implementation Details:**
- Key calls: `set`, `self.classes.items`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
