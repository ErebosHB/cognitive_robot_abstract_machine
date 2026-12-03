[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.relational_checks`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py) (461 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 5 classes, 0 top-level functions, 14 total functions/methods (13 active, 1 test-only, 0 unreferenced)

## Overview

Implements `ExampleToPartCheck` along with `DiscretizedPartTables`, `ConditioningAttributes`, `PartAttributeAdjacency`, and `ExampleToPartDependence` to empirically test the relational circuit assumption that instance attributes influence part attributes only through aggregation statistics. Uses permutation-based conditional dependence checks over discretized instance and part tables to detect direct example-to-part dependencies.

> **Module docstring:** Checking, on the training data, the assumption a relational circuit makes about its
causal structure: an instance's attributes reach its parts' attributes only through the
aggregation statistics.

## Contents

- **Classes:** [`ExampleToPartDependence`](#class-exampletopartdependence) (0 methods), [`DiscretizedPartTables`](#class-discretizedparttables) (4 methods), [`ConditioningAttributes`](#class-conditioningattributes) (0 methods), [`PartAttributeAdjacency`](#class-partattributeadjacency) (2 methods), [`ExampleToPartCheck`](#class-exampletopartcheck) (8 methods)

## Classes

### Class `ExampleToPartDependence`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L30-L57`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L30-L57) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 6 prod, 5 test

An instance attribute that the data says depends on a part attribute even given the
aggregation statistics. A part is one of the objects an instance holds in a
one-to-many attribute, such as one of the objects of a room.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `example_attribute` | `str` | *(required)* | The name of the instance attribute. |
| `part_attribute` | `str` | *(required)* | The name of the part attribute, as its part's table names it. |
| `part_collection` | `str` | *(required)* | The name of the instance's one-to-many attribute that holds the parts, such as `objects`. |
| `probability` | `float` | *(required)* | The probability, were the attributes independent given the statistics, of a dependence at least as strong as the one observed, estimated by permutation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DiscretizedPartTables`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L64-L142`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L64-L142) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

The instance table and one part's table of a relational circuit, cut into levels.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `example_levels` | `pd.DataFrame` | *(required)* | One row of levels per instance, over its attributes and the part's aggregation statistics. |
| `part_levels` | `pd.DataFrame` | *(required)* | One row of levels per part, over the part's own attributes. |
| `example_positions` | `npt.NDArray[np.integer]` | *(required)* | Per part row, the position of its instance among the instances. |
| `aggregation_names` | `list[str]` | *(required)* | The names of the part's aggregation statistics. |

#### `DiscretizedPartTables.varying_example_attributes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L91-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L91-L101) (11 LOC)

```python
@property
def varying_example_attributes(self) -> list[str]
```

**Explanation:** Read-only property returning `[column for column in self.example_levels.columns if column not in self.aggregation_names and self.example_levels[column].nunique() > 1]`.

**Returns:** `list[str]` — The instance attributes, other than the aggregation statistics, that take more than one level.

**Implementation Details:**
- Key calls: `self.example_levels[column].nunique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:267 (ExampleToPartCheck.dependences_of_part)`

#### `DiscretizedPartTables.varying_part_attributes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L104-L112`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L104-L112) (9 LOC)

```python
@property
def varying_part_attributes(self) -> list[str]
```

**Explanation:** Read-only property returning `[column for column in self.part_levels.columns if self.part_levels[column].nunique() > 1]`.

**Returns:** `list[str]` — The part attributes that take more than one level.

**Implementation Details:**
- Key calls: `self.part_levels[column].nunique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:268 (ExampleToPartCheck.dependences_of_part)`

#### `DiscretizedPartTables.group_of_each_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L114-L126`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L114-L126) (13 LOC)

```python
def group_of_each_instance(self, example_attributes: list[str]) -> npt.NDArray[np.integer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `example_attributes`: `list[str]` — Names of instance columns.

**Returns:** `npt.NDArray[np.integer]` — One integer per instance, the same for instances whose levels agree on those columns.

**Implementation Details:**
- Key calls: `pd.factorize`, `pd.MultiIndex.from_frame`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:392 (ExampleToPartCheck.permutation_probability)`

#### `DiscretizedPartTables.group_of_each_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L128-L142`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L128-L142) (15 LOC)

