[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.relational.relational_probabilistic_circuit`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py) (565 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RelationalProbabilisticCircuit` along with `ExchangeableDistributionTemplate`, `PartTrainingTable`, and `RelationalTrainingTables`, forming the intentional bridge between KRROOD's symbolic `FeatureExtractor`/DAO schemas and probabilistic circuit backends. Recursively fits a class-level `GroundableCircuit` plus per-relation child templates conditioned on parent aggregation latents, enforces uniform backend types across parent and child circuits, caches structural `query_shape` signatures, and delegates query grounding to `RelationalGrounding`; actively used in `experiments/causal_reasoning/mutagenesis` and `experiments/confidence_aware_eql`.

> **Module docstring:** Relational probabilistic circuits.

> **Note:**
    This module deliberately bridges `krrood.probabilistic_models` and `krrood`: it
    imports krrood feature extraction here, while `krrood.parametrization.model_registries`
    imports `RelationalProbabilisticCircuit` back. This bidirectional coupling
    predates the relational refactor and is kept intentionally; it is the seam where
    krrood's symbolic feature extraction meets probabilistic_model's circuits.

## Contents

- **Classes:** [`PartTrainingTable`](#class-parttrainingtable) (1 methods), [`RelationalTrainingTables`](#class-relationaltrainingtables) (0 methods), [`ExchangeableDistributionTemplate`](#class-exchangeabledistributiontemplate) (2 methods), [`RelationalProbabilisticCircuit`](#class-relationalprobabilisticcircuit) (10 methods)

## Classes

### Class `PartTrainingTable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L67-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L67-L110) | **Decorators:** `@dataclass` | **Class references:** 9 prod, 7 test

The rows the template of one exchangeable part is fitted on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `part_instances` | `list[Any]` | *(required)* | The parts of every training instance, in row order. |
| `rows` | `pd.DataFrame` | *(required)* | One row per part: its instance's aggregation statistics, then its own attributes. |
| `aggregation_names` | `list[str]` | *(required)* | The names of the aggregation statistic columns. |
| `example_positions` | `list[int]` | *(required)* | Per row, the position among the training instances of the instance the part belongs to. |

#### `PartTrainingTable.one_part_per_example`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L93-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L93-L110) (18 LOC)

```python
def one_part_per_example(self, *, seed: int) -> PartTrainingTable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `seed`: `int` — The seed of the draw.

**Returns:** `PartTrainingTable` — The table of one part per training instance that has any, drawn at random among its parts, in the order of the instances.

**Implementation Details:**
- Key calls: `replace`, `self.rows.iloc[drawn].reset_index`, `int`, `generator.choice`, `rows_of_example.index.to_numpy`, `positions.groupby`, `pd.Series`, `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:789 (RelationalCausalStructureLearner.learn_per_scope)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:537 (test_the_collection_table_holds_one_drawn_part_per_instance)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:543 (test_the_collection_table_holds_one_drawn_part_per_instance)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:560 (test_different_seeds_draw_different_parts)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:559 (test_different_seeds_draw_different_parts)`

### Class `RelationalTrainingTables`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L114-L127`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L114-L127) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 4 test

The tables a relational circuit is fitted on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `example_rows` | `pd.DataFrame` | *(required)* | One row per training instance: its attributes and aggregation statistics. |
| `part_tables` | `dict[str, PartTrainingTable]` | *(required)* | The table of each exchangeable part. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExchangeableDistributionTemplate`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L131-L183`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L131-L183) | **Bases:** `RelationalDistributionTemplate` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

A fitted distribution template for one exchangeable (many-to-many) relation.

Wraps a `RelationalProbabilisticCircuit` that was trained on the child objects of
the relation together with the parent's aggregation statistics as latent context
variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `latent_variables` | `list[Variable]` | `field(default_factory=list)` | Variables shared between the parent and child circuits that are used for conditioning but are not part of the final grounded distribution. |

#### `ExchangeableDistributionTemplate.grounded_templates_of_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L146-L164`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L146-L164) (19 LOC)

```python
def grounded_templates_of_parts(self, parts: list[Match], ground: Callable[[Match], CircuitType]) -> list[GroundedPartTemplate[CircuitType]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parts`: `list[Match]` — The query parts, one per child object of the relation.
- `ground`: `Callable[[Match], CircuitType]` — Grounds the template for one query part.

