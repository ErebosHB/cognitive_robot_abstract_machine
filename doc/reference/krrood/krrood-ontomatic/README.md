[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-ontomatic` — OWL Ontology Extraction & Runtime Property Descriptors

## 1. Overview & Role in CRAM

`krrood-ontomatic` (`krrood.ontomatic`) bridges OWL/RDF knowledge representation with KRROOD's object-oriented Python dataclasses and `SymbolGraph`. It provides two complementary layers:

1. **Runtime Property Descriptors & Eager OWL Inference (`property_descriptor/`)**: Attaches OWL object-property semantics (domain/range maps, superproperties, equivalent properties, inverse properties, symmetry, transitivity, asymmetry/reflexivity/irreflexivity markers, and arbitrary property chains) directly onto Python dataclass fields via `PropertyDescriptor`. Every attribute assignment or monitored container mutation (`MonitoredList`, `MonitoredSet`) records a `PropertyDescriptorRelation` edge in `SymbolGraph`, resolves multi-object individuals across a root role taker and its `Role` instances, eagerly materializes forward-chained OWL inferences onto both Python attributes and the graph, and retains full derivation provenance (`explain()`).
2. **OWL/RDF Ontology Extraction & Naming (`naming.py`, `ontology_to_python/`)**: Reads OWL/RDF graphs via `rdflib` (`RDFOntologyExtractor`), synthesizes deterministic Python names for IRIs and anonymous RDF blank-node class expressions (`ClassExpression` hierarchy), and populates a structured intermediate representation (`OntologyInfo`, `ClassInfo`, `PropertyInfo`) describing classes, superclasses, disjoint/equivalent axioms, role-taker metadata, and property chains.

Within CRAM, `krrood-ontomatic`'s runtime introspection hook (`DescriptorAwareIntrospector`) is wired directly into `krrood-core` itself (`SymbolGraph._build_class_diagram` in `krrood-core` and `IsolatedBenchmarkSession` in `experiments`), while the full OWL inference and RDF extraction workflows are actively exercised across **14 test/dataset modules** in `test/`.

Dependencies: `krrood-core`, `krrood-code-generation`, `krrood-eql`, and `rdflib`.

## 2. Architecture & Subsystems

`krrood-ontomatic` consists of **10 substantive modules** (14 files total, **3,069 LOC**, **54 classes**, **155 callables**), split across three cohesive layers:

### 2.1 Runtime Property Descriptors, Monitored Containers & Eager OWL Inference (`property_descriptor/`)

- **`PropertyDescriptor` (`property_descriptor.py`)**: Subclasses both `Symbol` and `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor`. Each concrete descriptor subclass models an OWL object property, maintaining class-level `domain_range_map`, `all_domains`, and `all_ranges` registries across all bound dataclass fields. Writing a value intercepts container types via `monitored_type_map` (wrapping lists/sets in `MonitoredList`/`MonitoredSet` bound weakly to the owner, or raising `UnMonitoredContainerTypeForDescriptor`), records relations in `SymbolGraph`, and exposes memoized `ClassDiagram` association queries (`get_associations`, `from_eql_attribute`).
- **OWL Property Characteristic & Axiom Mixins (`mixins.py`)**: Declarative `krrood.patterns.mixin.Mixin` subclasses attached to `PropertyDescriptor` subclasses:
  - Characteristic flags: `TransitiveProperty`, `SymmetricProperty`, `ASymmetricProperty`, `ReflexiveProperty`, `IrreflexiveProperty`.
  - Inter-property axioms: `HasInverseProperty`, `HasEquivalentProperties`, `HasDisjointProperties`, `HasChainAxioms` (using `PropertyChain` and `PropertyChainPosition`).
  - Generated-module marker: `OntologyBaseClass`.
- **`MonitoredContainer` (`monitored_container.py`)**: Base class for `MonitoredList` and `MonitoredSet` (auto-registered into `monitored_type_map` via `__init_subclass__`). Intercepts mutating operations (`append`, `extend`, `insert`, `__setitem__`, `add`, `update`), keeps a weak reference to the owning `Symbol`, wraps inferred items in weak references with auto-cleanup callbacks so inferred links vanish cleanly when targets are garbage-collected, and triggers `PropertyDescriptorRelation` materialization.
- **Forward-Chaining Relations & Derivation Provenance (`property_descriptor_relation.py`)**: `PropertyDescriptorRelation` (subclassing `PredicateClassRelation`) stores edges in `SymbolGraph` and eagerly computes OWL implications whenever a relation is asserted:
  - Resolves multi-object individuals across a role taker and its `Role` instances (`objects_of_individual`, `declaring_object`, raising `NoObjectOfIndividualDeclaresProperty` if none declares the implied property).
  - Propagates equivalent properties, superproperties, inverses, symmetry, transitivity, and multi-hop `PropertyChain` axioms, updating both the target Python attribute/container and `SymbolGraph`.
  - Records structured derivation steps (`InferredThrough`, `RelationExplanation`, `Declaration`, `RelationPath`) so `PropertyDescriptorRelation.explain()` renders recursive human-readable proof trees.
- **`DescriptorAwareIntrospector` (`attribute_introspector.py`)**: Implements `krrood.class_diagrams.attribute_introspector.AttributeIntrospector` to discover both plain dataclass fields and `PropertyDescriptor`-managed attributes on `Symbol` classes, mapping each descriptor's backing `WrappedField.field` under its public attribute name for `ClassDiagram` construction.

### 2.2 OWL/RDF Graph Extraction & Anonymous Class Naming (`naming.py`, `ontology_to_python/`)

- **Deterministic Python Naming (`naming.py`)**: `HasRDFGraph` resolves URIs (preferring `rdfs:label` / local fragments) and delegates anonymous RDF `BNode` class expressions through `ClassExpression.from_node` across a hierarchy of concrete OWL expression handlers:
  - Boolean/enumerated constructors: `IntersectionOf`, `UnionOf`, `OneOf`, `ComplementOf` (reusing `owl:disjointWith` union names when declared).
  - Property value restrictions: `SomeValuesFrom`, `AllValuesFrom`, `HasValue`, `HasSelf`.
  - Qualified & unqualified cardinality restrictions: `MinCardinality`, `MaxCardinality`, `ExactCardinality`.
  - Raises `UnsupportedClassExpression` for unhandled RDF blank-node constructs.
- **RDF-to-Metadata Extraction (`extraction.py`, `ontology_info.py`, `property_type.py`)**: `RDFOntologyExtractor` coordinates `RDFClassExtractor` and `RDFPropertyExtractor` (both inheriting `RDFGraphExtractor` / `HasRDFGraph`) to harvest named classes, attached anonymous intersections/unions (`AmbiguousDescribedClass` guards conflicting multi-class descriptions), superclasses (including conjuncts of `owl:equivalentClass` definitions), disjoint/equivalent axioms, and object/datatype/transitive properties (`PropertyType.OBJECT_PROPERTY` / `DATA_PROPERTY`) into `OntologyInfo`, `ClassInfo`, `PropertyInfo`, and `RoleTakerInfo`.

### 2.3 Domain Exceptions (`exceptions.py`)

Defines `UnMonitoredContainerTypeForDescriptor` plus three `DataclassException` subclasses (`NoObjectOfIndividualDeclaresProperty`, `AmbiguousDescribedClass`, `UnsupportedClassExpression`) with structured `error_message` and `suggest_correction` guidance.

```mermaid
flowchart TB
    subgraph RDFPipeline["OWL/RDF Extraction Pipeline (ontology_to_python/ & naming.py)"]
        GRAPH["rdflib.Graph (OWL/RDF Ontology)"]
        NAMING["HasRDFGraph & ClassExpression (IntersectionOf, UnionOf, Restrictions, Cardinality)"]
        EXT["RDFOntologyExtractor (RDFClassExtractor + RDFPropertyExtractor)"]
        INFO["OntologyInfo (ClassInfo, PropertyInfo, RoleTakerInfo, PropertyType)"]
        GRAPH --> EXT
        NAMING --> EXT
        EXT --> INFO
    end

    subgraph RuntimeDescriptors["Runtime Property Descriptors (property_descriptor/)"]
        MIX["OWL Mixins (Transitive, Symmetric, Inverse, Equivalent, Disjoint, ChainAxioms)"]
        PD["PropertyDescriptor (Symbol + DataclassFieldDescriptor)"]
        MC["MonitoredContainer (MonitoredList / MonitoredSet + weakref inferred items)"]
        PDR["PropertyDescriptorRelation (PredicateClassRelation + Eager Forward Chaining + explain)"]
        DAI["DescriptorAwareIntrospector (AttributeIntrospector)"]
        MIX --> PD
        PD <--> MC
        PD --> PDR
        MC --> PDR
    end

    subgraph CoreIntegration["Live KRROOD Core & Experiment Integration"]
        SG["SymbolGraph (_build_class_diagram -> DescriptorAwareIntrospector)"]
        CD["ClassDiagram & WrappedField.property_descriptor"]
        EXP["experiments (IsolatedBenchmarkSession)"]
        DAI --> SG
        DAI --> CD
        DAI --> EXP
        PDR --> SG
    end
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **155 total callables** across 10 substantive modules:
- **1** `ACTIVE_CROSS_PACKAGE` (`PropertyDescriptor.range`, 3 inferred production hits; **0 exact cross-package production call hits**, **60 total inferred production hits**, **178 test hits**)
- **88** `ACTIVE_INTRA_PACKAGE` (**163 exact same-package production hits**)
- **44** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **5** `ACTIVE_FRAMEWORK_HOOK`
- **5** `TEST_ONLY`
- **10** `UNREFERENCED` + **2** `FRAMEWORK_HOOK_INACTIVE_CLASS` (12 total)

### Importing Files Across the Workspace

| Consumer Package | Non-Test Files | Test Files | Integration Point |
|---|---:|---:|---|
| `krrood-core` | 3 | — | `SymbolGraph._build_class_diagram` (`symbol_graph.py:299`) imports and instantiates `DescriptorAwareIntrospector()`; `WrappedField` (`wrapped_field.py:51`) and `attribute_introspector.py:10` carry `TYPE_CHECKING` annotations for `PropertyDescriptor` |
| `experiments` | 1 | — | `IsolatedBenchmarkSession.__enter__` (`control_loop_experiments/scenarios.py:49,724`) builds `ClassDiagram(..., introspector=DescriptorAwareIntrospector())` |
| `test` | — | 14 | `test/conftest.py`, role/ontology datasets (`hobbies.py`, `property_chains.py`, `superproperties.py`), OWL extraction tests (`RDFOntologyExtractor.extract`), and property-descriptor inference/explanation tests |

### Active Workflows (Production Integration & Test Suites)

1. **Default `SymbolGraph` Class-Diagram Introspection (Live in Production)**: Every `SymbolGraph` instance across CRAM builds its `ClassDiagram` using `DescriptorAwareIntrospector()` (`krrood.symbol_graph.symbol_graph.SymbolGraph._build_class_diagram`), ensuring any `PropertyDescriptor`-managed attribute on a `Symbol` subclass is automatically reflected as a `WrappedField` with its `property_descriptor` reference populated.
2. **Eager OWL Property-Descriptor Inference & Explanation (Test-Exercised)**: Assigning values or mutating `MonitoredList`/`MonitoredSet` attributes on `Symbol` and `Role` classes populates `SymbolGraph` with `PropertyDescriptorRelation` edges, materializes transitive/symmetric/inverse/equivalent/superproperty/property-chain consequences across role takers, resolves EQL attributes back to descriptors (`PropertyDescriptor.from_eql_attribute`, 14 test hits), and explains derived triples (`find_relation_for_triple`, 13 test hits; `explain`, 2 test hits).
3. **OWL/RDF Ontology Metadata Extraction (Test-Exercised)**: `RDFOntologyExtractor.extract()` (33 test hits) parses OWL RDF graphs into `OntologyInfo` with Python-valid names for both named IRIs and complex anonymous OWL class expressions. Note that `ontology_to_python/` currently implements extraction and intermediate metadata (`OntologyInfo`); a standalone Python source-file emitter on top of `OntologyInfo` is not yet present in this subpackage.

### Test-Only & Unreferenced Callables

- **Test-Only (5)**:
  - `RDFOntologyExtractor.extract` (33 test hits) — primary entry point for OWL-to-`OntologyInfo` extraction, currently invoked only from test suites.
  - `OntologyInfo.base_class_name` (1 test hit) — helper naming the generated ontology base class.
  - `PropertyDescriptor.from_eql_attribute` (14 test hits) — maps an EQL `Attribute` back to its managing `PropertyDescriptor`.
  - `PropertyDescriptorRelation.find_relation_for_triple` (13 test hits) & `PropertyDescriptorRelation.explain` (2 test hits) — provenance lookup and derivation-tree rendering APIs exercised in reasoning tests.
- **Unreferenced (10)** + **Inactive Framework Hooks (2)**:
  - `MonitoredList.append`, `extend`, `insert`, `__setitem__` and `MonitoredSet.add`, `update` (6 methods) — standard container mutator overrides on `MonitoredList`/`MonitoredSet` that are dispatched dynamically via Python list/set interfaces when descriptor-backed containers are mutated (static analysis marks them unreferenced because callers annotate fields as `list[T]`/`set[T]`).
  - `OntologyInfo.description_for`, `OntologyInfo.class_ancestors` — metadata query helpers prepared for downstream code generation.
  - `HasDisjointProperties.get_disjoint_properties` — OWL disjoint-property mixin hook not yet enforced at runtime.
  - `PropertyDescriptor.get_association_of_source_type`, `get_superproperties_associations`, and its inner closure `association_condition` — `ClassDiagram` superproperty association query helpers without current production callers.

## 4. Key Classes & Abstractions

| Class | Module | Role & Key Details |
|---|---|---|
| `PropertyDescriptor` | `property_descriptor/property_descriptor.py` | `Symbol` + `DataclassFieldDescriptor` managing OWL object-property fields, domain/range registries, `MonitoredContainer` wrapping, and `SymbolGraph` synchronization. |
| `PropertyChain` / `PropertyChainPosition` | `property_descriptor/property_descriptor.py` | Immutable descriptors of ordered OWL property chains and a property's index/context within a chain implying another property. |
| `PropertyDescriptorRelation` | `property_descriptor/property_descriptor_relation.py` | `PredicateClassRelation` edge that resolves multi-object `Role` individuals, eagerly materializes OWL implications (super/equivalent/inverse/symmetric/transitive/chains), and builds derivation trees (`InferredThrough`, `RelationExplanation`, `Declaration`, `RelationPath`). |
| `MonitoredContainer` / `MonitoredList` / `MonitoredSet` | `property_descriptor/monitored_container.py` | Container wrappers registered in `monitored_type_map` that intercept mutations, weak-reference inferred elements with auto-removal callbacks, and propagate relations to `SymbolGraph`. |
| `TransitiveProperty`, `SymmetricProperty`, `HasInverseProperty`, `HasEquivalentProperties`, `HasDisjointProperties`, `HasChainAxioms`, `OntologyBaseClass` | `property_descriptor/mixins.py` | Declarative OWL characteristic and axiom mixins composed onto `PropertyDescriptor` subclasses. |
| `DescriptorAwareIntrospector` | `property_descriptor/attribute_introspector.py` | `AttributeIntrospector` subclass used by `SymbolGraph` to expose `PropertyDescriptor`-managed fields to `ClassDiagram`. |
| `HasRDFGraph` / `ClassExpression` | `naming.py` | Deterministic IRI and blank-node OWL class-expression namer (`IntersectionOf`, `UnionOf`, `OneOf`, `ComplementOf`, `SomeValuesFrom`, `AllValuesFrom`, `HasValue`, `HasSelf`, `MinCardinality`, `MaxCardinality`, `ExactCardinality`). |
| `RDFOntologyExtractor` / `RDFClassExtractor` / `RDFPropertyExtractor` | `ontology_to_python/extraction.py` | `rdflib.Graph` extractors harvesting OWL classes, anonymous descriptions, axioms, and properties into `OntologyInfo`. |
| `OntologyInfo` / `ClassInfo` / `PropertyInfo` / `RoleTakerInfo` / `PropertyType` | `ontology_to_python/ontology_info.py`, `property_type.py` | Intermediate representation dataclasses capturing extracted OWL ontologies for downstream analysis or Python code generation. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **14 Python files** and **155 functions/methods** (138 active, 5 test-only, 12 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.ontomatic` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.ontomatic._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.ontomatic.exceptions`](modules/krrood/ontomatic/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py) | 4 | 7 | 7 | 0 | 0 | Defines domain-specific exception dataclasses raised during OWL ontology extraction and runtime property-descriptor fact mainte... |
| [`krrood.ontomatic.naming`](modules/krrood/ontomatic/naming.md) | [`naming.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py) | 17 | 49 | 49 | 0 | 0 | Maps OWL IRIs and anonymous RDF blank-node class expressions into deterministic Python identifiers via `HasRDFGraph` and the `C... |
| `krrood.ontomatic.ontology_to_python` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.ontomatic.ontology_to_python.extraction`](modules/krrood/ontomatic/ontology_to_python/extraction.md) | [`extraction.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py) | 4 | 16 | 15 | 1 | 0 | Implements RDF-to-metadata extraction through `RDFGraphExtractor`, `RDFClassExtractor`, `RDFPropertyExtractor`, and `RDFOntolog... |
| [`krrood.ontomatic.ontology_to_python.ontology_info`](modules/krrood/ontomatic/ontology_to_python/ontology_info.md) | [`ontology_info.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py) | 5 | 5 | 2 | 1 | 2 | Defines the intermediate representation dataclasses (`RoleTakerInfo`, `HasOntologyInfo`, `ClassInfo`, `PropertyInfo`, and `Onto... |
| [`krrood.ontomatic.ontology_to_python.property_type`](modules/krrood/ontomatic/ontology_to_python/property_type.md) | [`property_type.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/property_type.py) | 1 | 0 | 0 | 0 | 0 | Defines the `PropertyType` `StrEnum` distinguishing OWL `OBJECT_PROPERTY` (relating individuals to individuals) from `DATA_PROP... |
| `krrood.ontomatic.property_descriptor` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.ontomatic.property_descriptor.attribute_introspector`](modules/krrood/ontomatic/property_descriptor/attribute_introspector.md) | [`attribute_introspector.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py) | 1 | 1 | 1 | 0 | 0 | Provides `DescriptorAwareIntrospector`, an `AttributeIntrospector` implementation that discovers both public dataclass fields a... |
| [`krrood.ontomatic.property_descriptor.mixins`](modules/krrood/ontomatic/property_descriptor/mixins.md) | [`mixins.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py) | 11 | 4 | 3 | 0 | 1 | Defines marker and interface mixins inheriting from `krrood.patterns.mixin.Mixin` that attach OWL property characteristics and ... |
| [`krrood.ontomatic.property_descriptor.monitored_container`](modules/krrood/ontomatic/property_descriptor/monitored_container.md) | [`monitored_container.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py) | 3 | 24 | 18 | 0 | 6 | Implements `MonitoredContainer` and concrete subclasses `MonitoredList` and `MonitoredSet` that automatically register themselv... |
| [`krrood.ontomatic.property_descriptor.property_descriptor`](modules/krrood/ontomatic/property_descriptor/property_descriptor.md) | [`property_descriptor.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py) | 3 | 23 | 19 | 1 | 3 | Implements `PropertyDescriptor` (subclassing `Symbol` and `DataclassFieldDescriptor`), `PropertyChain`, and `PropertyChainPosit... |
| [`krrood.ontomatic.property_descriptor.property_descriptor_relation`](modules/krrood/ontomatic/property_descriptor/property_descriptor_relation.md) | [`property_descriptor_relation.py`](../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py) | 5 | 26 | 24 | 2 | 0 | Implements `PropertyDescriptorRelation` (a `PredicateClassRelation` edge in `SymbolGraph`) along with provenance dataclasses (`... |
<!-- END_MODULE_INDEX -->