```python
def group_of_each_part(self, instance_groups: npt.NDArray[np.integer], part_attributes: list[str]) -> npt.NDArray[np.integer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance_groups`: `npt.NDArray[np.integer]` — One group per instance.
- `part_attributes`: `list[str]` — Names of part columns.

**Returns:** `npt.NDArray[np.integer]` — One integer per part, the same for parts whose instances share a group and whose levels agree on those columns.

**Implementation Details:**
- Key calls: `pd.factorize`, `pd.MultiIndex.from_arrays`, `self.part_levels[column].to_numpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:395 (ExampleToPartCheck.permutation_probability)`

### Class `ConditioningAttributes`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L146-L159`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L146-L159) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

The attributes a test conditions on besides the aggregation statistics.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `example_attributes` | `list[str]` | `field(default_factory=list)` | The names of the instance attributes. |
| `part_attributes` | `list[str]` | `field(default_factory=list)` | The names of the part attributes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartAttributeAdjacency`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L163-L199`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L163-L199) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 5 test

Which attributes of a part the part's own causal graph joins to each other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `adjacent_attributes` | `dict[str, set[str]]` | `field(default_factory=dict)` | Per part attribute, the part attributes an edge joins it to, by the names the part's training table gives them. |

#### `PartAttributeAdjacency.from_part_edges`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L175-L192`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L175-L192) (18 LOC)

```python
@classmethod
def from_part_edges(cls, part_edges: list[GraphEdge], part_node_of_column: dict[str, GraphNode]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part_edges`: `list[GraphEdge]` — The edges learned from a part's table.
- `part_node_of_column`: `dict[str, GraphNode]` — The template nodes of the part's attributes, by column.

**Returns:** `Self` — The adjacency of the part attributes those edges join.

**Implementation Details:**
- Key calls: `cls`, `dict`, `adjacent_attributes[column_of[edge.first]].add`, `adjacent_attributes[column_of[edge.second]].add`, `defaultdict`, `part_node_of_column.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:999 (RelationalCausalStructureLearner.learn_example_to_part_edges)`

#### `PartAttributeAdjacency.adjacent_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L194-L199`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L194-L199) (6 LOC)

```python
def adjacent_to(self, part_attribute: str) -> set[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part_attribute`: `str` — The name of a part attribute.

**Returns:** `set[str]` — The part attributes an edge joins it to.

**Implementation Details:**
- Key calls: `self.adjacent_attributes.get`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:315 (ExampleToPartCheck.dependences_given_another_attribute)`

### Class `ExampleToPartCheck`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L206-L461`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L206-L461) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 11 test

Tests every instance attribute against every part attribute given the aggregation
statistics, with a likelihood-ratio statistic (G²) whose null distribution comes from
permuting the instance attribute among the instances with the same aggregation
statistics.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `significance_level` | `float` | `0.05` | The level below which a `ExampleToPartDependence.probability` rejects independence. |
| `permutation_count` | `int` | `199` | How many permutations the null distribution is drawn from. |
| `discretizer` | `Discretizer` | `field(default_factory=Discretizer)` | How the columns are cut into levels. |
| `random_seed` | `int` | `0` | Seed of the permutations. |

#### `ExampleToPartCheck.dependences`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L235-L249`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L235-L249) (15 LOC)

```python
def dependences(self, tables: RelationalTrainingTables) -> list[ExampleToPartDependence]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tables`: `RelationalTrainingTables` — The tables a relational circuit is fitted on.

**Returns:** `list[ExampleToPartDependence]` — The dependences between an instance attribute and a part attribute, given the aggregation statistics, in every part's table.

**Implementation Details:**
- Key calls: `tables.part_tables.items`, `self.dependences_of_part`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_relational_checks.py:92 (test_attribute_driving_parts_directly_is_a_dependence)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_relational_checks.py:109 (test_attribute_independent_of_parts_is_no_dependence)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_relational_checks.py:122 (test_noisy_copies_depend_on_the_parts_before_conditioning)`

#### `ExampleToPartCheck.dependences_of_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L251-L279`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L251-L279) (29 LOC)

```python
def dependences_of_part(self, example_rows: pd.DataFrame, part_collection: str, table: PartTrainingTable) -> list[ExampleToPartDependence]
```

**Explanation:** Tests every pair of varying instance attribute and varying part attribute in a part collection for residual dependence conditional on the part's aggregation statistics. It discretizes `example_rows` and `table` via `self.discretized`, seeds a NumPy RNG with `self.random_seed`, runs `permutation_probability` with empty extra conditioning, and collects an `ExampleToPartDependence` whenever the p-value falls strictly below `self.significance_level`.

**Parameters:**
- `example_rows`: `pd.DataFrame` — One row per instance.
- `part_collection`: `str` — The name of the instance's attribute that holds the parts.
- `table`: `PartTrainingTable` — The part's training table.

**Returns:** `list[ExampleToPartDependence]` — The dependences between an instance attribute and one of the part's attributes, given the part's aggregation statistics.

**Implementation Details:**
- Key calls: `ExampleToPartDependence`, `self.permutation_probability`, `ConditioningAttributes`, `np.random.default_rng`, `self.discretized`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:246 (ExampleToPartCheck.dependences)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:297 (ExampleToPartCheck.dependences_given_another_attribute)`

