[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.feature_extraction.aggregations`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py) (301 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 2 classes, 3 top-level functions, 12 total functions/methods (11 active, 1 test-only, 0 unreferenced)

## Overview

Implements the `Role`-based `AggregationStatistic` framework for declaring summary statistics over collection-valued (exchangeable-part) fields of domain objects without modifying the domain classes themselves. Provides the `@aggregation_statistic(variable(Owner).field)` decorator backed by `_AggregationStatisticDescriptor`, MRO-aware automatic subclass discovery (`get_aggregation_class`), symbolic EQL feature construction (`symbolic_features_of_field`), and `compute_aggregation_statistics` for evaluating latent aggregation features during relational circuit grounding.

> **Module docstring:** Statistics that aggregate the values of a feature over many objects.

## Contents

- **Top-Level Functions:** [`aggregation_statistic`](#aggregation_statistic), [`get_aggregation_class`](#get_aggregation_class), [`compute_aggregation_statistics`](#compute_aggregation_statistics)
- **Classes:** [`_AggregationStatisticDescriptor`](#class-_aggregationstatisticdescriptor) (1 methods), [`AggregationStatistic`](#class-aggregationstatistic) (7 methods)

## Top-Level Functions

### `aggregation_statistic`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L63-L91`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L63-L91) (29 LOC)

```python
def aggregation_statistic(aggregated_field: Attribute) -> Callable[[Callable], _AggregationStatisticDescriptor]
```

**Explanation:** Decorator factory marking a method on an `AggregationStatistic` subclass as a summary feature over a specific exchangeable-part (collection) field. Validates that `aggregated_field` is an EQL `Attribute` whose direct child is a `SymbolicVariable` (raising `InvalidAggregatedFieldError` otherwise) and returns a closure that wraps the decorated function in an `_AggregationStatisticDescriptor` bound to `aggregated_field._attribute_name_`. Actively used cross-package in `experiments` (e.g. `MutagenesisMoleculeAggregations` in `experiments/causal_reasoning/mutagenesis/domain.py`) to declare relational graph statistics.

**Contract (Docstring):** Marks a method as an aggregation statistic for an exchangeable-part field.

The containing class is discovered automatically via
`__set_name__` — there is no need to pass it explicitly.

Example: `@aggregation_statistic(variable(Shelf).layers)` marks a statistic over
the `layers` of a `Shelf`.

**Parameters:**
- `aggregated_field`: `Attribute` — A symbolic attribute of a variable, naming the field this statistic aggregates for.

**Returns:** `Callable[[Callable], _AggregationStatisticDescriptor]`

