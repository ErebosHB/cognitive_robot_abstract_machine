[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.relational.exchangeable_grounding`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py) (639 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 7 classes, 0 top-level functions, 21 total functions/methods (21 active, 0 test-only, 0 unreferenced)

## Overview

Implements representation-independent grounding of `RelationalProbabilisticCircuit` instances for EQL `Match` queries via `RelationalGrounding` and `ExchangeablePartGrounder`. Supports both `GroundingMode.SAMPLED` (Monte Carlo sampling of undetermined aggregation latents with per-node likelihood weighting and fallback local sampling) and `GroundingMode.EXACT` (exact disjoint partition mixtures preserving support determinism), deduplicating repeated query shapes via `GroundedPartTemplate` and composing grounded subcircuits through `GroundableCircuit.multiply_nodes_by_mixtures`.

> **Module docstring:** Grounding relational probabilistic circuits for queries, independent of the circuit type.

## Contents

- **Classes:** [`GroundingMode`](#class-groundingmode) (0 methods), [`GroundedPartTemplate`](#class-groundedparttemplate) (0 methods), [`WeightedAssignments`](#class-weightedassignments) (0 methods), [`InstanceMixture`](#class-instancemixture) (2 methods), [`PartitionMixture`](#class-partitionmixture) (0 methods), [`ExchangeablePartGrounder`](#class-exchangeablepartgrounder) (16 methods), [`RelationalGrounding`](#class-relationalgrounding) (3 methods)

## Classes

### Class `GroundingMode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L55-L69`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L55-L69) | **Bases:** `enum.IntEnum` | **Class references:** 6 prod, 21 test

How a grounded circuit represents the aggregation statistics a query leaves
undetermined.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GroundedPartTemplate`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L73-L91`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L73-L91) | **Bases:** `Generic[CircuitType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

The grounded template of one child object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `CircuitType` | *(required)* | The grounded template, shared by every child object whose query has the same shape. |
| `grounded_prefix` | `str` | *(required)* | The namespace of the child object the template was grounded for. |
| `prefix` | `str` | *(required)* | The namespace of the child object. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WeightedAssignments`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L95-L109`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L95-L109) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

Assignments of the undetermined latents with their log-weights at one mounting
node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `assignments` | `list[PartialPointType]` | *(required)* | The assignments. |
| `log_weights` | `list[float]` | *(required)* | The log-weight of every assignment. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InstanceMixture`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L113-L167`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L113-L167) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 2 test