#### `ExampleToPartCheck.dependences_given_another_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L281-L321`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L281-L321) (41 LOC)

```python
def dependences_given_another_attribute(self, example_rows: pd.DataFrame, part_collection: str, table: PartTrainingTable, adjacency: PartAttributeAdjacency) -> list[ExampleToPartDependence]
```

**Explanation:** Prunes indirect example-to-part dependencies discovered by `dependences_of_part` by re-testing each pair while conditioning on single mediating attributes suggested by `other_paths`. For every candidate dependence it computes the maximum permutation p-value across the baseline test and all candidate mediating paths (using `adjacency.adjacent_to` on the part graph), retaining only dependencies whose worst-case p-value stays below `self.significance_level`.

**Parameters:**
- `example_rows`: `pd.DataFrame` — One row per instance.
- `part_collection`: `str` — The name of the instance's attribute that holds the parts.
- `table`: `PartTrainingTable` — The part's training table.
- `adjacency`: `PartAttributeAdjacency` — Which part attributes the part's own graph joins.

**Returns:** `list[ExampleToPartDependence]` — The dependences of `dependences_of_part` that remain given any one other attribute the instance attribute could reach the part attribute through, each with the largest probability it was tested with.

**Implementation Details:**
- Key calls: `max`, `self.permutation_probability`, `self.other_paths`, `adjacency.adjacent_to`, `remaining.append`, `replace`, `np.random.default_rng`, `self.discretized`, `self.dependences_of_part`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:995 (RelationalCausalStructureLearner.learn_example_to_part_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_relational_checks.py:134 (test_copy_of_the_driving_attribute_is_dropped_given_it)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_relational_checks.py:147 (test_part_attribute_reached_through_an_adjacent_one_is_dropped_given_it)`

#### `ExampleToPartCheck.other_paths`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L324-L348`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L324-L348) (25 LOC)

```python
@staticmethod
def other_paths(dependence: ExampleToPartDependence, dependences: list[ExampleToPartDependence], adjacent_part_attributes: set[str]) -> list[ConditioningAttributes]
```

**Explanation:** Constructs candidate single-attribute `ConditioningAttributes` through which a detected `dependence` between an instance attribute and a part attribute might be mediated. It yields one conditioning per other instance attribute that also depends on the same `part_attribute`, plus one per adjacent part attribute (`adjacent_part_attributes`) that the same `example_attribute` also depends on.

**Parameters:**
- `dependence`: `ExampleToPartDependence` — A dependence between an instance and a part attribute.
- `dependences`: `list[ExampleToPartDependence]` — Every dependence found in the part's table.
- `adjacent_part_attributes`: `set[str]` — The part attributes the part's own graph joins the dependence's part attribute to.

**Returns:** `list[ConditioningAttributes]` — One conditioning per attribute the dependence could run through: another instance attribute that also depends on the part attribute, or an adjacent part attribute the instance attribute also depends on.

**Implementation Details:**
- Key calls: `ConditioningAttributes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:312 (ExampleToPartCheck.dependences_given_another_attribute)`

#### `ExampleToPartCheck.discretized`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L350-L372`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L350-L372) (23 LOC)

```python
def discretized(self, example_rows: pd.DataFrame, table: PartTrainingTable) -> DiscretizedPartTables
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `example_rows`: `pd.DataFrame` — One row per instance.
- `table`: `PartTrainingTable` — One part's training table.

**Returns:** `DiscretizedPartTables` — Both tables cut into levels by `discretizer`.

**Implementation Details:**
- Key calls: `DiscretizedPartTables`, `self.discretizer.fit_transform`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:261 (ExampleToPartCheck.dependences_of_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:298 (ExampleToPartCheck.dependences_given_another_attribute)`