**Implementation Details:**
- Key calls: `isinstance`, `InvalidAggregatedFieldError`
- Raises: `InvalidAggregatedFieldError` (If `aggregated_field` is not a direct attribute of a variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 0, dynamic: 0, tests: 22)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:155 (MutagenesisMoleculeAggregations.atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:168 (MutagenesisMoleculeAggregations.chlorine_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:181 (MutagenesisMoleculeAggregations.branching_atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:195 (MutagenesisMoleculeAggregations.double_bond_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:208 (MutagenesisMoleculeAggregations.aromatic_bond_count)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:28 (RelationalCircuitExperimentShelfLayerAggregations.total_count)` (+1 more)
- Test references: `test/krrood_test/dataset/example_classes.py:942 (SceneObjectAggregationBase.chair_count)`, `test/krrood_test/dataset/example_classes.py:955 (SceneObjectAggregationBase.table_count)`, `test/krrood_test/dataset/example_classes.py:968 (SceneObjectAggregationBase.total_count)`, `test/krrood_test/dataset/example_classes.py:993 (SceneWithExchangeablePartsAggregations.room_count)`, `test/krrood_test/dataset/example_classes.py:1033 (SceneFloorAggregations.room_count)` (+17 more)

#### `aggregation_statistic.<locals>.decorator`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L86-L89`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L86-L89) (4 LOC)

```python
def decorator(func: Callable) -> _AggregationStatisticDescriptor
```

**Explanation:** Inner decorator closure returned by `aggregation_statistic` that binds the decorated statistic callable `func` to the validated `aggregated_field._attribute_name_` by constructing and returning an `_AggregationStatisticDescriptor`. When Python executes the class body, that descriptor's `__set_name__` hook registers `func` and restores the plain method.

**Parameters:**
- `func`: `Callable`

**Returns:** `_AggregationStatisticDescriptor`

**Implementation Details:**
- Key calls: `_AggregationStatisticDescriptor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `aggregation_statistic` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_aggregation_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L95-L113`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L95-L113) (19 LOC)

```python
@lru_cache(maxsize=None)
def get_aggregation_class(owner: type) -> type[AggregationStatistic] | None
```

**Explanation:** Returns the most specific `AggregationStatistic` subclass for `owner`.

Walks the MRO of `owner` from most specific to least specific, returning the first
subclass of `AggregationStatistic` whose role taker type matches that ancestor.
This means that if `B` extends `A` and only `AggregationStatistic[A]` exists,
a lookup for `B` will return it.

**Parameters:**
- `owner`: `type` — The domain class to look up.

**Returns:** `type[AggregationStatistic] | None` — The most specific matching subclass, or `None` if none has been defined.

**Implementation Details:**
- Key calls: `get_generic_type_parameters`, `list`, `recursive_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:279 (compute_aggregation_statistics)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:305 (FeatureExtractor._process_many_to_many)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:329 (FeatureExtractor.apply_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:580 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:51 (test_single_aggregation)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:107 (test_aggregation_count_values)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:213 (test_aggregation_class_discovered_for_concrete_subclasses)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:214 (test_aggregation_class_discovered_for_concrete_subclasses)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:321 (test_get_aggregation_class_returns_scene_room_aggregations_for_scene_room)` (+1 more)

### `compute_aggregation_statistics`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L260-L301`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L260-L301) (42 LOC)

```python
def compute_aggregation_statistics(domain_object, field_name: str, latent_variables: list[Variable]) -> dict[Variable, Any]
```

**Explanation:** Evaluates all registered aggregation statistics for `field_name` on `domain_object` whose symbolic feature names match a variable in `latent_variables`. Looks up the most specific `AggregationStatistic` subclass via `get_aggregation_class`, instantiates it as a role of `domain_object`, evaluates each matching `MappedVariable` with `apply_mapping_on_external_root`, and checks domain compatibility via `latent_variable.make_value` (logging a fallback to Monte-Carlo integration on `ValueError`/`TypeError` while still recording the raw value). Called by `RelationalGrounding.part_grounder` and `RelationalProbabilisticCircuit.query_shape` in `krrood-probabilistic-models`.

**Contract (Docstring):** Evaluate the aggregation statistics of one exchangeable-part field against a domain
object and map the results to latent variables.

Each statistic is evaluated only if its name matches a latent variable.

**Parameters:**
- `domain_object` — The domain object whose aggregation statistics are computed.
- `field_name`: `str` — The exchangeable-part field whose statistics are evaluated.
- `latent_variables`: `list[Variable]` — Latent variables that define which statistics are relevant.

**Returns:** `dict[Variable, Any]` — A mapping from matched latent variables to their observed values.

**Implementation Details:**
- Key calls: `aggregation_class.symbolic_features_of_field`, `feature_function.apply_mapping_on_external_root`, `latent_variable.make_value`, `logger.info`, `aggregation_class`, `get_aggregation_class`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:604 (RelationalGrounding.part_grounder)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:526 (RelationalProbabilisticCircuit.query_shape)`

## Classes

### Class `_AggregationStatisticDescriptor`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L36-L60`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L36-L60) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Descriptor returned by `aggregation_statistic`.

When Python constructs the enclosing class, it calls `__set_name__` with the
owner class and the attribute name. At that point the function is registered and the
descriptor replaces itself with the bare function so normal method-call semantics
are preserved.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_name` | `str` | *(required)* | The exchangeable-part field this statistic aggregates over. |
| `func` | `Callable` | *(required)* | The wrapped statistic method. |

#### `_AggregationStatisticDescriptor.__set_name__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L56-L60`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L56-L60) (5 LOC)

```python
def __set_name__(self, owner: type[AggregationStatistic], name: str) -> None
```

**Explanation:** Descriptor lifecycle hook invoked automatically by Python when an `AggregationStatistic` subclass body is constructed. Ensures the owner class has its own `aggregation_registry` dictionary (initializing a `defaultdict(list)` on `owner.__dict__` if absent), appends `self.func` under `self.field_name`, and replaces the descriptor attribute on `owner` with the raw function `self.func` so normal method binding and inspection remain intact.

**Parameters:**
- `owner`: `type[AggregationStatistic]`
- `name`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `setattr`, `owner.aggregation_registry[self.field_name].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `AggregationStatistic`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L117-L257`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L117-L257) | **Bases:** `Role[TAggregatedObject]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 9 prod, 11 test

Base class for aggregation statistics over a domain object's exchangeable-
part fields.

An aggregation statistic is a `krrood.patterns.role.Role` of the domain
object it describes: it adds statistics to the object without changing its type or
identity, and the object's own attributes are readable through it.

Subclasses bind `TAggregatedObject` to the type of the role taker and declare one
or more methods, each annotated with `aggregation_statistic`.  Discovery
happens automatically via `get_aggregation_class` — no explicit registration
is required.

Set `field_name` to scope `aggregation_features` and related methods to
a single exchangeable-part field.

> **Note:**
    Each owner class may have at most one `AggregationStatistic` subclass, which must
    handle all of its exchangeable-part fields.  Shared logic across owner types should
    be extracted to an intermediate abstract subclass whose concrete children each bind
    their own role taker type.  The intermediate class declares its own bounded
    TypeVar `S = TypeVar("S", bound=Base)` and inherits from
    `AggregationStatistic[S]`; when all owner types share a common supertype
    `Base`, this lets it access `self.role_taker` with the full interface of
    `Base` without losing type safety in the concrete subclasses.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_name` | `str \| None` | `None` | The exchangeable-part field this instance is scoped to.  Must be set before accessing `aggregation_features`. |
| `aggregation_registry` | `ClassVar[dict[str, list[Callable]]]` | `defaultdict(list)` | Methods marked with `aggregation_statistic` that are defined directly on this class.  Keys are field names; values are the registered callables.  Each subclass receives its own registry via `__init_subclass__` so registrations never bleed across unrelated branches of the hierarchy. |

#### `AggregationStatistic.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L162-L165`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L162-L165) (4 LOC)

```python
def __init_subclass__(cls, **kwargs: Any) -> None
```

**Explanation (Inherited from `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptorOwner.__init_subclass__`):** Turn every field this subclass declares over an inherited descriptor into a
`dataclasses.Field` that leaves no class attribute in its place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.aggregation_registry`
- Key calls: `defaultdict`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptorOwner.__init_subclass__, krrood.patterns.subclass_safe_generic.SubClassSafeGeneric.__init_subclass__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptorOwner.__init_subclass__`, `krrood.patterns.subclass_safe_generic.SubClassSafeGeneric.__init_subclass__`

#### `AggregationStatistic._registered_names_for_field`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L168-L182`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L168-L182) (15 LOC)