The instances of an exchangeable relation and their weights at every mounting node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `assignments` | `list[PartialPointType]` | *(required)* | The distinct assignments of the undetermined latents, one instance each. |
| `log_weights` | `DenseEdgeValues` | *(required)* | The weight of every instance at every mounting node, shape (#mounting nodes, #instances), `-inf` where a node does not use an instance. |

#### `InstanceMixture.of_node_local_assignments`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L130-L156`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L130-L156) (27 LOC)

```python
@classmethod
def of_node_local_assignments(cls, node_local_assignments: list[WeightedAssignments], latents: SortedSet[Variable]) -> InstanceMixture
```

**Explanation:** Merges per-mounting-node `WeightedAssignments` into a single global `InstanceMixture` over deduplicated latent assignments. Indexes each unique assignment tuple (ordered by `latents` via `key_of`) into a shared `assignments` list, allocates a `(#nodes, #instances)` log-weight matrix initialized to `-np.inf`, and fills each node's active instance weights so downstream `multiply_nodes_by_mixtures` can build shared factor copies across all mounting nodes.

**Parameters:**
- `node_local_assignments`: `list[WeightedAssignments]` — The assignments every mounting node mixes.
- `latents`: `SortedSet[Variable]` — The variables the assignments assign.

**Returns:** `InstanceMixture` — The mixture over the distinct assignments of all nodes.

**Implementation Details:**
- Key calls: `cls`, `enumerate`, `zip`, `cls.key_of`, `np.full`, `len`, `assignments.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:353 (ExchangeablePartGrounder.monte_carlo_mixture)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1396 (test_instance_mixture_gives_every_distinct_assignment_one_instance)`

#### `InstanceMixture.key_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L159-L167`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L159-L167) (9 LOC)

```python
@staticmethod
def key_of(assignment: PartialPointType, latents: SortedSet[Variable]) -> tuple[Any, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `PartialPointType` — An assignment of the latents.
- `latents`: `SortedSet[Variable]` — The variables the assignment assigns.

**Returns:** `tuple[Any, ...]` — The values of the assignment, in the order of the latents.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:144 (InstanceMixture.of_node_local_assignments)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:153 (InstanceMixture.of_node_local_assignments)`

### Class `PartitionMixture`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L171-L180`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L171-L180) | **Bases:** `InstanceMixture`, `Generic[CircuitType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A mixture with one instance per branch of the exact partition over the undetermined
latents.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `branches` | `list[CircuitType]` | `field(default_factory=list)` | The branch of every instance, as a circuit over the undetermined latents. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExchangeablePartGrounder`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L184-L539`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L184-L539) | **Bases:** `Generic[NodeType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 20 test

Grounds one exchangeable part into the class circuit, in place, through the
operations on nodes that every groundable circuit provides.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `GroundableCircuit[NodeType]` | *(required)* | The working class circuit. |
| `template` | `ExchangeableDistributionTemplate` | *(required)* | The fitted template whose exchangeable relation is being grounded. |
| `part_templates` | `list[GroundedPartTemplate]` | *(required)* | The grounded template of every child object of the relation. |
| `determined_statistics` | `PartialPointType` | *(required)* | Aggregation statistics determinable from the query. |
| `undetermined_latents` | `SortedSet[Variable]` | `field(default_factory=SortedSet)` | Latent variables the query leaves undetermined. |
| `monte_carlo_sample_count` | `int` | `10` | Number of samples drawn of `undetermined_latents`. |
| `product_nodes_to_extend` | `list[NodeType]` | `field(init=False, default_factory=list)` | The nodes of the class circuit that the instances are mounted at. |

#### `ExchangeablePartGrounder.ground`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L225-L244`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L225-L244) (20 LOC)

```python
def ground(self, grounding_mode: GroundingMode)
```

**Explanation:** Mount the instances of the part into the class circuit.

**Parameters:**
- `grounding_mode`: `GroundingMode` — How to represent the undetermined statistics.

**Implementation Details:**
- Mutates state: `self.product_nodes_to_extend`
- Key calls: `self.partition_mixture`, `self.exact_partition_mixture`, `self.sampled_mixture`, `self.monte_carlo_mixture`, `self.single_instance`, `self.circuit.lowest_product_nodes_over`, `SortedSet`, `self.circuit.condition_on_point_in_place`
- Raises: `UndeterminedLatentsNotPartitionedError` (If the grounding mode is `EXACT` and the fitted partition of the undetermined statistics is not disjoint.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 62)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:582 (RelationalGrounding.ground)`
- Test references: `test/krrood_test/test_feature_extraction/test_markov_chain.py:178 (test_ground_with_no_parts_returns_empty_circuit)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:186 (test_ground_single_part_uses_starting_distribution)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:202 (test_ground_three_parts_is_valid)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:221 (test_ground_three_parts_matches_forward_algorithm)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:259 (test_ground_position_probability_matches_forward_marginal)` (+57 more)

#### `ExchangeablePartGrounder.remove_undetermined_latents`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L246-L253`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L246-L253) (8 LOC)

```python
def remove_undetermined_latents(self)
```

**Explanation:** Remove the undetermined latents from the class circuit in place, keeping the
mounting nodes.

