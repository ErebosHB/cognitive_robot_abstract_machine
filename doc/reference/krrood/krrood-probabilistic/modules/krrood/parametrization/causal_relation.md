[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.causal_relation`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py) (246 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 5 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines class-diagram-level causal relations (`CausalRelation`, a self-loop subclass of `ClassRelation`) connecting `CausalEndpoint` variables (`AttributeEndpoint` field chains and `StatisticEndpoint` aggregation calls) with `EdgeMark` endpoints and optional per-collection `scope`. `CausalRelationsOfClass` reads, replaces, and converts a class's stored causal relations into an `EdgeMarkedGraph` / `CausalGraph`, serving as the persistence layer used by `RelationalCausalStructureLearner` and `LearnedCausalStructure` in `krrood-probabilistic-models`.

> **Module docstring:** Causal relations between the variables of a class, kept in the class diagram next to the
relations between classes.

## Contents

- **Classes:** [`CausalEndpoint`](#class-causalendpoint) (1 methods), [`AttributeEndpoint`](#class-attributeendpoint) (2 methods), [`StatisticEndpoint`](#class-statisticendpoint) (1 methods), [`CausalRelation`](#class-causalrelation) (2 methods), [`CausalRelationsOfClass`](#class-causalrelationsofclass) (3 methods)

## Classes

### Class `CausalEndpoint`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L37-L47`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L37-L47) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 0 test

One end of a causal relation: a variable of the class the relation belongs to.

#### `CausalEndpoint.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L44-L47`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L44-L47) (4 LOC)

```python
@property
@abstractmethod
def name(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The name of the variable, as a query's parameters name it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 29, tests: 0)
- Overridden by: `krrood.parametrization.causal_relation.AttributeEndpoint.name`, `krrood.parametrization.causal_relation.StatisticEndpoint.name`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:170 (CausalRelation.edge_among)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:169 (CausalRelation.edge_among)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:179 (CausalRelation.__str__)`

### Class `AttributeEndpoint`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L51-L93`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L51-L93) | **Bases:** `CausalEndpoint` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 10 test

An attribute reached from the class through a chain of fields.

Through a field that holds a collection, it is that attribute of every part in the
collection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fields` | `tuple[WrappedField, ...]` | *(required)* | The fields from the class to the attribute, the first one declared by the class itself. |

#### `AttributeEndpoint.along`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L66-L86`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L66-L86) (21 LOC)

```python
@classmethod
def along(cls, *, class_diagram: ClassDiagram, access_path: Iterable[MappedVariable]) -> AttributeEndpoint
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_diagram`: `ClassDiagram` — The diagram holding every class on the path.
- `access_path`: `Iterable[MappedVariable]` — The steps of a symbolic attribute, from the class on.

**Returns:** `AttributeEndpoint` — The attribute the steps reach.

**Implementation Details:**
- Key calls: `cls`, `tuple`, `class_diagram.get_wrapped_class(clazz=step._owner_class_).get_field`, `class_diagram.get_wrapped_class`, `isinstance`
- Raises: `ClassIsUnMappedInClassDiagram` (If a class on the path is not in the diagram.); `FieldIsUnMappedInClassDiagram` (If a step names a field its class does not have.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:890 (RelationalCausalStructureLearner.create_endpoints)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_relations.py:35 (test_an_attribute_is_named_as_its_symbolic_attribute)`, `test/krrood_test/test_eql/test_causal/test_causal_relations.py:48 (test_the_fields_to_an_attribute_start_at_the_class)`

#### `AttributeEndpoint.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L89-L93`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L89-L93) (5 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'.'.join([self.fields[0].clazz.name] + [wrapped_field.name for wrapped_field in self.fields])`.

**Returns:** `str` — The name of the variable, as a query's parameters name it.

**Implementation Details:**
- Key calls: `'.'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (27 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 27, tests: 32)
- Overrides: `krrood.parametrization.causal_relation.CausalEndpoint.name`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:167 (CausalRelation.edge_among)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:166 (CausalRelation.edge_among)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:238 (CausalRelationsOfClass.causal_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:138 (AdjacencyMatrixMark.mark)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:240 (DiscretizedTableStructureLearner.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:246 (DiscretizedTableStructureLearner.learn)` (+21 more)
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_relations.py:35 (test_an_attribute_is_named_as_its_symbolic_attribute)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:198 (learned_structure)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:197 (learned_structure)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:208 (learned_structure)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:207 (learned_structure)` (+27 more)

### Class `StatisticEndpoint`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L97-L120`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L97-L120) | **Bases:** `CausalEndpoint` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 2 test

