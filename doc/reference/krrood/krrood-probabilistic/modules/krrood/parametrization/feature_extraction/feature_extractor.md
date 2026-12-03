[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.feature_extraction.feature_extractor`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py) (387 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 2 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FeatureExtractor` and `ExtractedFeatures`, which inspect an example domain object's ORMatic `DataAccessObject` schema via breadth-first traversal to discover scalar attributes, unique-part (many-to-one) sub-trees, and collection-valued (many-to-many) `AggregationStatistic` features as EQL `MappedVariable` expressions. Exposes `from_instances`, `apply_mapping`, `create_dataframe`, and `preprocess_dataframe` to convert object graphs into JPT-compatible `pandas.DataFrame` tables consumed by `RelationalProbabilisticCircuit` and `experiments`.

> **Module docstring:** The extraction of symbolic features from the object graphs of domain classes.

## Contents

- **Classes:** [`ExtractedFeatures`](#class-extractedfeatures) (0 methods), [`FeatureExtractor`](#class-featureextractor) (14 methods)

## Classes

### Class `ExtractedFeatures`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L37-L50`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L37-L50) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The result of traversing an object graph for features.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `features` | `list[MappedVariable]` | *(required)* | Symbolic variables for every extractable feature, in traversal order. |
| `exchangeable_features` | `dict[str, list[MappedVariable]]` | *(required)* | Mapping from each exchangeable-part field name to its aggregation variables. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FeatureExtractor`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L54-L387`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L54-L387) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 22 test

Extracts symbolic features from domain objects, including scalar attributes, unique-
part sub-trees, and aggregation statistics over exchangeable parts.

The objects are read as they are. Which of their attributes are scalar features,
unique parts or exchangeable parts is taken from the data access object class of
their type, so no object has to be converted.

Prefer `FeatureExtractor.from_instances` for construction; the direct constructor
receives an already-built `ExtractedFeatures`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `extracted_features` | `ExtractedFeatures` | *(required)* | The discovered features produced by traversing the object graph. |

#### `FeatureExtractor.features`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L73-L77`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L73-L77) (5 LOC)

```python
@property
def features(self) -> list[MappedVariable]
```

**Explanation:** Symbolic variables representing every extractable feature, in traversal order.

**Returns:** `list[MappedVariable]` — Returns `self.extracted_features.features`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 12, tests: 17)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:335 (FeatureExtractor.apply_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:359 (FeatureExtractor.create_dataframe)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:378 (FeatureExtractor.preprocess_dataframe)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:725 (UnderspecifiedParameters._extract_variables_from_non_primitive_literal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:825 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:845 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)` (+4 more)
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:74 (test_feature_extraction_with_aggregation_statistics)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:101 (test_multiple_exchangeable_parts)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:225 (test_feature_extraction_over_empty_exchangeable_part_does_not_raise)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:110 (test_features_extraction)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:133 (test_create_dataframe_with_aggregations)` (+12 more)

#### `FeatureExtractor.exchangeable_features`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L80-L84`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L80-L84) (5 LOC)

```python
@property
def exchangeable_features(self) -> dict[str, list[MappedVariable]]
```

**Explanation:** Mapping from each exchangeable-part field name to its aggregation variables.

**Returns:** `dict[str, list[MappedVariable]]` — Returns `self.extracted_features.exchangeable_features`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:91 (FeatureExtractor.aggregation_features)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:332 (RelationalProbabilisticCircuit._part_training_table)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:500 (RelationalProbabilisticCircuit.fit)`
- Test references: `test/krrood_test/test_feature_extraction/test_feature_extraction.py:151 (test_aggregation_features_flatten_the_features_of_every_exchangeable_part)`

#### `FeatureExtractor.aggregation_features`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L87-L91`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L87-L91) (5 LOC)

```python
@property
def aggregation_features(self) -> set[MappedVariable]
```