**Implementation Details:**
- Mutates state: `self.product_nodes_to_extend`
- Key calls: `self.circuit.remove_variables_in_place`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:352 (ExchangeablePartGrounder.monte_carlo_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:393 (ExchangeablePartGrounder.exact_partition_mixture)`

#### `ExchangeablePartGrounder.single_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L257-L265`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L257-L265) (9 LOC)

```python
def single_instance(self)
```

**Explanation:** Mount the part as one instance at every mounting node.

**Implementation Details:**
- Key calls: `self.circuit.multiply_nodes_by_mixtures`, `self.instances`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:239 (ExchangeablePartGrounder.ground)`

#### `ExchangeablePartGrounder.sampled_mixture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L267-L282`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L267-L282) (16 LOC)

```python
def sampled_mixture(self, mixture: InstanceMixture)
```

**Explanation:** Mount the part as a mixture of one instance per sampled assignment, each
carrying its assignment as point masses.

**Parameters:**
- `mixture`: `InstanceMixture` — The sampled assignments with their weights at every mounting node.

**Implementation Details:**
- Key calls: `self.circuit.multiply_nodes_by_mixtures`, `self.instances`, `self.statistics_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:244 (ExchangeablePartGrounder.ground)`

#### `ExchangeablePartGrounder.partition_mixture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L284-L295`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L284-L295) (12 LOC)

```python
def partition_mixture(self, mixture: PartitionMixture)
```

**Explanation:** Mount the part as a mixture of one instance per branch of the exact partition,
each carrying its branch.

**Parameters:**
- `mixture`: `PartitionMixture` — The branches with their weights at every mounting node.

**Implementation Details:**
- Key calls: `self.circuit.multiply_nodes_by_mixtures`, `self.instances`, `self.statistics_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:242 (ExchangeablePartGrounder.ground)`

#### `ExchangeablePartGrounder.statistics_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L297-L305`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L297-L305) (9 LOC)

```python
def statistics_of(self, mixture: InstanceMixture) -> list[PartialPointType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mixture`: `InstanceMixture` — The assignments of the undetermined statistics.

**Returns:** `list[PartialPointType]` — The values of every aggregation statistic, one assignment per instance.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:275 (ExchangeablePartGrounder.sampled_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:291 (ExchangeablePartGrounder.partition_mixture)`

#### `ExchangeablePartGrounder.instances`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L307-L337`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L307-L337) (31 LOC)

```python
def instances(self, statistics: list[PartialPointType]) -> ProductsOfCopies
```

**Explanation:** Builds a `ProductsOfCopies` specification pairing each latent-statistic assignment in `statistics` with one `ConditionedCopies` entry per child `GroundedPartTemplate` in `part_templates`. Strips parent `template.latent_variables` from each child circuit's kept variables (raising `PartCircuitGroundingFailedError` if no non-latent variables remain) and constructs the per-child variable renaming dictionary via `template.variable_of_part`.

**Parameters:**
- `statistics`: `list[PartialPointType]` — The values of every aggregation statistic, one assignment per instance.

**Returns:** `ProductsOfCopies` — The instances, each multiplying the template of every child object conditioned on its statistics.

**Implementation Details:**
- Key calls: `ProductsOfCopies`, `SortedSet`, `PartCircuitGroundingFailedError`, `conditioned_copies.append`, `ConditionedCopies`, `self.template.variable_of_part`
- Raises: `PartCircuitGroundingFailedError` (If a template models nothing but the aggregation statistics.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:263 (ExchangeablePartGrounder.single_instance)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:275 (ExchangeablePartGrounder.sampled_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:291 (ExchangeablePartGrounder.partition_mixture)`

#### `ExchangeablePartGrounder.monte_carlo_mixture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L341-L355`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L341-L355) (15 LOC)

```python
def monte_carlo_mixture(self) -> InstanceMixture
```

**Explanation:** Sample the undetermined statistics and remove them from the class circuit.

**Returns:** `InstanceMixture` — The sampled assignments and their weights at every mounting node.

**Implementation Details:**
- Key calls: `InstanceMixture.of_node_local_assignments`, `self.remove_undetermined_latents`, `self._node_local_assignments`, `self._sample_undetermined_latents`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:244 (ExchangeablePartGrounder.ground)`

#### `ExchangeablePartGrounder.exact_partition_mixture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L357-L399`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L357-L399) (43 LOC)

```python
def exact_partition_mixture(self) -> PartitionMixture[CircuitType]
```

**Explanation:** Constructs an exact, support-deterministic `PartitionMixture` over `undetermined_latents` for `GroundingMode.EXACT`. Marginalizes `self.circuit` onto `undetermined_latents` (raising `UndeterminedLatentsNotModeledError` if absent), extracts distinct root-mixture component supports, verifies pairwise disjointness (`UndeterminedLatentsNotPartitionedError` otherwise), truncates the proposal to each disjoint branch region, computes per-mounting-node branch log-probabilities before removing `undetermined_latents` in place, and extracts one representative mode point per branch via `_representative_value`.

**Contract (Docstring):** Weigh the branches of the fitted partition over the undetermined statistics and
remove the statistics from the class circuit.

**Returns:** `PartitionMixture[CircuitType]` — The branches, a representative assignment of each, and their weights at every mounting node.

**Implementation Details:**
- Key calls: `PartitionMixture`, `self._representative_value`, `self.remove_undetermined_latents`, `np.array`, `self._branch_log_probabilities`, `self.circuit.subcircuit_at`, `proposal.truncated`, `self._undetermined_latents_partition_disjointly`, `UndeterminedLatentsNotPartitionedError`, `list` (+3 more)
- Raises: `UndeterminedLatentsNotModeledError` (If the class circuit does not model the undetermined statistics.); `UndeterminedLatentsNotPartitionedError` (If the regions of the branches are not pairwise disjoint.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:242 (ExchangeablePartGrounder.ground)`

#### `ExchangeablePartGrounder._sample_undetermined_latents`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L401-L427`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L401-L427) (27 LOC)

```python
def _sample_undetermined_latents(self, node: NodeType | None=None) -> list[PartialPointType]
```

**Explanation:** Draws up to `monte_carlo_sample_count` samples of `undetermined_latents` from either the full class circuit (`node is None`) or a specific mounting node's subcircuit (`self.circuit.subcircuit_at(node)`), deduplicating identical sample rows. Validates that `monte_carlo_sample_count >= 1` (`InvalidMonteCarloSampleCountError`) and that the marginalized proposal exists (`UndeterminedLatentsNotModeledError`), then maps each unique sampled row back into a `{Variable: value}` `PartialPointType` dictionary.

**Parameters:**
- `node`: `NodeType | None` = `None` — A mounting node to sample below, instead of the whole class circuit.

**Returns:** `list[PartialPointType]` — The distinct sampled assignments of the undetermined latents.

**Implementation Details:**
- Key calls: `np.array`, `tuple`, `samples.tolist`, `proposal.sample`, `UndeterminedLatentsNotModeledError`, `list`, `source.marginal`, `self.circuit.subcircuit_at`, `InvalidMonteCarloSampleCountError`
- Raises: `InvalidMonteCarloSampleCountError` (If the sample count is not positive.); `UndeterminedLatentsNotModeledError` (If the circuit does not model the undetermined latents.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:347 (ExchangeablePartGrounder.monte_carlo_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:463 (ExchangeablePartGrounder._node_local_assignments)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:152 (rankings_with_the_same_samples)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1236 (ground_with_the_same_samples)`

#### `ExchangeablePartGrounder._node_local_latent_log_likelihoods`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L429-L448`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L429-L448) (20 LOC)

```python
def _node_local_latent_log_likelihoods(self, node: NodeType, latent_assignments: list[PartialPointType]) -> list[float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A mounting node.
- `latent_assignments`: `list[PartialPointType]` — Assignments of the undetermined latents.

**Returns:** `list[float]` — The log-likelihood of every assignment under the subcircuit of the node.

**Implementation Details:**
- Key calls: `float`, `subcircuit.log_likelihood`, `enumerate`, `assignment.items`, `np.full`, `len`, `subcircuit.marginal_in_place`, `self.circuit.subcircuit_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:460 (ExchangeablePartGrounder._node_local_assignments)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:466 (ExchangeablePartGrounder._node_local_assignments)`

#### `ExchangeablePartGrounder._node_local_assignments`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L450-L467`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L450-L467) (18 LOC)

```python
def _node_local_assignments(self, node: NodeType, sampled_assignments: list[PartialPointType]) -> WeightedAssignments
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `NodeType` — A mounting node.
- `sampled_assignments`: `list[PartialPointType]` — The assignments sampled from the whole circuit.

**Returns:** `WeightedAssignments` — The assignments the node mixes, weighted by their likelihood below the node. These are its own samples if the node rules out all of `sampled_assignments`.

**Implementation Details:**
- Key calls: `WeightedAssignments`, `self._node_local_latent_log_likelihoods`, `self._sample_undetermined_latents`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:349 (ExchangeablePartGrounder.monte_carlo_mixture)`

#### `ExchangeablePartGrounder._branch_log_probabilities`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L470-L486`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L470-L486) (17 LOC)

```python
@staticmethod
def _branch_log_probabilities(subcircuit: CircuitType, undetermined_latents: SortedSet[Variable], branch_regions: list[Event]) -> list[float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `subcircuit`: `CircuitType` — The subcircuit below a mounting node.
- `undetermined_latents`: `SortedSet[Variable]` — The variables the partition covers.
- `branch_regions`: `list[Event]` — The support of every branch.

**Returns:** `list[float]` — The log-probability of every branch under the subcircuit.

**Implementation Details:**
- Key calls: `np.errstate`, `float`, `np.log`, `subcircuit.probability`, `subcircuit.marginal_in_place`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:385 (ExchangeablePartGrounder.exact_partition_mixture)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:853 (test_node_local_branch_log_probabilities_reflect_each_nodes_own_correlation)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:859 (test_node_local_branch_log_probabilities_reflect_each_nodes_own_correlation)`

#### `ExchangeablePartGrounder._distinct_component_regions`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L489-L501`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L489-L501) (13 LOC)

```python
@staticmethod
def _distinct_component_regions(proposal: CircuitType) -> list[Event]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `proposal`: `CircuitType` — The class circuit marginalized to the undetermined statistics.

**Returns:** `list[Event]` — The distinct supports of the components its root mixes, or its own support if the root does not mix. Components that the fitted circuit only separates by other variables have the same support here.

**Implementation Details:**
- Key calls: `result.append`, `proposal.root_mixture_components`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:372 (ExchangeablePartGrounder.exact_partition_mixture)`
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:195 (test_mutagenesis_chlorine_count_is_partitioned)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:881 (_partitions_disjointly)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:926 (test_branches_with_the_same_region_are_one_branch)`

#### `ExchangeablePartGrounder._undetermined_latents_partition_disjointly`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L504-L517`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L504-L517) (14 LOC)

```python
@staticmethod
def _undetermined_latents_partition_disjointly(branch_regions: list[Event]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `branch_regions`: `list[Event]` — The support of every branch.

**Returns:** `bool` — Whether no two of the regions overlap and every instance can be tied to its region: there are at least two regions, or the only one is a point.

**Implementation Details:**
- Key calls: `all`, `left.intersection_with(other=right).is_empty`, `left.intersection_with`, `itertools.combinations`, `len`, `branch_regions[0].is_singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:373 (ExchangeablePartGrounder.exact_partition_mixture)`
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:194 (test_mutagenesis_chlorine_count_is_partitioned)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:880 (_partitions_disjointly)`

#### `ExchangeablePartGrounder._representative_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L520-L539`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L520-L539) (20 LOC)

```python
@staticmethod
def _representative_value(branch: CircuitType, undetermined_latents: SortedSet[Variable]) -> PartialPointType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `branch`: `CircuitType` — A branch of the exact partition.
- `undetermined_latents`: `SortedSet[Variable]` — The variables the partition covers.

**Returns:** `PartialPointType` — A point in the mode of the branch, to condition the instance of the branch on.

**Implementation Details:**
- Key calls: `branch.marginal([variable]).log_mode`, `branch.marginal`, `isinstance`, `next`, `iter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:396 (ExchangeablePartGrounder.exact_partition_mixture)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:803 (test_representative_value_returns_a_point_not_a_region)`

### Class `RelationalGrounding`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L546-L639`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L546-L639) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Grounds a relational probabilistic circuit for queries, in the circuit type it was
fitted in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relational_circuit` | `RelationalProbabilisticCircuit` | *(required)* | The fitted relational circuit to ground. |
| `grounding_mode` | `GroundingMode` | `GroundingMode.SAMPLED` | How to represent the aggregation statistics a query leaves undetermined, for the relations of the circuit and of every nested template. |

#### `RelationalGrounding.ground`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L563-L585`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L563-L585) (23 LOC)

