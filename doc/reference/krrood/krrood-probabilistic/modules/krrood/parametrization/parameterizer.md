[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.parameterizer`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py) (1281 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 6 classes, 0 top-level functions, 44 total functions/methods (44 active, 0 test-only, 0 unreferenced)

## Overview

Core EQL-to-probabilistic bridge defining `ModelQueryParameters` and its three specializations: `UnderspecifiedParameters` (for `Match` and `distribution_of`), `SelectedAttributesParameters` (for closed-form `average(...)`), and `ConditionParameters` (for `probability_of(...)`). Extracts random variables, conditioning literals, where-clause and domain-variable truncation events, `Cause`/`Confounder`/`CausesEffect` markers, and handles bidirectional conversion between numpy model samples (`bindings_from_model_samples`, `SampleColumn`) and EQL bindings (`model_sample_from_bindings`, `DomainObjectFeature`).

> **Module docstring:** The parameters an entity query is translated to for a probabilistic model: its random
variables and the events its conditions describe.

## Contents

- **Classes:** [`ModelQueryParameters`](#class-modelqueryparameters) (4 methods), [`DomainObjectFeature`](#class-domainobjectfeature) (1 methods), [`SampleColumn`](#class-samplecolumn) (1 methods), [`UnderspecifiedParameters`](#class-underspecifiedparameters) (32 methods), [`SelectedAttributesParameters`](#class-selectedattributesparameters) (2 methods), [`ConditionParameters`](#class-conditionparameters) (4 methods)

## Classes

### Class `ModelQueryParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L65-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L65-L135) | **Bases:** `ABC` | **Class references:** 10 prod, 0 test

Shared interface between EQL constructs and `ProbabilisticModel`: whatever a
`krrood.parametrization.model_registries.ModelRegistry` needs to resolve a
model, regardless of which EQL construct is asking.

Three constructs each build their own parameters this way --
`UnderspecifiedParameters` for a `Match` (`distribution_of(...)` too,
which wraps one), `SelectedAttributesParameters` for a bare attribute
selection (`average(...)`), and `ConditionParameters` for a bare condition
(`probability_of(...)`) -- so a registry can type against this one interface
instead of a union of the three.

#### `ModelQueryParameters.variables`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L81-L85`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L81-L85) (5 LOC)

```python
@property
@abstractmethod
def variables(self) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary that maps variable names to the random events variables this query references.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 2, tests: 0)
- Overridden by: `krrood.parametrization.parameterizer.UnderspecifiedParameters.variables`, `krrood.parametrization.parameterizer.SelectedAttributesParameters.variables`, `krrood.parametrization.parameterizer.ConditionParameters.variables`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:68 (FullyFactorizedRegistry.get_model)`, `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:93 (UniformPriorRegistry.get_model)`, `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:98 (UniformPriorRegistry.get_model)`, `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:100 (UniformPriorRegistry.get_model)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:98 (ModelQueryParameters.variable_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:100 (ModelQueryParameters.variable_of)`

#### `ModelQueryParameters.variable_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L87-L100`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L87-L100) (14 LOC)

```python
def variable_of(self, *, attribute: MappedVariable) -> krrood.random_events.variable.Variable
```

**Explanation:** Looks up the `krrood.random_events.variable.Variable` corresponding to an EQL `MappedVariable` `attribute` by normalizing it to `attribute._variable_rooted_._name_` and indexing `self.variables`. Raises `AttributeNotParameterized` if that attribute was neither assigned in the match pattern nor constrained in a `where` clause. Used cross-package in `coraplex` (`MoveToReachTrainingEnvironment.setup_backend`) to wire query attributes to trained probabilistic models.

**Parameters:**
- `attribute`: `MappedVariable` — An attribute of the query, such as `query.pose.position.x`.

**Returns:** `krrood.random_events.variable.Variable` — The random events variable that stands for the attribute.

**Implementation Details:**
- Key calls: `AttributeNotParameterized`
- Raises: `AttributeNotParameterized` (If the query has no variable for the attribute.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:266 (MoveToReachTrainingEnvironment.setup_backend)`, `coraplex/src/coraplex/training_environments/training_environment.py:269 (MoveToReachTrainingEnvironment.setup_backend)`, `coraplex/src/coraplex/training_environments/training_environment.py:272 (MoveToReachTrainingEnvironment.setup_backend)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:175 (test_variable_of_nested_attribute_is_the_variable_its_literal_conditions)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:176 (test_variable_of_nested_attribute_is_the_variable_its_literal_conditions)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:184 (test_variable_of_attribute_missing_from_the_pattern_raises)`

#### `ModelQueryParameters.queried_class`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L104-L109`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L104-L109) (6 LOC)

```python
@property
@abstractmethod
def queried_class(self) -> type
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `type` — The single class this query's model must be resolved for.

**Implementation Details:**
- Raises: `JointQueryAcrossClassesNotSupported` (If the query references attributes reached from more than one owner class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.parameterizer.UnderspecifiedParameters.queried_class`, `krrood.parametrization.parameterizer.SelectedAttributesParameters.queried_class`, `krrood.parametrization.parameterizer.ConditionParameters.queried_class`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:121 (DictRegistry.get_model)`, `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:230 (CausalCircuitRegistry.get_model)`

#### `ModelQueryParameters._single_owner_class`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L112-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L112-L135) (24 LOC)

```python
@staticmethod
def _single_owner_class(*, attributes: Iterable[Attribute]) -> type
```

**Explanation:** Shared `queried_class` implementation for the two subclasses
(`SelectedAttributesParameters`, `ConditionParameters`) that
resolve their class from a plain collection of attributes rather than a
`Match`'s own selected variable.

**Parameters:**
- `attributes`: `Iterable[Attribute]` — The attributes a subclass's `queried_class` was given.

**Returns:** `type` — The single class every attribute is reached from -- the class of each attribute chain's root `variable(...)`, not its immediate parent (so a multi-hop chain like `x.arm.battery` resolves to `x`'s class, matching what every :class:`ModelRegistry <krrood.parametrization.model_registries.ModelRegistry>` is keyed on, not `Arm`).

**Implementation Details:**
- Key calls: `owner_classes.pop`, `len`, `JointQueryAcrossClassesNotSupported`
- Raises: `JointQueryAcrossClassesNotSupported` (If the attributes are reached from more than one owner class -- every :class:`ModelRegistry <krrood.parametrization.model_registries.ModelRegistry>` resolves a single model per class, so a query joining several classes' models is not supported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1225 (SelectedAttributesParameters.queried_class)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1281 (ConditionParameters.queried_class)`