#### `ExampleToPartCheck.permutation_probability`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L374-L415`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L374-L415) (42 LOC)

```python
def permutation_probability(self, tables: DiscretizedPartTables, example_attribute: str, part_attribute: str, conditioning: ConditioningAttributes, random_state: np.random.Generator) -> float
```

**Explanation:** Computes a permutation-based conditional independence p-value between `example_attribute` and `part_attribute` given aggregation statistics plus `conditioning`. It groups instances by `(aggregation_names + conditioning.example_attributes)` and parts by `(instance_groups, conditioning.part_attributes)`, evaluates the observed `likelihood_ratio_statistic` ($G^2$), repeats `self.permutation_count` within-group shuffles of the instance attribute via `permuted_within_groups`, and returns the smoothed tail share `(1 + exceeding) / (1 + self.permutation_count)`.

**Parameters:**
- `tables`: `DiscretizedPartTables` — The discretized tables.
- `example_attribute`: `str` — The name of the instance attribute.
- `part_attribute`: `str` — The name of the part attribute.
- `conditioning`: `ConditioningAttributes` — The attributes conditioned on besides the aggregation statistics.
- `random_state`: `np.random.Generator` — Source of the permutations.

**Returns:** `float` — The share of permutations of the instance attribute, counting the observed levels as one, whose G² statistic is at least the observed one.

**Implementation Details:**
- Key calls: `sum`, `self.likelihood_ratio_statistic`, `self.permuted_within_groups`, `range`, `tables.part_levels[part_attribute].to_numpy`, `tables.example_levels[example_attribute].to_numpy`, `tables.group_of_each_part`, `tables.group_of_each_instance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:270 (ExampleToPartCheck.dependences_of_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:305 (ExampleToPartCheck.dependences_given_another_attribute)`

#### `ExampleToPartCheck.permuted_within_groups`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L418-L433`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L418-L433) (16 LOC)

```python
@staticmethod
def permuted_within_groups(values: npt.NDArray[np.integer], groups: npt.NDArray[np.integer], random_state: np.random.Generator) -> npt.NDArray[np.integer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `npt.NDArray[np.integer]` — One value per instance.
- `groups`: `npt.NDArray[np.integer]` — Per instance, the group of instances it is permuted among.
- `random_state`: `np.random.Generator` — Source of randomness.

**Returns:** `npt.NDArray[np.integer]` — The values shuffled among the instances of each group.

**Implementation Details:**
- Key calls: `np.unique`, `np.flatnonzero`, `random_state.permutation`, `values.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:406 (ExampleToPartCheck.permutation_probability)`

#### `ExampleToPartCheck.likelihood_ratio_statistic`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L436-L461`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py#L436-L461) (26 LOC)

```python
@staticmethod
def likelihood_ratio_statistic(first: npt.NDArray[np.integer], second: npt.NDArray[np.integer], groups: npt.NDArray[np.integer]) -> float
```

**Explanation:** Computes the stratified likelihood-ratio $G^2$ independence test statistic between discrete integer arrays `first` and `second` summed over strata `groups`. It builds a 3D contingency table in a single vectorized pass using `np.ravel_multi_index` and `np.bincount`, computes expected cell counts under conditional independence per stratum (guarding against empty strata with `np.maximum(..., 1)`), and returns `2 * sum(O * log(O / E))` over all non-zero cells.

**Parameters:**
- `first`: `npt.NDArray[np.integer]` — Integer levels.
- `second`: `npt.NDArray[np.integer]` — Integer levels.
- `groups`: `npt.NDArray[np.integer]` — Integer groups the rows fall into.

**Returns:** `float` — The likelihood-ratio statistic (G²) of the two within each group, summed over the groups.

**Implementation Details:**
- Key calls: `float`, `(observed[nonzero] * np.log(observed[nonzero] / expected[nonzero])).sum`, `np.log`, `observed.sum`, `np.maximum`, `np.bincount(np.ravel_multi_index((groups, first, second), shape), minlength=int(np.prod(shape))).reshape`, `np.bincount`, `np.ravel_multi_index`, `int`, `np.prod` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:401 (ExampleToPartCheck.permutation_probability)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:405 (ExampleToPartCheck.permutation_probability)`