**Explanation:** Read-only property returning `set(itertools.chain.from_iterable(self.exchangeable_features.values()))`.

**Returns:** `set[MappedVariable]` — The aggregation variables of all exchangeable parts, flattened into one set.

**Implementation Details:**
- Key calls: `set`, `itertools.chain.from_iterable`, `self.exchangeable_features.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 14)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:327 (FeatureExtractor.apply_mapping)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:887 (RelationalCausalStructureLearner.create_endpoints)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:311 (RelationalProbabilisticCircuit._build_child_joint_dataframe)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:53 (test_single_aggregation)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:131 (test_only_marked_methods_are_statistics)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:162 (test_registry_is_isolated_between_unrelated_subclasses)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:163 (test_registry_is_isolated_between_unrelated_subclasses)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:182 (test_inherited_statistics_are_visible_in_subclass)` (+9 more)

#### `FeatureExtractor.from_instances`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L94-L113`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L94-L113) (20 LOC)

```python
@classmethod
def from_instances(cls, *, instances: list[Any]) -> FeatureExtractor
```

**Explanation:** Primary factory classmethod that constructs a `FeatureExtractor` schema from a non-empty list of domain `instances`, raising `NoInstancesProvidedError` if empty. Creates a root EQL `Variable` typed to `type(instances[0])` and runs `_extract_features` breadth-first over `instances[0]` to discover scalar, single-relation, and exchangeable-part aggregation features. Used both cross-package in `experiments/confidence_aware_eql/feature_pipeline.py` and by `RelationalProbabilisticCircuit` in `krrood-probabilistic-models`.

**Contract (Docstring):** Create a new feature extractor from the given instances.

Exchangeable parts whose domain class has no `krrood.parametrization.feature_extraction.aggregations.AggregationStatistic`
are silently skipped; the remaining scalar and unique-part features are still extracted.

**Parameters:**
- `instances`: `list[Any]` — The instances to create the feature extractor from.

**Returns:** `FeatureExtractor` — A new feature extractor.