```python
@classmethod
def _registered_names_for_field(cls, *, field_name: str) -> set[str]
```

**Explanation:** Collect the names of all statistics registered for `field_name` across the MRO
so inherited registrations are included.

**Parameters:**
- `field_name`: `str` — The exchangeable-part field to look up.

**Returns:** `set[str]` — Names of all callables registered under `field_name`.

**Implementation Details:**
- Key calls: `issubclass`, `names.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:194 (AggregationStatistic.aggregation_features_of_field)`

#### `AggregationStatistic.aggregation_features_of_field`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L185-L199`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L185-L199) (15 LOC)

```python
@classmethod
def aggregation_features_of_field(cls, *, field_name: str) -> list[Callable]
```

**Explanation:** All methods on this class marked with `aggregation_statistic` for
`field_name`.

**Parameters:**
- `field_name`: `str` — The exchangeable-part field to look up.

**Returns:** `list[Callable]` — The marked callable methods for the given field, sorted alphabetically by name.

**Implementation Details:**
- Key calls: `inspect.getmembers`, `cls._registered_names_for_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:216 (AggregationStatistic.symbolic_features_of_field)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:456 (test_statistics_are_registered_under_the_field_of_the_given_variable)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:462 (test_statistics_are_registered_under_the_field_of_the_given_variable)`