An aggregation statistic over the parts in one of the collections of the class, or
of every part in one of its collections.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statistic` | `Call` | *(required)* | The symbolic call of the statistic method. |
| `collection` | `WrappedField \| None` | `None` | The field of the class holding the parts the statistic is computed for, or `None` if it is computed for the class itself. |

#### `StatisticEndpoint.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L115-L120`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L115-L120) (6 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Computes and returns the `name` value via `'.'.join`.

**Returns:** `str` — The name of the variable, as a query's parameters name it.

**Implementation Details:**
- Key calls: `'.'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (29 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 29, tests: 11)
- Overrides: `krrood.parametrization.causal_relation.CausalEndpoint.name`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:92 (AttributeEndpoint.name)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:91 (AttributeEndpoint.name)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:167 (CausalRelation.edge_among)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:166 (CausalRelation.edge_among)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:238 (CausalRelationsOfClass.causal_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:138 (AdjacencyMatrixMark.mark)` (+23 more)
- Test references: `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:113 (test_training_tables_match_the_fitted_tables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:117 (test_training_tables_match_the_fitted_tables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:149 (test_learned_graph_variables_match_query_variables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:153 (test_learned_graph_variables_match_query_variables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:158 (test_learned_graph_variables_match_query_variables)` (+6 more)

### Class `CausalRelation`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L127-L179`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L127-L179) | **Bases:** `ClassRelation` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 5 prod, 4 test

A causal relation between two variables of one class: a loop on that class in the
class diagram, which shows at each end whether that end is caused.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first` | `CausalEndpoint` | *(required)* | The variable at one end. |
| `second` | `CausalEndpoint` | *(required)* | The variable at the other end. |
| `mark_at_first` | `EdgeMark` | *(required)* | What the relation shows at `first`. |
| `mark_at_second` | `EdgeMark` | *(required)* | What the relation shows at `second`. |
| `scope` | `str \| None` | `None` | The name of the collection whose table the relation was learned from, for a structure learned one graph per collection; `None` for the class table. |

#### `CausalRelation.edge_among`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L159-L173`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L159-L173) (15 LOC)

```python
def edge_among(self, *, node_of: dict[str, GraphNode]) -> GraphEdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_of`: `dict[str, GraphNode]` — The node of every variable, by the variable's name.

**Returns:** `GraphEdge` — The relation as an edge between the nodes of its two variables.

**Implementation Details:**
- Key calls: `GraphEdge`, `UnknownGraphNode`, `list`
- Raises: `UnknownGraphNode` (If no node stands for one of them.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:242 (CausalRelationsOfClass.causal_graph)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:206 (test_every_learned_edge_is_a_causal_relation_of_the_class)`

#### `CausalRelation.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L175-L179`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L175-L179) (5 LOC)

```python
def __str__(self)
```

**Explanation (Inherited from `krrood.class_diagrams.class_diagram.ClassRelation.__str__`):** Return the relation name for display purposes.

Returns a human-readable string representation of the instance.

**Returns:** The relation as `causal(first, second)`, by its variables' names.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.ClassRelation.__str__`

### Class `CausalRelationsOfClass`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L186-L246`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L186-L246) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 9 test

The causal relations a class diagram holds for one class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_diagram` | `ClassDiagram` | *(required)* | The diagram holding the relations. |
| `owner` | `WrappedClass` | *(required)* | The class whose variables the relations connect. |

#### `CausalRelationsOfClass.relations`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L202-L210`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L202-L210) (9 LOC)

```python
@property
def relations(self) -> tuple[CausalRelation, ...]
```

**Explanation:** Read-only property returning `tuple((relation for relation in self.class_diagram.get_out_edges(cls=self.owner) if isinstance(relation, CausalRelation)))`.

**Returns:** `tuple[CausalRelation, ...]` — The causal relations of the class.

**Implementation Details:**
- Key calls: `tuple`, `self.class_diagram.get_out_edges`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 5, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:218 (CausalRelationsOfClass.replace_relations)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:243 (CausalRelationsOfClass.causal_graph)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:571 (test_every_relation_is_learned_in_the_class_scope_or_the_collection_scope)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:206 (test_every_learned_edge_is_a_causal_relation_of_the_class)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:221 (test_relearning_replaces_the_causal_relations_of_the_class)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:238 (test_a_part_attribute_is_reached_through_its_collection)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:267 (test_a_statistic_of_the_parts_is_reached_through_their_collection)` (+1 more)

#### `CausalRelationsOfClass.replace_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L212-L221`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L212-L221) (10 LOC)

```python
def replace_relations(self, *, relations: Iterable[CausalRelation]) -> None
```

**Explanation:** Replace every causal relation of the class.

**Parameters:**
- `relations`: `Iterable[CausalRelation]` — The new relations, each a loop on `owner`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.class_diagram.add_relation`, `self.class_diagram.remove_relation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:856 (RelationalCausalStructureLearner.record_in_class_diagram)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:202 (learned_structure)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:145 (summer_structures)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:286 (test_the_learned_structure_reads_the_relations_the_diagram_holds_now)`

#### `CausalRelationsOfClass.causal_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:L223-L246`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py#L223-L246) (24 LOC)

```python
def causal_graph(self, *, nodes: list[GraphNode], graph_class: type[EdgeMarkedGraph]=CausalGraph, scope: str | None=None) -> EdgeMarkedGraph
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes`: `list[GraphNode]` — A node for each variable the relations connect, and any others.
- `graph_class`: `type[EdgeMarkedGraph]` = `CausalGraph` — The kind of graph the relations are read as.
- `scope`: `str | None` = `None` — The scope whose relations to read, as `CausalRelation.scope` names it.

**Returns:** `EdgeMarkedGraph` — The graph over the nodes, with one edge per relation of the scope.

**Implementation Details:**
- Key calls: `graph_class.from_edges`, `relation.edge_among`
- Raises: `UnknownGraphNode` (If a relation connects a variable no node stands for.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:603 (LearnedCausalStructure.selector_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:100 (TrueGraph.maximal_ancestral_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:325 (test_every_identified_set_is_valid_in_the_true_graph)`