**Implementation Details:**
- Key calls: `cls`, `cls._extract_features`, `variable`, `type`, `NoInstancesProvidedError`
- Raises: `NoInstancesProvidedError` (If `instances` is empty.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 16)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:65 (extract_feature_dataframe)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:724 (UnderspecifiedParameters._extract_variables_from_non_primitive_literal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:821 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:224 (TrialModel.registry_near_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:353 (RelationalProbabilisticCircuit._part_training_table)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:485 (RelationalProbabilisticCircuit.fit)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:72 (test_feature_extraction_with_aggregation_statistics)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:100 (test_multiple_exchangeable_parts)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:223 (test_feature_extraction_over_empty_exchangeable_part_does_not_raise)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:73 (scenario)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:103 (test_features_extraction)` (+11 more)

#### `FeatureExtractor._data_access_object_class_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L116-L125`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L116-L125) (10 LOC)

```python
@staticmethod
def _data_access_object_class_of(*, instance: Any) -> type[DataAccessObject]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `Any` — A domain object.

**Returns:** `type[DataAccessObject]` — The data access object class that describes the attributes of its type.

**Implementation Details:**
- Key calls: `NoDAOFoundForTypeError`, `type`, `get_data_access_object_class`
- Raises: `NoDAOFoundForTypeError` (If the type of the instance is not mapped.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:154 (FeatureExtractor._extract_features)`

#### `FeatureExtractor._extract_features`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L128-L185`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L128-L185) (58 LOC)

```python
@staticmethod
def _extract_features(*, example_instance: Any, symbolic_root: Variable) -> ExtractedFeatures
```

**Explanation:** Performs a breadth-first traversal of the object graph rooted at `example_instance` alongside its mirrored EQL `symbolic_root`, tracking visited object IDs in a `seen` dictionary that keeps strong references so dynamically constructed property objects cannot have their `id()` reused mid-traversal. At each node, looks up the ORMatic `DataAccessObject` class and its `get_dao_schema` metadata, extracts scalar columns via `_process_attributes`, collects collection-field aggregation variables via `_process_many_to_many`, and enqueues non-null single-valued children via `_process_many_to_one`. Appends all discovered aggregation features after the scalar features and returns an `ExtractedFeatures` bundle.

**Contract (Docstring):** Traverses the object graph breadth-first and collects all features.

**Parameters:**
- `example_instance`: `Any` — A representative instance that defines the schema.
- `symbolic_root`: `Variable` — The root symbolic variable for the traversal.

**Returns:** `ExtractedFeatures` — The discovered scalar features and per-relation aggregation features.

**Implementation Details:**
- Key calls: `ExtractedFeatures`, `result.extend`, `itertools.chain.from_iterable`, `exchangeable_features.values`, `queue.popleft`, `id`, `FeatureExtractor._data_access_object_class_of`, `get_dao_schema`, `FeatureExtractor._process_attributes`, `exchangeable_features.update` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:110 (FeatureExtractor.from_instances)`

#### `FeatureExtractor._process_attributes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L188-L224`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L188-L224) (37 LOC)

```python
@staticmethod
def _process_attributes(*, instance: Any, symbolic_root: Variable, data_access_object_class: type[DataAccessObject], column_names: tuple[str, ...]) -> list[MappedVariable]
```

**Explanation:** Inspects the SQLAlchemy mapper of `data_access_object_class` and iterates over `column_names` to turn scalar data columns on `instance` into typed EQL `MappedVariable` attributes rooted at `symbolic_root`. Converts constant `SymbolicMathType` values to Python primitives via `_as_feature_value`, skips any value whose runtime type is not in `krrood.random_events.variable.compatible_types`, and resolves concrete enum subtypes via `_type_of_column_value` before assigning `symbolic_attribute._type_`.

**Contract (Docstring):** Collects symbolic variables for all scalar data columns of `instance`.

Columns whose value is not a compatible primitive type are skipped.

**Parameters:**
- `instance`: `Any` — The domain object to inspect.
- `symbolic_root`: `Variable` — The symbolic variable rooted at `instance`.
- `data_access_object_class`: `type[DataAccessObject]` — The data access object class of the instance's type.
- `column_names`: `tuple[str, ...]` — Names of the scalar data columns of the instance's schema.

**Returns:** `list[MappedVariable]` — One typed `MappedVariable` per compatible scalar attribute.

**Implementation Details:**
- Key calls: `FeatureExtractor._as_feature_value`, `getattr`, `get_python_type_from_sqlalchemy_column`, `isinstance`, `FeatureExtractor._type_of_column_value`, `result.append`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:160 (FeatureExtractor._extract_features)`

#### `FeatureExtractor._as_feature_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L227-L245`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L227-L245) (19 LOC)

```python
@staticmethod
def _as_feature_value(*, value: Any, type_: type) -> Any
```

**Explanation:** The value as a feature holds it.

A domain object may hold a number as a constant symbolic expression where its
column holds the number itself, so such an expression is evaluated.

**Parameters:**
- `value`: `Any` — The value read from a domain object.
- `type_`: `type` — The type the feature of that value ranges over.

**Returns:** `Any` — The value as `type_` if it is a constant symbolic expression of a number, otherwise the value unchanged.

**Implementation Details:**
- Key calls: `isinstance`, `value.is_constant`, `type_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:211 (FeatureExtractor._process_attributes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:344 (FeatureExtractor.apply_mapping)`

#### `FeatureExtractor._type_of_column_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L248-L263`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L248-L263) (16 LOC)

```python
@staticmethod
def _type_of_column_value(*, column: sqlalchemy.Column, value: Any) -> type
```

**Explanation:** The python type of what a column holds.

A column storing enum members of any enum says only `enum.Enum`, which
has no members of its own to build a domain from, so the value standing in it
says which enum it is.

**Parameters:**
- `column`: `sqlalchemy.Column` — The column the value was read from.
- `value`: `Any` — The value read from it.

**Returns:** `type` — The type a variable over this column ranges over.

**Implementation Details:**
- Key calls: `type`, `get_python_type_from_sqlalchemy_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:220 (FeatureExtractor._process_attributes)`

#### `FeatureExtractor._process_many_to_one`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L266-L288`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L266-L288) (23 LOC)

```python
@staticmethod
def _process_many_to_one(*, instance: Any, symbolic_root: Variable, relationships: tuple[SingleRelationship, ...]) -> deque[Any]
```

**Explanation:** Enqueues non-null single-valued relations for further BFS traversal.

**Parameters:**
- `instance`: `Any` — The domain object to inspect.
- `symbolic_root`: `Variable` — The symbolic variable rooted at `instance`.
- `relationships`: `tuple[SingleRelationship, ...]` — Single-valued relationships of the instance's schema.

**Returns:** `deque[Any]` — `(child_instance, child_symbolic)` pairs ready for BFS expansion.

**Implementation Details:**
- Key calls: `getattr`, `queue.append`, `deque`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:175 (FeatureExtractor._extract_features)`

#### `FeatureExtractor._process_many_to_many`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L291-L318`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L291-L318) (28 LOC)

```python
@staticmethod
def _process_many_to_many(*, current_instance: Any, relationships: tuple[CollectionRelationship, ...]) -> dict[str, list[MappedVariable]]
```

**Explanation:** Resolves collection-valued (`CollectionRelationship`) fields on `current_instance` into symbolic aggregation features. Looks up an `AggregationStatistic` role subclass via `get_aggregation_class(type(current_instance))` (returning an empty `defaultdict(list)` if none exists), skips empty collections, and for each populated collection instantiates the role scoped to `relationship.key` to gather its `symbolic_aggregation_features()`.

**Contract (Docstring):** Collects aggregation statistic variables for all collection-valued relations of
`current_instance`.

**Parameters:**
- `current_instance`: `Any` — The domain object to inspect.
- `relationships`: `tuple[CollectionRelationship, ...]` — Collection-valued relationships of the instance's schema.

**Returns:** `dict[str, list[MappedVariable]]` — A mapping from each collection field name to its aggregation variables.

**Implementation Details:**
- Key calls: `getattr`, `aggregation_cls`, `aggregation_instance.symbolic_aggregation_features`, `result[relationship.key].append`, `get_aggregation_class`, `type`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:169 (FeatureExtractor._extract_features)`

#### `FeatureExtractor.apply_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L320-L349`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L320-L349) (30 LOC)

```python
def apply_mapping(self, *, instance: Any) -> list[Any]
```

**Explanation:** Extracts an ordered row of concrete feature values from a single domain `instance` matching `self.features`. Instantiates the object's `AggregationStatistic` role (if defined) once, then evaluates each feature via `apply_mapping_on_external_root` against either `aggregation_instance` (for features in `self.aggregation_features`) or `instance` directly (normalizing constant symbolic math values with `_as_feature_value`). Invoked by `create_dataframe`, `UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable`, and `RelationalProbabilisticCircuit._build_child_joint_dataframe`.

**Contract (Docstring):** Extracts the mapped values for each feature from the given instance.

**Parameters:**
- `instance`: `Any` — The instance to extract features from.

**Returns:** `list[Any]` — A list of mapped values.

**Implementation Details:**
- Key calls: `result.append`, `feature.apply_mapping_on_external_root`, `self._as_feature_value`, `aggregation_cls`, `get_aggregation_class`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 9)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:358 (FeatureExtractor.create_dataframe)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:842 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:309 (RelationalProbabilisticCircuit._build_child_joint_dataframe)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:306 (RelationalProbabilisticCircuit._build_child_joint_dataframe)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:56 (test_single_aggregation)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:81 (test_feature_extraction_with_aggregation_statistics)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:102 (test_multiple_exchangeable_parts)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:109 (test_aggregation_count_values)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:351 (test_base_class_objects_aggregation_produces_same_values_for_scene_with_exchangeable_parts_as_for_scene_room)` (+4 more)

#### `FeatureExtractor.create_dataframe`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L351-L360`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L351-L360) (10 LOC)

```python
def create_dataframe(self, *, instances: list[Any]) -> pd.DataFrame
```

**Explanation:** Maps every object in `instances` to a feature vector using `apply_mapping` and assembles a `pandas.DataFrame` whose column names are the symbolic `_name_` strings of `self.features`. Actively used cross-package in `experiments/confidence_aware_eql` (`PerClassConfidenceModel.log_likelihood_of`, `extract_feature_dataframe`) as well as by `RelationalProbabilisticCircuit._build_class_dataframe` and `TrialModel.registry_near_successes`.

**Contract (Docstring):** Create a dataframe from the given instances.

**Parameters:**
- `instances`: `list[Any]` — The instances to create the dataframe from.

**Returns:** `pd.DataFrame` — A dataframe containing the mapped values for each feature.

**Implementation Details:**
- Key calls: `pd.DataFrame`, `self.apply_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 0, tests: 8)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:164 (PerClassConfidenceModel.log_likelihood_of)`, `experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:66 (extract_feature_dataframe)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:228 (TrialModel.registry_near_successes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:226 (TrialModel.registry_near_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:272 (RelationalProbabilisticCircuit._build_class_dataframe)`
- Test references: `test/krrood_test/test_feature_extraction/test_feature_extraction.py:104 (test_features_extraction)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:132 (test_create_dataframe_with_aggregations)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:157 (test_dataframe_preprocessing)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:100 (test_the_statement_names_its_variables_like_the_features_of_the_parameters)`, `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:95 (test_a_query_on_a_domain_attribute_reads_the_variable_learned_for_it)` (+3 more)

#### `FeatureExtractor.preprocess_dataframe`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:L362-L387`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py#L362-L387) (26 LOC)

```python
def preprocess_dataframe(self, *, df: pd.DataFrame) -> pd.DataFrame
```

**Explanation:** Validates that every column of `df` corresponds to a feature type that `JointProbabilityTree` and `infer_variables_from_dataframe` can fit. Leaves `enum.EnumType` columns untouched so JPT splits them categorically using enum member hashes without float rounding, verifies all other non-`None` feature types belong to `compatible_types`, and raises `UnsupportedFeatureTypeError` on any incompatible column before returning `df`. Called cross-package in `experiments/confidence_aware_eql` and by `RelationalProbabilisticCircuit._build_class_dataframe`.

**Contract (Docstring):** Check the dataframe's columns are of types a JointProbabilityTree can be fitted
on.

Enum and boolean columns are left as they are: `infer_variables_from_dataframe`
types either as a `Symbolic` variable over the values present, which is what
JPT needs to split on it by category rather than by a numeric threshold. An enum
member itself is also what a query later conditions on, so its leaf keeps the
member's own hash; storing the hash as a number instead would round it through
a float and never match the member again.

**Parameters:**
- `df`: `pd.DataFrame` — The dataframe to preprocess.

**Returns:** `pd.DataFrame` — The dataframe in a JPT compatible format.

**Implementation Details:**
- Key calls: `isinstance`, `UnsupportedFeatureTypeError`, `dict`, `zip`
- Raises: `UnsupportedFeatureTypeError` (If a column's type cannot be fitted on.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:167 (PerClassConfidenceModel.log_likelihood_of)`, `experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:67 (extract_feature_dataframe)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:273 (RelationalProbabilisticCircuit._build_class_dataframe)`
- Test references: `test/krrood_test/test_feature_extraction/test_feature_extraction.py:158 (test_dataframe_preprocessing)`