#### `AggregationStatistic.symbolic_features_of_field`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L202-L217`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L202-L217) (16 LOC)

```python
@classmethod
def symbolic_features_of_field(cls, *, field_name: str) -> list[MappedVariable]
```

**Explanation:** Symbolic variables for the statistic methods that aggregate `field_name`.

Requires no domain object, so the features of an already fitted model can be
recreated from the class alone.

**Parameters:**
- `field_name`: `str` — The exchangeable-part field to look up.

**Returns:** `list[MappedVariable]` — One `krrood.entity_query_language.core.mapped_variable.MappedVariable` per matching statistic method, in alphabetical order.

**Implementation Details:**
- Key calls: `getattr(aggregation_variable, func.__name__)`, `getattr`, `cls.aggregation_features_of_field`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:244 (AggregationStatistic.symbolic_aggregation_features)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:284 (compute_aggregation_statistics)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:389 (test_symbolic_features_are_derivable_without_a_domain_object)`

#### `AggregationStatistic.aggregation_features`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L220-L231`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L220-L231) (12 LOC)

```python
@property
def aggregation_features(self) -> list[Callable]
```

**Explanation:** All methods on this class marked with `aggregation_statistic` for
`field_name`.

**Returns:** `list[Callable]` — The marked callable methods for the scoped field, sorted alphabetically by name.

**Implementation Details:**
- Key calls: `type(self).aggregation_features_of_field`, `type`, `MissingFieldNameError`
- Raises: `MissingFieldNameError` (If `field_name` was not provided.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 14)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:255 (AggregationStatistic.apply_mapping)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:53 (test_single_aggregation)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:131 (test_only_marked_methods_are_statistics)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:162 (test_registry_is_isolated_between_unrelated_subclasses)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:163 (test_registry_is_isolated_between_unrelated_subclasses)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:182 (test_inherited_statistics_are_visible_in_subclass)` (+9 more)

#### `AggregationStatistic.symbolic_aggregation_features`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L233-L244`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L233-L244) (12 LOC)

```python
def symbolic_aggregation_features(self) -> list[MappedVariable]
```

**Explanation:** Symbolic variables for statistic methods that aggregate
`field_name`.

**Returns:** `list[MappedVariable]` — One `krrood.entity_query_language.core.mapped_variable.MappedVariable` per matching statistic method, in alphabetical order.

**Implementation Details:**
- Key calls: `type(self).symbolic_features_of_field`, `type`, `MissingFieldNameError`
- Raises: `MissingFieldNameError` (If `field_name` was not provided.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:255 (AggregationStatistic.apply_mapping)`
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:54 (test_single_aggregation)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:390 (test_symbolic_features_are_derivable_without_a_domain_object)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:401 (test_symbolic_aggregation_features_require_a_field_name)`

#### `AggregationStatistic.apply_mapping`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L246-L257`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py#L246-L257) (12 LOC)

```python
def apply_mapping(self) -> dict[str, Any]
```

**Explanation:** Evaluates every statistic for `field_name` against this instance.

**Returns:** `dict[str, Any]` — A mapping from each statistic method name to its computed value.

**Implementation Details:**
- Key calls: `feature.apply_mapping_on_external_root`, `zip`, `self.symbolic_aggregation_features`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_feature_extraction/test_aggregations.py:56 (test_single_aggregation)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:109 (test_aggregation_count_values)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:351 (test_base_class_objects_aggregation_produces_same_values_for_scene_with_exchangeable_parts_as_for_scene_room)`, `test/krrood_test/test_feature_extraction/test_aggregations.py:373 (test_room_count_computes_correct_number_of_rooms)`, `test/krrood_test/test_feature_extraction/test_feature_extraction.py:141 (test_apply_mapping_with_aggregations)`