**Returns:** `list[GroundedPartTemplate[CircuitType]]` — The grounded template of every part. Parts whose queries have the same shape share one grounding.

**Implementation Details:**
- Key calls: `enumerate`, `self._prefix_for_part`, `self.template_distribution.query_shape`, `ground`, `result.append`, `GroundedPartTemplate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:623 (RelationalGrounding.part_grounder)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1142 (test_rooms_of_one_shape_share_their_grounding)`

#### `ExchangeableDistributionTemplate.variable_of_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L166-L183`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L166-L183) (18 LOC)

```python
def variable_of_part(self, variable: Variable, part: GroundedPartTemplate[Any]) -> Variable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Variable` — A variable of the grounded template of a part.
- `part`: `GroundedPartTemplate[Any]` — The grounded template of the part.

**Returns:** `Variable` — The variable under the namespace of the part.

**Implementation Details:**
- Key calls: `type(variable)`, `type`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:332 (ExchangeablePartGrounder.instances)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:376 (test_variable_of_part_names_the_indexed_copy)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:384 (test_part_index_of_reads_the_position_back_from_the_copy)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:415 (test_reference_of_a_copy_names_the_node_and_the_part)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:418 (test_reference_of_a_copy_names_the_node_and_the_part)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:153 (test_learned_graph_variables_match_query_variables)`

### Class `RelationalProbabilisticCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L187-L565`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L187-L565) | **Decorators:** `@dataclass` | **Class references:** 25 prod, 50 test

A probabilistic circuit that jointly models a class and its relational structure.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_` | `type \| None` | `field(init=False, default=None, metadata=JSONMetadata(serialize=True).as_dict())` | The domain class whose instances this distribution models, set by `fit`. |
| `class_probabilistic_circuit` | `GroundableCircuit \| None` | `None` | The fitted joint distribution over the class's scalar attributes and aggregation statistics, populated by `fit`.  Its type is the one `learning_method` fits, and the class circuits of all exchangeable templates have the same type. |
| `exchangeable_distribution_templates` | `dict[str, ExchangeableDistributionTemplate]` | `field(default_factory=dict)` | Mapping from each exchangeable-part field name to its fitted `ExchangeableDistributionTemplate`. |
| `monte_carlo_sample_count` | `int` | `10` | Number of Monte-Carlo samples drawn per exchangeable part to integrate out aggregation statistics that cannot be determined from the grounding query.  Must be a positive integer. |
| `learning_method` | `LearningMethod` | `field(default_factory=JointProbabilityTree)` | What the class-level circuit is fitted with. |
| `part_learning_methods` | `PartLearningMethods` | `field(default_factory=PartLearningMethods)` | What the template distribution of every exchangeable part, nested ones included, is fitted with, keyed by attribute accesses on a variable of `class_`.  Its default must fit the same circuit type as `learning_method`. |
| `schema_information` | `DataAccessObjectSchema \| None` | `field(init=False, default=None)` | The `krrood.ormatic.data_access_objects.schema.DataAccessObjectSchema` describing the DAO class's columns and relationships. |
| `feature_extractor` | `FeatureExtractor \| None` | `field(init=False, default=None)` | Feature extractor built from the training instances.  > **Note:**     Only needed while fitting; grounding derives its aggregation statistics from the     queried domain object instead, so this stays `None` on a deserialized circuit. |

#### `RelationalProbabilisticCircuit._build_class_dataframe`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L255-L274`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L255-L274) (20 LOC)

```python
@staticmethod
def _build_class_dataframe(feature_extractor: FeatureExtractor, instances: list[Any], dataframe_from_parent: pd.DataFrame | None) -> pd.DataFrame
```

**Explanation:** Build the preprocessed dataframe used to fit the class-level JPT.

**Parameters:**
- `feature_extractor`: `FeatureExtractor` — The extractor used to create and preprocess the dataframe.
- `instances`: `list[Any]` — Training instances to extract features from.
- `dataframe_from_parent`: `pd.DataFrame | None` — Pre-built dataframe from a parent fit call, or `None`.

**Returns:** `pd.DataFrame` — A preprocessed, column-sorted dataframe ready for JPT training.

**Implementation Details:**
- Key calls: `dataframe.sort_index`, `feature_extractor.preprocess_dataframe`, `feature_extractor.create_dataframe`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:376 (RelationalProbabilisticCircuit.training_tables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:486 (RelationalProbabilisticCircuit.fit)`

#### `RelationalProbabilisticCircuit._build_child_joint_dataframe`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L276-L320`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L276-L320) (45 LOC)