```python
def ground(self, query: Match) -> GroundableCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Match` — An underspecified, resolved query whose structure determines which parts are grounded and how many child objects every exchangeable relation contains.

**Returns:** `GroundableCircuit` — The grounded circuit over all variables implied by the query.

**Implementation Details:**
- Key calls: `relational_circuit.exchangeable_distribution_templates.items`, `self.part_grounder(circuit, exchangeable_part_name, template, query, instance).ground`, `self.part_grounder`, `query.construct_instance`, `copy.deepcopy`, `CircuitNotFittedError`
- Raises: `CircuitNotFittedError` (If the relational circuit is not fitted.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 61)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:555 (RelationalProbabilisticCircuit.ground)`
- Test references: `test/krrood_test/test_feature_extraction/test_markov_chain.py:178 (test_ground_with_no_parts_returns_empty_circuit)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:186 (test_ground_single_part_uses_starting_distribution)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:202 (test_ground_three_parts_is_valid)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:221 (test_ground_three_parts_matches_forward_algorithm)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:259 (test_ground_position_probability_matches_forward_marginal)` (+56 more)

#### `RelationalGrounding.part_grounder`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L587-L629`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L587-L629) (43 LOC)

```python
def part_grounder(self, circuit: GroundableCircuit, exchangeable_part_name: str, template: ExchangeableDistributionTemplate, query: Match, instance: Any) -> ExchangeablePartGrounder
```