### Class `DomainObjectFeature`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L139-L171`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L139-L171) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A feature of the objects a pattern variable ranges over, which a probabilistic model
represents as a variable of its own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_match` | `AttributeMatch` | *(required)* | The attribute match whose assigned variable ranges over the objects. |
| `variable` | `krrood.random_events.variable.Variable` | *(required)* | The variable of the model that represents the feature. |
| `values_by_object_hash` | `dict[int, Any]` | `field(default_factory=dict)` | The value of the feature for every object in the domain, keyed by the object's hash. |

#### `DomainObjectFeature.value_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L160-L171`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L160-L171) (12 LOC)

```python
def value_of(self, *, domain_object: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `domain_object`: `Any` — An object in the domain of the assigned variable.

**Returns:** `Any` — The value of the feature for that object.

**Implementation Details:**
- Key calls: `hash`, `ValueOutsideVariableDomain`
- Raises: `ValueOutsideVariableDomain` (If the object is not in the domain of the assigned variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1033 (UnderspecifiedParameters._model_sample_value)`

### Class `SampleColumn`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L175-L212`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L175-L212) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

How one column of the samples of a probabilistic model binds the variable assigned
to an attribute of a match's pattern.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `index` | `int` | *(required)* | The index of the column. |
| `assigned_variable` | `SymbolicExpression` | *(required)* | The variable assigned to the attribute, which the column binds. |
| `values_by_sample_value` | `dict[float, Hashable] \| None` | `None` | The value of the attribute for every value of a symbolic column, or `None` if the samples are the values themselves. |
| `is_integer` | `bool` | `False` | Whether the attribute holds whole numbers, which the samples store as floats. |

#### `SampleColumn.value_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L202-L212`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L202-L212) (11 LOC)

```python
def value_in(self, *, sample: np.ndarray) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `sample`: `np.ndarray` — A sample of the model.

**Returns:** `Any` — The value the sample gives the assigned variable.

**Implementation Details:**
- Key calls: `value.item`, `int`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:921 (UnderspecifiedParameters.bindings_from_model_samples)`

### Class `UnderspecifiedParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L216-L1195`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L216-L1195) | **Bases:** `ModelQueryParameters` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 28 prod, 50 test

A class that extracts all necessary information from a
{py:class}`~krrood.entity_query_language.query.match.Match` and binds it together.

Instances of this can be used to parameterize objects with underspecified variables
using generative models. This generally serves as glue between `ProbabilisticModel`
and `Match`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statement` | `Match` | *(required)* | The match to extract information from. |
| `_random_event_compiler` | `WhereExpressionToRandomEventTranslator \| None` | `field(init=False)` | The translator that extracts a random event from the where conditions.  Only exists if the statement has a where condition. |
| `truncation_assignments_from_where_conditions` | `Event \| None` | `field(init=False, default=None)` | The where condition as random event.  Only exists if the statement has a where condition. |
| `conditioning_assignments_from_literal_values` | `dict[krrood.random_events.variable.Variable, Any]` | `field(init=False, default_factory=dict)` | Dictionary of events that are created from literal values, e.g. actual values.  These are the assignments, that the probabilistic model is *conditioned* on. |
| `truncation_assignments_from_krrood_variables` | `list[Event]` | `field(init=False, default_factory=list)` | List of events that are created from symbolic expressions, e.g. variable assignments.  These are the assignments, that the probabilistic model is *truncated* on. They may contain literals in their domains, however, the difference to `_events_from_literal_values` is, that these events are not directly used for conditioning, but rather for truncation. This means, that the events of this list do not change the weights of sum nodes in probabilistic circuits. |
| `_symbolic_expression_event_cache` | `dict[SymbolicExpression, tuple[Event, dict[str, krrood.random_events.variable.Variable]]]` | `field(init=False, default_factory=dict)` | A cache for events that are created from symbolic expressions. |
| `_domain_objects_cache` | `dict[SymbolicExpression, list[Any]]` | `field(init=False, default_factory=dict)` | The values each assigned expression evaluated to, so an expression creating its values anew on every evaluation offers the same objects wherever its domain is read. |
| `search_cause_variables` | `list[krrood.random_events.variable.Variable]` | `field(init=False, default_factory=list)` | Variables assigned a `Cause` (`cause`) marker: the do()-intervention targets `ProbabilisticBackend` should search over. |
| `search_confounder_variables` | `list[krrood.random_events.variable.Variable]` | `field(init=False, default_factory=list)` | Variables assigned a `Confounder` (`confounder`) marker: Pearl's backdoor-criterion adjustment set `ProbabilisticBackend` should sum out of each cause candidate's interventional probability, so it is not left baked into the correlation between cause and effect. |
| `effect_variables_from_causes_effect` | `list[krrood.random_events.variable.Variable]` | `field(init=False, default_factory=list)` | Variables compared in a `causes_effect(...)` condition: the effect(s) a `Cause` search should optimize the interventional probability of. |
| `_domain_object_features` | `dict[str, DomainObjectFeature]` | `field(init=False, default_factory=dict)` | The features of the objects a pattern variable ranges over, keyed by the name of the model variable each feature is represented by. |
| `derived_adjustment_variables` | `dict[krrood.random_events.variable.Variable, list[krrood.random_events.variable.Variable]]` | `field(init=False, default_factory=dict)` | Per cause variable, the variables a learned causal structure chose to adjust for, among those the query names, in place of those marked `confounder`. |

#### `UnderspecifiedParameters.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L331-L341`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L331-L341) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes an `UnderspecifiedParameters` instance from `self.statement` (`Match`) by building the underlying EQL query expression, creating a `WhereExpressionToRandomEventTranslator` over the conjunction of `statement._where_conditions_`, and compiling `truncation_assignments_from_where_conditions` when `where` clauses exist. Forces evaluation of the cached `variables` property so all conditioning assignments, variable truncations, and cause/confounder lists are populated up front, then calls `_extract_effect_variables_from_causes_effect_conditions`.

**Implementation Details:**
- Mutates state: `self._random_event_compiler`, `self.truncation_assignments_from_where_conditions`
- Key calls: `self._extract_effect_variables_from_causes_effect_conditions`, `self._random_event_compiler.translate`, `WhereExpressionToRandomEventTranslator`, `and_`, `self.statement._get_expression_().build`, `self.statement._get_expression_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UnderspecifiedParameters.adjustment_variables_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L343-L353`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L343-L353) (11 LOC)

```python
def adjustment_variables_of(self, *, cause_variable: krrood.random_events.variable.Variable) -> list[krrood.random_events.variable.Variable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cause_variable`: `krrood.random_events.variable.Variable` — A cause variable of the query.

**Returns:** `list[krrood.random_events.variable.Variable]` — The variables intervening on it adjusts for: those a learned causal structure chose for it, else those marked `confounder`.

**Implementation Details:**
- Key calls: `self.derived_adjustment_variables.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:364 (UnderspecifiedParameters.adjustment_variables)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:328 (ProbabilisticBackend._resolve_cause_and_effect_variables)`
- Test references: `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:275 (test_each_cause_candidate_gets_its_own_adjustment_set)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:324 (repaired_adjustment_names)`

#### `UnderspecifiedParameters.adjustment_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L356-L368`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L356-L368) (13 LOC)

```python
@property
def adjustment_variables(self) -> list[krrood.random_events.variable.Variable]
```

**Explanation:** Read-only property returning `list(dict.fromkeys((variable for cause_variable in self.search_cause_variables for variable in self.adjustment_variables_of(cause_variable=cause_variable)))) or list(self.search_co`.

**Returns:** `list[krrood.random_events.variable.Variable]` — The variables any cause of the query adjusts for, each once.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`, `self.adjustment_variables_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:208 (RelationalCircuitRegistry._as_causal_circuit)`

#### `UnderspecifiedParameters._extract_effect_variables_from_causes_effect_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L370-L386`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L370-L386) (17 LOC)

```python
def _extract_effect_variables_from_causes_effect_conditions(self) -> None
```

**Explanation:** Populate `effect_variables_from_causes_effect` by walking the where
conditions for
`krrood.entity_query_language.operators.causal.CausesEffect` nodes and
reading the variable(s) their wrapped comparator(s) compare.

**Returns:** `None`

**Implementation Details:**
- Key calls: `itertools.chain`, `isinstance`, `flatten_operands`, `self.effect_variables_from_causes_effect.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:341 (UnderspecifiedParameters.__post_init__)`

#### `UnderspecifiedParameters.variables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L389-L406`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L389-L406) (18 LOC)

```python
@cached_property
def variables(self) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Cached property that builds and returns the mapping from qualified variable names to `krrood.random_events.variable.Variable` objects referenced anywhere in the `Match` pattern or its `where` conditions. Seeds the map from `self._random_event_compiler.variables` and iterates over `self.statement._matches_with_variables_`, dispatching each non-`None` assignment through `_extract_variables_from_attribute_match` (which populates literal conditioning dicts, variable truncation events, and causal marker lists as side effects). Widely used cross-package in `coraplex/training_environments/training_environment.py` and `experiments/confidence_aware_eql/data_generation.py`.

**Contract (Docstring):** the `where` or `Match` statement.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary that maps variable names to random events variables that appear in

**Implementation Details:**
- Key calls: `result.update`, `self._extract_variables_from_attribute_match`, `self._random_event_compiler.variables.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 8, dynamic: 15, tests: 42)
- Overrides: `krrood.parametrization.parameterizer.ModelQueryParameters.variables`
- Cross-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:278 (MoveToReachTrainingEnvironment.setup_backend)`, `coraplex/src/coraplex/training_environments/training_environment.py:301 (MoveToReachTrainingEnvironment.setup_backend_from_path)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:59 (MassDistribution.generate_objects)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:62 (MassDistribution.generate_objects)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:176 (RelationalCircuitRegistry._ground_and_rename)`, `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:175 (RelationalCircuitRegistry._ground_and_rename)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:340 (UnderspecifiedParameters.__post_init__)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:459 (UnderspecifiedParameters.apply_krrood_variable_truncation)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:411 (ProbabilisticBackend.possible_causes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:503 (ProbabilisticBackend.adjustment_candidates)` (+2 more)
- Test references: `test/coraplex_test/test_plan/test_plan.py:112 (test_parameterization_of_pick_up)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:40 (test_underspecified_query_has_exactly_one_mass_variable)`, `test/krrood_test/test_eql/test_backends.py:90 (test_nested_action)`, `test/krrood_test/test_eql/test_backends.py:180 (test_probabilistic_backend_with_symbolic_expression)`, `test/krrood_test/test_eql/test_backends.py:188 (test_underspecified_parameters_with_partly_symbolic_expression)` (+37 more)

#### `UnderspecifiedParameters.queried_class`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L409-L413`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L409-L413) (5 LOC)

```python
@property
def queried_class(self) -> type
```

**Explanation:** Read-only property returning `self.statement._expression.selected_variable._type_`.

**Returns:** `type` — The class the match's selected variable is an instance of.

**Implementation Details:**
- Raises: `JointQueryAcrossClassesNotSupported` (If the query references attributes reached from more than one owner class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.parameterizer.ModelQueryParameters.queried_class`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:359 (ProbabilisticBackend.choose_adjustment_sets)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:403 (ProbabilisticBackend.possible_causes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:531 (ProbabilisticBackend.interventional_range)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:535 (ProbabilisticBackend.interventional_range)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:812 (ProbabilisticBackend.rank_causes)`

#### `UnderspecifiedParameters.resolve_conditioned_and_truncated_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L415-L443`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L415-L443) (29 LOC)

```python
def resolve_conditioned_and_truncated_model(self, *, model: ProbabilisticModel) -> ProbabilisticModel | None
```

**Explanation:** Applies all non-causal constraints of the `Match` statement to `model` in a fixed three-stage pipeline: first conditions on `self.conditioning_assignments_from_literal_values` via `model.conditional(...)`, then truncates on `self.truncation_assignments_from_where_conditions` if present, and finally applies symbolic variable domain truncations via `apply_krrood_variable_truncation`. Short-circuits and returns `None` if any stage yields an empty/impossible distribution, sharing the exact conditioning-and-truncation semantics between `Distribution._resolve_` and `ProbabilisticBackend._resolve_model_to_sample`.

**Contract (Docstring):** Apply this match's literal-value conditions, then its where-conditions, then
its krrood-variable-assignment truncations, to `model`, in that order -- the
same sequence
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend` already
applies to a non-causal match before sampling from it.

**Parameters:**
- `model`: `ProbabilisticModel` — The model to condition and truncate.

**Returns:** `ProbabilisticModel | None` — The resulting model, or `None` if any step leaves no solution.

**Implementation Details:**
- Key calls: `self.apply_krrood_variable_truncation`, `conditioned.truncated`, `model.conditional`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:293 (ProbabilisticBackend._resolve_model_to_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:208 (Distribution._resolve_)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:193 (test_model_sample_from_bindings_inverts_bindings_from_model_samples)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:263 (test_model_sample_from_bindings_derives_the_features_of_a_bound_domain_object)`

#### `UnderspecifiedParameters.apply_krrood_variable_truncation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L445-L462`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L445-L462) (18 LOC)

```python
def apply_krrood_variable_truncation(self, *, model: ProbabilisticModel) -> ProbabilisticModel | None
```

**Explanation:** Truncate `model` on this match's symbolic-variable-assignment constraints
(e.g. `z=variable(int, domain=[1, 2, 3])`), if any.

**Parameters:**
- `model`: `ProbabilisticModel` — The model to truncate.

**Returns:** `ProbabilisticModel | None` — `model` unchanged if there are no such constraints, the truncated model otherwise, or `None` if truncating leaves no solution.

**Implementation Details:**
- Key calls: `model.truncated`, `complete_event.intersection_with`, `complete_event.fill_missing_variables`, `self.variables.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:443 (UnderspecifiedParameters.resolve_conditioned_and_truncated_model)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:288 (ProbabilisticBackend._resolve_model_to_sample)`

#### `UnderspecifiedParameters._extract_variables_from_attribute_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L464-L495`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L464-L495) (32 LOC)

```python
def _extract_variables_from_attribute_match(self, *, attribute_match: AttributeMatch) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Dispatches an `AttributeMatch` from the match pattern to the appropriate extraction handler based on the runtime class of `attribute_match.assigned_variable`. Routes `Cause` to `_handle_cause_attribute_match`, `Confounder` to `_handle_confounder_attribute_match`, `Literal` to `_handle_literal_attribute_match`, and `(Variable, MappedVariable)` to `_handle_variable_attribute_match`, raising `AssignedValueHasNoRandomEventRepresentation` for any unsupported expression.

**Contract (Docstring):** Extract variables from an attribute match by dispatching to specific handlers.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match to extract variables from.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `AssignedValueHasNoRandomEventRepresentation`, `isinstance`, `self._handle_variable_attribute_match`, `self._handle_literal_attribute_match`, `self._handle_confounder_attribute_match`, `self._handle_cause_attribute_match`
- Raises: `AssignedValueHasNoRandomEventRepresentation` (If the attribute is assigned an expression none of the handlers covers.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:401 (UnderspecifiedParameters.variables)`

#### `UnderspecifiedParameters._handle_cause_attribute_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L497-L520`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L497-L520) (24 LOC)

```python
def _handle_cause_attribute_match(self, *, attribute_match: AttributeMatch) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Handle attribute matches assigned a
`krrood.entity_query_language.operators.causal.Cause` (`cause`) marker:
register the variable to search over, the same way a free `...` field would
be, and record it as a cause variable for
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend`'s
interventional search.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match with a `Cause` assigned value.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `self.search_cause_variables.append`, `variable_from_name_and_type`, `issubclass`, `InvalidEllipsis`, `self._resolve_search_variable_name_and_type`
- Raises: `InvalidEllipsis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:478 (UnderspecifiedParameters._extract_variables_from_attribute_match)`

#### `UnderspecifiedParameters._handle_confounder_attribute_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L522-L546`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L522-L546) (25 LOC)

```python
def _handle_confounder_attribute_match(self, *, attribute_match: AttributeMatch) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Processes an attribute assigned a `Confounder` marker by resolving its qualified variable name and Python type via `_resolve_search_variable_name_and_type` (supporting both direct fields and `AggregationStatistic` methods). Validates that the resolved type is a subclass of `compatible_types` (raising `InvalidEllipsis` otherwise), constructs the random-events variable with `variable_from_name_and_type`, appends it to `self.search_confounder_variables`, and returns `{name: confounder_variable}`.

**Contract (Docstring):** Handle attribute matches assigned a
`krrood.entity_query_language.operators.causal.Confounder`
(`confounder`) marker: register the variable to search over, the same way a
free `...` field would be, and record it as an adjustment variable for
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend`'s
interventional search.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match with a `Confounder` assigned value.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `self.search_confounder_variables.append`, `variable_from_name_and_type`, `issubclass`, `InvalidEllipsis`, `self._resolve_search_variable_name_and_type`
- Raises: `InvalidEllipsis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:481 (UnderspecifiedParameters._extract_variables_from_attribute_match)`

#### `UnderspecifiedParameters._resolve_search_variable_name_and_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L548-L587`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L548-L587) (40 LOC)

```python
def _resolve_search_variable_name_and_type(self, *, attribute_match: AttributeMatch) -> tuple[str, type | None]
```

**Explanation:** Determines the `(name, type)` pair for a `Cause` or `Confounder`-marked attribute match. If `assigned_variable._type_` resolves cleanly via `_process_attribute_match_type`, returns `(attribute_match.name_from_variable_access_path, type_)`; otherwise inspects `attribute_match.attribute._owner_class_` for an `AggregationStatistic` subclass via `get_aggregation_class` and formats the name as `{AggregationClass}.{attribute_name}()` with its return type from `get_method_return_type` so it matches the variable naming produced by relational circuit grounding.

**Contract (Docstring):** Resolve the qualified name and type a `cause`/`confounder`-marked attribute
match ranges over.

A marked keyword usually names a literal field, whose access path already
gives the right qualified name and whose type
`AttributeMatch.assigned_variable` already carries. One that instead
names an aggregation statistic (e.g. `chlorine_count` on a class whose
`krrood.parametrization.feature_extraction.aggregations.AggregationStatistic`
subclass declares it) has no field of its own on the owner class: its type
falls back to that statistic's own return annotation, and its name is built
the same way EQL's own `variable(AggregationClass).method()` attribute
access names it (`"{AggregationClass}.{method}()"`), matching how grounding
actually names that variable on the circuit -- the owner class's own dotted
access path does not.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match to resolve a name and type for.

**Returns:** `tuple[str, type | None]` — The resolved name, and the resolved type (`None` if neither a field nor a matching aggregation statistic exists).

**Implementation Details:**
- Key calls: `get_method_return_type`, `get_aggregation_class`, `self._process_attribute_match_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:511 (UnderspecifiedParameters._handle_cause_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:537 (UnderspecifiedParameters._handle_confounder_attribute_match)`

#### `UnderspecifiedParameters._handle_literal_attribute_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L589-L635`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L589-L635) (47 LOC)

```python
def _handle_literal_attribute_match(self, *, attribute_match: AttributeMatch) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Extracts variables and literal conditioning assignments from an `AttributeMatch` whose assigned value is a `Literal` (including `Ellipsis`). Checks type compatibility against `compatible_types` (raising `TypeError` for mismatched primitive attributes or `InvalidEllipsis` for `...` on non-primitive fields), leaves `Ellipsis` attributes as free unconditioned variables, records primitive literals directly in `self.conditioning_assignments_from_literal_values`, delegates `(list, tuple, set)` values to `_extract_variables_from_iterable_literal`, and decomposes complex domain objects via `_extract_variables_from_non_primitive_literal`.

**Contract (Docstring):** Handle attribute matches where the assigned value is a literal.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match with a literal assigned value.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `self._extract_variables_from_non_primitive_literal`, `isinstance`, `self._handle_compatible_type_literal`, `self._extract_variables_from_iterable_literal`, `variable_from_name_and_type`, `type`, `issubclass`, `InvalidEllipsis`, `TypeError`, `self._process_attribute_match_type`
- Raises: `InvalidEllipsis`; `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:486 (UnderspecifiedParameters._extract_variables_from_attribute_match)`

#### `UnderspecifiedParameters._handle_compatible_type_literal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L637-L666`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L637-L666) (30 LOC)

```python
def _handle_compatible_type_literal(self, *, name: str, value: Any, type_: type) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Creates a random-events variable for a primitive literal match and registers its value in `self.conditioning_assignments_from_literal_values`. Prefers the declared `type_` when it is a concrete subclass of `compatible_types` and falls back to `type(value)` otherwise, ensuring consistent variable typing across mixed literal/declared annotations.

**Contract (Docstring):** Handle a literal whose value or declared type is a primitive compatible type.

Picks `type_` when it is a concrete compatible type; falls back to
`type(value)` otherwise.

**Parameters:**
- `name`: `str` — The variable name derived from the attribute access path.
- `value`: `Any` — The literal value being matched.
- `type_`: `type` — The processed declared type of the attribute.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary containing the extracted variable.

**Implementation Details:**
- Key calls: `variable_from_name_and_type`, `isinstance`, `issubclass`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:629 (UnderspecifiedParameters._handle_literal_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:697 (UnderspecifiedParameters._extract_variables_from_iterable_literal)`

#### `UnderspecifiedParameters._extract_variables_from_iterable_literal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L668-L707`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L668-L707) (40 LOC)

```python
def _extract_variables_from_iterable_literal(self, *, name: str, value: list | tuple) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Decomposes a `list`, `tuple`, or `set` literal assigned to an attribute by enumerating non-`None` elements under indexed names `{name}[{index}]`. Raises `InvalidEllipsis` if an element is an `Ellipsis` with an incompatible type, delegates primitive elements to `_handle_compatible_type_literal`, and recursively extracts features from non-primitive elements via `_extract_variables_from_non_primitive_literal`.

**Contract (Docstring):** Extract variables from an iterable literal by processing each element with an
indexed name prefix (e.g. `walls[0].height`, `walls[1].start_point.x`).

Primitive elements become a single conditioning variable; non-primitive elements
are decomposed via
`krrood.parametrization.feature_extraction.feature_extractor.FeatureExtractor`.

**Parameters:**
- `name`: `str` — Base variable name derived from the attribute access path.
- `value`: `list | tuple` — The iterable assigned value.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `enumerate`, `self._process_attribute_match_type`, `type`, `isinstance`, `issubclass`, `InvalidEllipsis`, `result.update`, `self._handle_compatible_type_literal`, `self._extract_variables_from_non_primitive_literal`
- Raises: `InvalidEllipsis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:626 (UnderspecifiedParameters._handle_literal_attribute_match)`

#### `UnderspecifiedParameters._extract_variables_from_non_primitive_literal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L709-L739`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L709-L739) (31 LOC)

```python
def _extract_variables_from_non_primitive_literal(self, *, value: Any, name_prefix: str) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Flattens a complex (non-primitive) literal object into scalar conditioning variables by running `FeatureExtractor.from_instances(instances=[value])`. For each extracted feature, constructs a namespaced variable `{name_prefix}.{clean_name}`, evaluates the feature value on `value` via `apply_mapping_on_external_root` (casting to `feature._type_` when needed), and stores the assignment in `self.conditioning_assignments_from_literal_values`.

**Contract (Docstring):** Extract variables from a single non-primitive literal value.

Runs feature extraction on `value` and registers a conditioning assignment for
every discovered feature.

**Parameters:**
- `value`: `Any` — The non-primitive literal to decompose.
- `name_prefix`: `str` — Attribute access path used to namespace the feature names (e.g. `"obj"` yields `"obj.position.x"`).

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary mapping prefixed feature names to their variables.

**Implementation Details:**
- Key calls: `feature.get_clean_name_from_mapped_variable`, `variable_from_name_and_type`, `feature.apply_mapping_on_external_root`, `isinstance`, `feature._type_`, `FeatureExtractor.from_instances`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:633 (UnderspecifiedParameters._handle_literal_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:703 (UnderspecifiedParameters._extract_variables_from_iterable_literal)`

#### `UnderspecifiedParameters._handle_variable_attribute_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L741-L774`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L741-L774) (34 LOC)

```python
def _handle_variable_attribute_match(self, *, attribute_match: AttributeMatch) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Extracts random variables and truncation events when a match attribute is assigned an EQL `Variable` or `MappedVariable` expression. Returns cached variable mappings from `_symbolic_expression_event_cache` if already processed; otherwise materializes the expression's domain via `_domain_objects_of`, raises `EmptyVariableDomain` if empty, and branches to `_extract_variables_from_primitive_krrood_variable` for `compatible_types` or `_extract_variables_from_non_primitive_krrood_variable` for composite domain objects.

**Contract (Docstring):** Handle attribute matches where the assigned value is a KRROOD variable or an
expression derived from one.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match with a KRROOD variable, or an expression derived from one, assigned as its value.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `self._extract_variables_from_non_primitive_krrood_variable`, `issubclass`, `self._extract_variables_from_primitive_krrood_variable`, `EmptyVariableDomain`, `self._domain_objects_of`, `self._process_attribute_match_type`
- Raises: `EmptyVariableDomain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:489 (UnderspecifiedParameters._extract_variables_from_attribute_match)`

#### `UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L776-L807`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L776-L807) (32 LOC)

```python
def _extract_variables_from_primitive_krrood_variable(self, *, attribute_match: AttributeMatch, domain_objects: list[Any]) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Creates a single random-events variable for a primitive-typed EQL variable assignment and appends a disjunction-of-values `Event` to `self.truncation_assignments_from_krrood_variables`. For `EnumType` variables, builds one `SimpleEvent` containing a `Set.from_iterable(domain_objects)`; for numeric/primitive domains, builds one singleton `SimpleEvent` per object using `singleton(obj)` and combines them with `Event.from_simple_sets`.

**Contract (Docstring):** Extract variables from a KRROOD variable with a primitive type.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match.
- `domain_objects`: `list[Any]` — The objects in the variable's domain.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `self.truncation_assignments_from_krrood_variables.append`, `Event.from_simple_sets`, `isinstance`, `SimpleEvent.from_data`, `Set.from_iterable`, `singleton`, `variable_from_name_and_type`, `self._process_attribute_match_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:768 (UnderspecifiedParameters._handle_variable_attribute_match)`

#### `UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L809-L862`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L809-L862) (54 LOC)

```python
def _extract_variables_from_non_primitive_krrood_variable(self, *, attribute_match: AttributeMatch, domain_objects: list[Any]) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Encodes a finite domain of non-primitive objects into a joint truncation `Event` linking a `Symbolic` identifier variable (ranging over object hashes) with scalar feature variables discovered by `FeatureExtractor.from_instances(instances=domain_objects)`. Registers a `DomainObjectFeature` entry per feature and records every object's feature values keyed by object hash so `model_sample_from_bindings` can invert bindings back to model feature vectors, then constructs one `SimpleEvent` per domain object, appends the composite `Event` to `truncation_assignments_from_krrood_variables`, and caches the result in `_symbolic_expression_event_cache`.

**Contract (Docstring):** Extract variables from a KRROOD variable with a non-primitive type.

**Parameters:**
- `attribute_match`: `AttributeMatch` — The attribute match.
- `domain_objects`: `list[Any]` — The objects in the variable's domain.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary of extracted variables.

**Implementation Details:**
- Key calls: `self.truncation_assignments_from_krrood_variables.append`, `Event.from_simple_sets`, `zip`, `extractor.apply_mapping`, `feature.get_clean_name_from_mapped_variable`, `simple_events.append`, `SimpleEvent.from_data`, `krrood.random_events.variable.Symbolic`, `Set.from_iterable`, `variable_from_name_and_type` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:772 (UnderspecifiedParameters._handle_variable_attribute_match)`

#### `UnderspecifiedParameters._attribute_matches_by_name`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L865-L876`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L865-L876) (12 LOC)

```python
@cached_property
def _attribute_matches_by_name(self) -> dict[str, list[AttributeMatch]]
```

**Explanation:** Cached property returning `attribute_matches_by_name`.

**Returns:** `dict[str, list[AttributeMatch]]` — The attribute matches of the statement's pattern that assign a variable, keyed by the name of the random events variable they correspond to.

**Implementation Details:**
- Key calls: `attribute_matches_by_name.setdefault(attribute_match.name_from_variable_access_path, []).append`, `attribute_matches_by_name.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:888 (UnderspecifiedParameters._attribute_match_of)`

#### `UnderspecifiedParameters._attribute_match_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L878-L896`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L878-L896) (19 LOC)

```python
def _attribute_match_of(self, *, variable_: krrood.random_events.variable.Variable) -> AttributeMatch | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_`: `krrood.random_events.variable.Variable` — A variable of a probabilistic model.

**Returns:** `AttributeMatch | None` — The attribute match of the statement that has the name of the variable, or `None` if there is none.

**Implementation Details:**
- Key calls: `len`, `AmbiguousVariableName`, `self._attribute_matches_by_name.get`
- Raises: `AmbiguousVariableName` (If several attributes of the statement have the name of the variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:938 (UnderspecifiedParameters._sample_columns_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1013 (UnderspecifiedParameters._model_sample_value)`

#### `UnderspecifiedParameters.bindings_from_model_samples`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L898-L923`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L898-L923) (26 LOC)

```python
def bindings_from_model_samples(self, *, variables: Iterable[krrood.random_events.variable.Variable], samples: np.ndarray) -> Iterator[Bindings]
```

**Explanation:** Converts a 2D NumPy array of `samples` drawn from a probabilistic model (whose columns align with `variables`) into an iterator of EQL `Bindings` dictionaries keyed by each assigned pattern variable's `_id_`. Precomputes column decoders once via `_sample_columns_of`, then yields one binding dict per sample row using `column.value_in(sample=sample)` so `ProbabilisticBackend.sample_bindings` can construct domain instances.

**Contract (Docstring):** Bind the statement's pattern variables to every sample of a probabilistic model.

**Parameters:**
- `variables`: `Iterable[krrood.random_events.variable.Variable]` — The variables of the model, in the order of the columns of the samples.
- `samples`: `np.ndarray` — Samples of the model.

**Returns:** `Iterator[Bindings]` — The value of every sampled variable of the pattern, keyed by the identifier of the variable assigned to its attribute, one row per sample in the order of the samples.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `column.value_in`, `self._sample_columns_of`
- Raises: `AmbiguousVariableName` (If several attributes of the statement have the name of a variable.); `DomainElementsIndistinguishableInSamples` (If two elements of the domain of a symbolic variable have hashes that a sample cannot tell apart.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:221 (ProbabilisticBackend.sample_bindings)`
- Test references: `test/krrood_test/test_eql/test_probabilistic_queries/test_answer_construction.py:153 (test_a_variable_named_like_several_attributes_is_refused)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:197 (test_model_sample_from_bindings_inverts_bindings_from_model_samples)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:281 (test_model_sample_from_bindings_derives_the_features_of_a_bound_domain_object)`

#### `UnderspecifiedParameters._sample_columns_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L925-L953`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L925-L953) (29 LOC)

```python
def _sample_columns_of(self, *, variables: Iterable[krrood.random_events.variable.Variable]) -> list[SampleColumn]
```

**Explanation:** Matches each `(index, variable_)` in a model's variable ordering to its corresponding `AttributeMatch` via `_attribute_match_of`, skipping model variables that do not bind a pattern attribute (and raising `AmbiguousVariableName` on collisions). Builds a `SampleColumn` for each matched variable, attaching its symbolic decode table from `_values_by_sample_value` and flagging `Integer` variables so floats are cast back to Python `int`.

**Parameters:**
- `variables`: `Iterable[krrood.random_events.variable.Variable]` — The variables of a model, in the order of the columns of its samples.

**Returns:** `list[SampleColumn]` — How every column that belongs to an attribute of the statement binds the variable assigned to that attribute.

**Implementation Details:**
- Key calls: `enumerate`, `self._attribute_match_of`, `columns.append`, `SampleColumn`, `self._values_by_sample_value`, `isinstance`
- Raises: `AmbiguousVariableName` (If several attributes of the statement have the name of a variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:918 (UnderspecifiedParameters.bindings_from_model_samples)`

#### `UnderspecifiedParameters._domain_objects_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L955-L963`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L955-L963) (9 LOC)

```python
def _domain_objects_of(self, *, assigned_value: SymbolicExpression) -> list[Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assigned_value`: `SymbolicExpression` — An expression assigned to an attribute of the match.

**Returns:** `list[Any]` — The values `assigned_value` evaluates to, the same objects on every call.

**Implementation Details:**
- Key calls: `assigned_value.tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:760 (UnderspecifiedParameters._handle_variable_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1135 (UnderspecifiedParameters._values_by_sample_value)`

#### `UnderspecifiedParameters.model_sample_from_bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L965-L996`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L965-L996) (32 LOC)

```python
def model_sample_from_bindings(self, *, variables: Iterable[krrood.random_events.variable.Variable], bindings: Bindings) -> np.ndarray
```

**Explanation:** Inverse of `bindings_from_model_samples`: encodes an EQL `Bindings` dictionary into a `(1, len(variables))` float `np.ndarray` suitable for `model.log_likelihood`. Evaluates `_model_sample_value` for each variable in `variables` order, propagating `ModelVariableNotBound` or `ValueOutsideVariableDomain` if any required variable cannot be resolved or falls outside its domain.

**Contract (Docstring):** Translate bindings of the statement's pattern variables into a sample of a
probabilistic model, the inverse of `bindings_from_model_samples`.

A variable the statement states a literal value for takes that value, and a
feature of an object the bindings give a pattern variable takes that object's
value of the feature.

**Parameters:**
- `variables`: `Iterable[krrood.random_events.variable.Variable]` — The variables of a probabilistic model.
- `bindings`: `Bindings` — The values of the pattern's variables, keyed by the identifier of the variable assigned to each attribute.

**Returns:** `np.ndarray` — A sample holding a single row over the variables.

**Implementation Details:**
- Key calls: `np.array`, `self._model_sample_value`
- Raises: `ModelVariableNotBound` (If neither the bindings nor the literal values give a variable a value.); `ValueOutsideVariableDomain` (If a value the bindings give is outside the domain of a variable of the model.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:251 (ProbabilisticBackend.compute_log_likelihood)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:201 (test_model_sample_from_bindings_inverts_bindings_from_model_samples)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:213 (test_model_sample_from_bindings_rejects_an_unbound_model_variable)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:267 (test_model_sample_from_bindings_derives_the_features_of_a_bound_domain_object)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:298 (test_model_sample_from_bindings_refuses_an_object_outside_the_domain)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:313 (test_model_sample_from_bindings_refuses_a_feature_of_an_object_outside_the_domain)` (+1 more)

#### `UnderspecifiedParameters._model_sample_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L998-L1040`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L998-L1040) (43 LOC)

```python
def _model_sample_value(self, *, variable_: krrood.random_events.variable.Variable, bindings: Bindings) -> Any
```

**Explanation:** Resolves the numeric/encoded sample value for a single model `variable_` given EQL `bindings`. Checks three sources in priority order: (1) a direct `AttributeMatch` whose `assigned_variable._id_` is in `bindings`, (2) a `DomainObjectFeature` registered for a non-primitive domain variable whose bound object supplies the feature value via `value_of`, and (3) a fixed literal in `conditioning_assignments_from_literal_values`; raises `ModelVariableNotBound` if none provide a value.

**Parameters:**
- `variable_`: `krrood.random_events.variable.Variable` — A variable of a probabilistic model.
- `bindings`: `Bindings` — The values of the pattern's variables, keyed by the identifier of the variable assigned to each attribute.

**Returns:** `Any` — The value of the variable in a model sample.

**Implementation Details:**
- Key calls: `ModelVariableNotBound`, `self._value_to_model_sample`, `domain_object_feature.value_of`, `self._domain_object_features.get`, `self._attribute_match_of`
- Raises: `AmbiguousVariableName` (If several attributes of the statement have the name of the variable.); `ModelVariableNotBound` (If neither the bindings nor the literal values give the variable a value.); `ValueOutsideVariableDomain` (If a value the bindings give is outside the domain of the variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:991 (UnderspecifiedParameters.model_sample_from_bindings)`

#### `UnderspecifiedParameters._is_assigned_a_domain_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1043-L1051`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1043-L1051) (9 LOC)

```python
@staticmethod
def _is_assigned_a_domain_variable(*, attribute_match: AttributeMatch) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute_match`: `AttributeMatch` — An attribute match of the statement.

**Returns:** `bool` — Whether the attribute is assigned a variable ranging over a domain of objects, whose values a model samples as keys of that domain.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1073 (UnderspecifiedParameters._value_to_model_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1132 (UnderspecifiedParameters._values_by_sample_value)`

#### `UnderspecifiedParameters._value_to_model_sample`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1054-L1095`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1054-L1095) (42 LOC)

```python
@classmethod
def _value_to_model_sample(cls, *, variable_: krrood.random_events.variable.Variable, value: Any, attribute_match: AttributeMatch | None=None) -> Any
```

**Explanation:** Inverse of `SampleColumn.value_in`: converts a single Python attribute `value` into the numeric representation expected in a probabilistic model sample array. For attributes bound to domain-object variables, matches `hash(value)` against `variable_.domain.hash_map` keys; for other non-numeric (`Symbolic`) variables, finds the matching `SetElement`'s hash in `variable_.domain` (delegating uniqueness/existence checks to `_single_sample_value`, which raises `ValueOutsideVariableDomain` if absent); for numeric variables, returns `value` directly.

**Contract (Docstring):** The inverse of `SampleColumn.value_in`.

**Parameters:**
- `variable_`: `krrood.random_events.variable.Variable` — A variable of a probabilistic model.
- `value`: `Any` — A value of the attribute the variable corresponds to.
- `attribute_match`: `AttributeMatch | None` = `None` — The attribute match the variable corresponds to, if the statement has one.

**Returns:** `Any` — The value the model samples for the variable to stand for the given value.

**Implementation Details:**
- Key calls: `cls._single_sample_value`, `hash`, `cls._is_assigned_a_domain_variable`, `variable_.domain.hash_map.items`
- Raises: `ValueOutsideVariableDomain` (If the value is outside the domain of a symbolic variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1018 (UnderspecifiedParameters._model_sample_value)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1031 (UnderspecifiedParameters._model_sample_value)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1036 (UnderspecifiedParameters._model_sample_value)`

#### `UnderspecifiedParameters._single_sample_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1098-L1115`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1098-L1115) (18 LOC)

```python
@staticmethod
def _single_sample_value(*, variable_: krrood.random_events.variable.Variable, value: Any, sample_values: list[Any]) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_`: `krrood.random_events.variable.Variable` — A symbolic variable of a model.
- `value`: `Any` — A value of the attribute the variable corresponds to.
- `sample_values`: `list[Any]` — The values a sample of the variable holds for the value.

**Returns:** `Any` — The one value a sample of the variable holds for the value.

**Implementation Details:**
- Key calls: `ValueOutsideVariableDomain`
- Raises: `ValueOutsideVariableDomain` (If a sample of the variable holds no value for the value, as it is outside the variable's domain.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1076 (UnderspecifiedParameters._value_to_model_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1086 (UnderspecifiedParameters._value_to_model_sample)`

#### `UnderspecifiedParameters._values_by_sample_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1117-L1155`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1117-L1155) (39 LOC)

```python
def _values_by_sample_value(self, *, variable_: krrood.random_events.variable.Variable, attribute_match: AttributeMatch) -> dict[float, Hashable] | None
```

**Explanation:** Builds the reverse lookup table mapping float-encoded sample values back to Python objects or enum members for a single model column, returning `None` for numeric variables whose raw sample values are already native numbers. For domain-object variables, maps `variable_.domain.hash_map` entries back to the cached objects from `_domain_objects_of`; for other symbolic variables, maps `hash(domain_value)` to `domain_value.element`, passing both through `_by_sample_value` to detect float64 precision collisions (`> 2**53`) and raise `DomainElementsIndistinguishableInSamples`.

**Parameters:**
- `variable_`: `krrood.random_events.variable.Variable` — A variable of a model.
- `attribute_match`: `AttributeMatch` — The attribute the variable belongs to.

**Returns:** `dict[float, Hashable] | None` — The value of the attribute for every value a sample of a symbolic variable can have, or `None` for a numeric variable, whose samples are the values themselves.

**Implementation Details:**
- Key calls: `self._by_sample_value`, `hash`, `self._is_assigned_a_domain_variable`, `self._domain_objects_of`, `variable_.domain.hash_map.items`
- Raises: `DomainElementsIndistinguishableInSamples` (If two elements of the domain of a symbolic variable have hashes that a sample cannot tell apart.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:945 (UnderspecifiedParameters._sample_columns_of)`

#### `UnderspecifiedParameters._by_sample_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1158-L1180`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1158-L1180) (23 LOC)

```python
@staticmethod
def _by_sample_value(*, variable_: krrood.random_events.variable.Variable, values_by_hash: dict[int, Hashable]) -> dict[float, Hashable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_`: `krrood.random_events.variable.Variable` — A symbolic variable of a model.
- `values_by_hash`: `dict[int, Hashable]` — The value of the attribute for the hash of every element of the domain of the variable.

**Returns:** `dict[float, Hashable]` — The value of the attribute for every hash as a sample holds it, which is a float and rounds hashes larger than `2**53`.

**Implementation Details:**
- Key calls: `values_by_hash.items`, `float`, `DomainElementsIndistinguishableInSamples`
- Raises: `DomainElementsIndistinguishableInSamples` (If two hashes round to the same float.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1139 (UnderspecifiedParameters._values_by_sample_value)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1148 (UnderspecifiedParameters._values_by_sample_value)`

#### `UnderspecifiedParameters._process_attribute_match_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1183-L1195`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1183-L1195) (13 LOC)

```python
@staticmethod
def _process_attribute_match_type(*, type_)
```

**Explanation:** Process the type of an attribute matches assigned variable such that there are
no unions.

**Parameters:**
- `type_` — The type to process

**Returns:** The processed type.

**Implementation Details:**
- Key calls: `isinstance`, `get_args`, `most_appropriate_variable_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:571 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:601 (UnderspecifiedParameters._handle_literal_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:688 (UnderspecifiedParameters._extract_variables_from_iterable_literal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:752 (UnderspecifiedParameters._handle_variable_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:787 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)`

### Class `SelectedAttributesParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1199-L1238`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1199-L1238) | **Bases:** `ModelQueryParameters` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A class that extracts all necessary information from a bare selection of attributes
and binds it together.

This serves the same role as `UnderspecifiedParameters` does for
`krrood.entity_query_language.query.match.Match` -- glue between
`ProbabilisticModel` and EQL -- but for constructs that select attributes directly
rather than a structural match, since there are no where conditions, literal
assignments or cause/confounder markers to extract. Used to resolve a bare
`average(...)` selection under
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attributes` | `tuple[Attribute, ...]` | *(required)* | The attributes to extract information from. |

#### `SelectedAttributesParameters.queried_class`

- **Kind:** `cached_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1219-L1225`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1219-L1225) (7 LOC)

```python
@cached_property
def queried_class(self) -> type
```

**Explanation:** Cached property returning `self._single_owner_class(attributes=self.attributes)`.

**Returns:** `type` — The single class every selected attribute is reached from.

**Implementation Details:**
- Key calls: `self._single_owner_class`
- Raises: `JointQueryAcrossClassesNotSupported` (If the selected attributes are reached from more than one owner class.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.parameterizer.ModelQueryParameters.queried_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.parameterizer.ModelQueryParameters.queried_class`

#### `SelectedAttributesParameters.variables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1228-L1238`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1228-L1238) (11 LOC)

```python
@cached_property
def variables(self) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Cached property returning `{attribute._name_: variable_from_name_and_type(attribute._name_, attribute._type_) for attribute in self.attributes}`.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary that maps variable names to random events variables for the selected attributes.

**Implementation Details:**
- Key calls: `variable_from_name_and_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 0)
- Overrides: `krrood.parametrization.parameterizer.ModelQueryParameters.variables`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:184 (ProbabilisticBackend._resolve_average)`

### Class `ConditionParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1242-L1281`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1242-L1281) | **Bases:** `ModelQueryParameters` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

The variables and event of a condition given to
`krrood.parametrization.probabilistic_queries.Probability`, translated as
a match's `where` conditions are, by
`krrood.parametrization.random_events_translator.WhereExpressionToRandomEventTranslator`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `ConditionType` | *(required)* | The condition to extract information from. |

#### `ConditionParameters._translator`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1256-L1257`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1256-L1257) (2 LOC)

```python
@cached_property
def _translator(self) -> WhereExpressionToRandomEventTranslator
```

**Explanation:** Cached internal property on `ConditionParameters` that instantiates and caches a `WhereExpressionToRandomEventTranslator` rooted at `self.condition`. Shared by `ConditionParameters.event`, `variables`, and `queried_class` so the condition AST is traversed and compiled only once.

**Returns:** `WhereExpressionToRandomEventTranslator`

**Implementation Details:**
- Key calls: `WhereExpressionToRandomEventTranslator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1264 (ConditionParameters.event)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1272 (ConditionParameters.variables)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1281 (ConditionParameters.queried_class)`

#### `ConditionParameters.event`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1260-L1264`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1260-L1264) (5 LOC)

```python
@cached_property
def event(self) -> Event
```

**Explanation:** Cached property returning `self._translator.translate()`.

**Returns:** `Event` — The random event the condition translates to.

**Implementation Details:**
- Key calls: `self._translator.translate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:149 (Probability._resolve_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:154 (Probability._resolve_)`

#### `ConditionParameters.variables`

- **Kind:** `cached_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1267-L1272`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1267-L1272) (6 LOC)

```python
@cached_property
def variables(self) -> dict[str, krrood.random_events.variable.Variable]
```

**Explanation:** Cached property returning `{v.name: v for v in self._translator.variables.values()}`.

**Returns:** `dict[str, krrood.random_events.variable.Variable]` — A dictionary that maps variable names to random events variables that appear in the condition.

**Implementation Details:**
- Key calls: `self._translator.variables.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.parameterizer.ModelQueryParameters.variables) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.parametrization.parameterizer.ModelQueryParameters.variables`
- Test references: `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:103 (test_a_query_on_a_domain_attribute_reads_the_variable_learned_for_it)`, `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:120 (test_probability_of_a_domain_attribute_is_answered_by_the_learned_model)`

#### `ConditionParameters.queried_class`

- **Kind:** `cached_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:L1275-L1281`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py#L1275-L1281) (7 LOC)

```python
@cached_property
def queried_class(self) -> type
```

**Explanation:** Cached property returning `self._single_owner_class(attributes=self._translator.variables.keys())`.

**Returns:** `type` — The single class every variable in the condition is reached from.

**Implementation Details:**
- Key calls: `self._single_owner_class`, `self._translator.variables.keys`
- Raises: `JointQueryAcrossClassesNotSupported` (If the condition constrains attributes reached from more than one owner class.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.parameterizer.ModelQueryParameters.queried_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.parameterizer.ModelQueryParameters.queried_class`