```python
def _build_child_joint_dataframe(self, exchangeable_part: str, instances: list[Any], aggregation_indices: list[int], aggregation_names: list[str], child_feature_extractor: FeatureExtractor) -> pd.DataFrame
```

**Explanation:** Constructs the joint training `pandas.DataFrame` for one exchangeable relation by pairing each parent instance's aggregation feature values (indexed by `aggregation_indices`) with each child object's extracted feature vector from `child_feature_extractor`. Names child aggregation columns with `_name_` (matching latent names expected by deeper nested templates) and regular attribute columns with `get_clean_name_from_mapped_variable()` so they align with KRROOD's prefixed access paths during grounding.

**Contract (Docstring):** Build a dataframe combining aggregation statistics with per-child-object
attributes.

Each row corresponds to one child object and contains the parent instance's
aggregation values followed by all child features (including nested unique-part
attributes). Attribute columns are named by the access-path names produced by
`krrood.entity_query_language.core.mapped_variable.MappedVariable.get_clean_name_from_mapped_variable`
so that, after part-prefix renaming, they align with the krrood access-path convention.
The child's own aggregation statistics are named by their `_name_` instead, the
name the template of the part nested below the child uses for them as latent
variables.

**Parameters:**
- `exchangeable_part`: `str` — Field name of the one-to-many relation on each instance.
- `instances`: `list[Any]` — Training instances from which rows are generated.
- `aggregation_indices`: `list[int]` — Positions of aggregation features in the feature vector.
- `aggregation_names`: `list[str]` — Column names for the aggregation portion of each row.
- `child_feature_extractor`: `FeatureExtractor` — Feature extractor built from the child instances.

**Returns:** `pd.DataFrame` — A dataframe with one row per child object across all instances.

**Implementation Details:**
- Key calls: `pd.DataFrame`, `feature.get_clean_name_from_mapped_variable`, `self.feature_extractor.apply_mapping`, `getattr`, `child_feature_extractor.apply_mapping`, `rows.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:348 (RelationalProbabilisticCircuit._part_training_table)`

#### `RelationalProbabilisticCircuit._part_training_table`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L322-L364`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L322-L364) (43 LOC)

```python
def _part_training_table(self, exchangeable_part: str, instances: list[Any]) -> PartTrainingTable
```

**Explanation:** Collects all training data needed to fit the template of `exchangeable_part` into a `PartTrainingTable`. Locates the relation's `aggregation_functions` and their positions in `self.feature_extractor.features`, flattens child objects across all parent `instances`, builds a child `FeatureExtractor` and joint dataframe via `_build_child_joint_dataframe`, and records `example_positions` mapping each child row back to its parent instance index.

**Parameters:**
- `exchangeable_part`: `str` — Field name of the one-to-many relation on each instance.
- `instances`: `list[Any]` — Training instances.

**Returns:** `PartTrainingTable` — The parts of every instance, one row each, paired with their instance's aggregation statistics, as the part's template is fitted on them.

**Implementation Details:**
- Key calls: `PartTrainingTable`, `enumerate`, `self._build_child_joint_dataframe`, `FeatureExtractor.from_instances`, `list`, `itertools.chain.from_iterable`, `getattr`, `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:380 (RelationalProbabilisticCircuit.training_tables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:406 (RelationalProbabilisticCircuit._fit_exchangeable_part)`

#### `RelationalProbabilisticCircuit.training_tables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L366-L385`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L366-L385) (20 LOC)

```python
def training_tables(self, instances: list[Any]) -> RelationalTrainingTables
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instances`: `list[Any]` — The instances the circuit was fitted on.

**Returns:** `RelationalTrainingTables` — The tables the circuit is fitted on: one row per instance for the class circuit, and one row per part for each part's template.