**Explanation:** Prepares an `ExchangeablePartGrounder` for one exchangeable relation (`exchangeable_part_name`) during relational grounding. Computes aggregation statistics from the query-constructed `instance` via `compute_aggregation_statistics`, splits them into singleton `determined_statistics` and remaining `undetermined_latents`, recursively grounds child templates with shape-based caching via `template.grounded_templates_of_parts`, and returns the configured grounder ready for `.ground(self.grounding_mode)`.

**Parameters:**
- `circuit`: `GroundableCircuit` — The working class circuit.
- `exchangeable_part_name`: `str` — Field name of the exchangeable relation.
- `template`: `ExchangeableDistributionTemplate` — The fitted template of the relation.
- `query`: `Match` — The grounding query.
- `instance`: `Any` — The instance constructed from the query.

**Returns:** `ExchangeablePartGrounder` — The grounder of the part, with the templates of its child objects grounded.

**Implementation Details:**
- Key calls: `ExchangeablePartGrounder`, `template.grounded_templates_of_parts`, `replace`, `SortedSet`, `aggregation_statistics.items`, `self._is_concrete_statistic`, `compute_aggregation_statistics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:582 (RelationalGrounding.ground)`

#### `RelationalGrounding._is_concrete_statistic`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:L632-L639`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py#L632-L639) (8 LOC)

```python
@staticmethod
def _is_concrete_statistic(variable: Variable, value: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Variable` — The latent variable the value belongs to.
- `value`: `Any` — The observed aggregation value, either a concrete point or a range.

**Returns:** `bool` — Whether the value designates exactly one element of the variable's domain.

**Implementation Details:**
- Key calls: `variable.make_value(value=value).is_singleton`, `variable.make_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:610 (RelationalGrounding.part_grounder)`