**Implementation Details:**
- Key calls: `RelationalTrainingTables`, `self._build_class_dataframe`, `self._part_training_table`, `CircuitNotFittedError`
- Raises: `CircuitNotFittedError` (If the circuit has not been fitted.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:694 (RelationalCausalStructureLearner.learn)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:107 (test_training_tables_match_the_fitted_tables)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:125 (test_training_tables_place_each_part_with_its_instance)`

#### `RelationalProbabilisticCircuit._fit_exchangeable_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L387-L438`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L387-L438) (52 LOC)

```python
def _fit_exchangeable_part(self, exchangeable_part: str, instances: list[Any]) -> ExchangeableDistributionTemplate
```

**Explanation:** Fits one `ExchangeableDistributionTemplate` for `exchangeable_part` by building its `PartTrainingTable`, inferring latent `Variable` objects corresponding to `part_table.aggregation_names`, and recursively fitting a child `RelationalProbabilisticCircuit` configured with the part's scoped `learning_method` and `part_learning_methods`. Verifies that the fitted child `class_probabilistic_circuit` has the exact same concrete `GroundableCircuit` type as the parent's `class_probabilistic_circuit`, raising `MixedCircuitTypesError` on mismatch.

**Contract (Docstring):** Fit an `ExchangeableDistributionTemplate` for one exchangeable part.

Builds a joint dataframe that pairs each child object's attributes with the
parent's aggregation statistics, infers which variables are latent (the
aggregation columns), and recursively fits a `RelationalProbabilisticCircuit`
on the child instances using that dataframe.

**Parameters:**
- `exchangeable_part`: `str` — Field name of the one-to-many relation on each instance.
- `instances`: `list[Any]` — Training instances whose children are used to fit the template.

**Returns:** `ExchangeableDistributionTemplate` — A fitted `ExchangeableDistributionTemplate` for the given part.

**Implementation Details:**
- Key calls: `type`, `MixedCircuitTypesError`, `template.template_distribution.fit`, `ExchangeableDistributionTemplate`, `RelationalProbabilisticCircuit`, `self.part_learning_methods.method_of_path`, `self.part_learning_methods.of_part`, `infer_variables_from_dataframe`, `self._part_training_table`
- Raises: `MixedCircuitTypesError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:509 (RelationalProbabilisticCircuit.fit)`

#### `RelationalProbabilisticCircuit._class_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L441-L457`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L441-L457) (17 LOC)

```python
@staticmethod
def _class_of(instances: list[Any], class_: type | None) -> type
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instances`: `list[Any]` — Training instances.
- `class_`: `type | None` — The class the circuit models, or `None` for the lowest common superclass of the instances in their method resolution orders.

**Returns:** `type` — The class the circuit models.

**Implementation Details:**
- Key calls: `isinstance`, `InstanceNotOfClassError`, `type`, `common_base_class`, `NoCommonSuperclassError`, `sorted`
- Raises: `InstanceNotOfClassError`; `NoCommonSuperclassError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:484 (RelationalProbabilisticCircuit.fit)`

#### `RelationalProbabilisticCircuit.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L459-L511`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L459-L511) (53 LOC)

```python
def fit(self, instances: list[Any], class_: type | None=None, dataframe_from_parent: pd.DataFrame | None=None)
```

**Explanation:** Fits the relational circuit end-to-end from domain `instances`, inferring `class_` via `_class_of` (lowest common superclass if omitted), extracting and preprocessing class-level features unless `dataframe_from_parent` is supplied, and training `class_probabilistic_circuit` with `self.learning_method`. Inspects DAO `collection_relationships` against `feature_extractor.exchangeable_features` to discover exchangeable relations, rejects unrecognised `part_learning_methods` keys (`UnknownExchangeablePartsError`), recursively fits each `ExchangeableDistributionTemplate`, and returns `self`. Actively used cross-package in `experiments/causal_reasoning/mutagenesis` and `experiments/confidence_aware_eql`.

**Contract (Docstring):** Fit the relational probabilistic circuit from a list of domain objects.

Builds a `FeatureExtractor`, fits the class-level circuit on the class-level
features with `learning_method`, and then recursively fits one
`ExchangeableDistributionTemplate` per exchangeable part discovered in the
schema.

**Parameters:**
- `instances`: `list[Any]` — Training instances.
- `class_`: `type | None` = `None` — The class the circuit models, or `None` for the lowest common superclass of the instances.
- `dataframe_from_parent`: `pd.DataFrame | None` = `None` — Pre-built dataframe supplied by a parent `_fit_exchangeable_part` call. When provided, feature extraction and preprocessing are skipped.

**Returns:** `self`, to allow chaining.

**Implementation Details:**
- Mutates state: `self.class_`, `self.class_probabilistic_circuit`, `self.feature_extractor`, `self.schema_information`
- Key calls: `self._fit_exchangeable_part`, `UnknownExchangeablePartsError`, `sorted`, `path.split`, `set`, `get_dao_schema`, `get_data_access_object_class`, `type`, `self.learning_method.fit`, `infer_variables_from_dataframe` (+3 more)
- Raises: `InstanceNotOfClassError` (If an instance is not of `class_`.); `NoCommonSuperclassError` (If `class_` is not given and the instances share no superclass but `object`.); `UnknownExchangeablePartsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 2, dynamic: 1, tests: 39)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:207 (BranchingAtomCountCausalQuery.run)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:545 (MutagenesisDoQuery._grounded_against)`, `experiments/src/experiments/confidence_aware_eql/confidence_model.py:141 (PerClassConfidenceModel.fit)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:99 (TrialModel.circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:425 (RelationalProbabilisticCircuit._fit_exchangeable_part)`
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:50 (synthetic_rpc)`, `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:92 (mutagenesis_rpc)`, `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:61 (units_model)`, `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:69 (layers_model)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:497 (structure_of_pours)` (+34 more)

#### `RelationalProbabilisticCircuit.query_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L513-L536`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L513-L536) (24 LOC)

```python
def query_shape(self, query: Match) -> Hashable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Match` — A query this circuit is grounded for.

**Returns:** `Hashable` — What the structure of the grounding depends on: the aggregation statistics and query parts of every exchangeable relation. Queries of the same shape are grounded into circuits that differ only in the names of their variables and, for sampled statistics, in the samples.

**Implementation Details:**
- Key calls: `tuple`, `frozenset`, `compute_aggregation_statistics(instance, exchangeable_part_name, template.latent_variables).items`, `compute_aggregation_statistics`, `template.template_distribution.query_shape`, `self.exchangeable_distribution_templates.items`, `query.construct_instance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:159 (ExchangeableDistributionTemplate.grounded_templates_of_parts)`

#### `RelationalProbabilisticCircuit.ground`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L538-L555`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L538-L555) (18 LOC)

```python
def ground(self, query: Match, grounding_mode: GroundingMode=GroundingMode.SAMPLED) -> GroundableCircuit
```

**Explanation:** Grounds the fitted `RelationalProbabilisticCircuit` into a concrete `GroundableCircuit` over all variables implied by an EQL `Match` query, preserving the circuit backend type it was fitted in. Delegates to `self.grounding(grounding_mode).ground(query)`, raising `CircuitNotFittedError` if called prior to `fit`. Actively used cross-package in `experiments/confidence_aware_eql/confidence_model.py` and in causal grounding workflows.

**Contract (Docstring):** Ground the relational circuit for a specific query, in the circuit type it was
fitted in.

**Parameters:**
- `query`: `Match` — An underspecified, resolved query instance whose structure determines which parts are grounded and how many child objects each exchangeable relation contains.
- `grounding_mode`: `GroundingMode` = `GroundingMode.SAMPLED` — How to treat aggregation latents the query leaves undetermined. See `GroundingMode`.

**Returns:** `GroundableCircuit` — A circuit over all variables implied by the query.

**Implementation Details:**
- Key calls: `self.grounding(grounding_mode).ground`, `self.grounding`
- Raises: `CircuitNotFittedError` (If `ground` is called before `fit`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 70)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:161 (PerClassConfidenceModel.log_likelihood_of)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:166 (RelationalCircuitRegistry._ground_and_rename)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:138 (RelationalCausalCircuit.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:130 (MarkovChainDistributionTemplate._ground_and_rename_part)`
- Test references: `test/krrood_test/test_feature_extraction/test_feature_extraction.py:124 (test_feature_extraction_with_aggregations)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:178 (test_ground_with_no_parts_returns_empty_circuit)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:186 (test_ground_single_part_uses_starting_distribution)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:202 (test_ground_three_parts_is_valid)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:221 (test_ground_three_parts_matches_forward_algorithm)` (+65 more)

#### `RelationalProbabilisticCircuit.grounding`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:L557-L565`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py#L557-L565) (9 LOC)

```python
def grounding(self, grounding_mode: GroundingMode=GroundingMode.SAMPLED) -> RelationalGrounding
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `grounding_mode`: `GroundingMode` = `GroundingMode.SAMPLED` — How to treat aggregation latents a query leaves undetermined.

**Returns:** `RelationalGrounding` — What grounds this circuit in the circuit type it was fitted in.

**Implementation Details:**
- Key calls: `RelationalGrounding`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:555 (RelationalProbabilisticCircuit.ground)`
