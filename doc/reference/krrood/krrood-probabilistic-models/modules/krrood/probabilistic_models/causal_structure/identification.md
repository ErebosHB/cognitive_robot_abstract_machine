[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.identification`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py) (865 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 16 classes, 0 top-level functions, 42 total functions/methods (38 active, 3 test-only, 1 unreferenced)

## Overview

Implements causal effect identification and adjustment-set selection (`AdjustmentSet`, `AdjustmentCriterion`, `MemberGraphAdjustmentCriterion` for Perkovic et al. 2015 on DAGs/CPDAGs, `GeneralizedAdjustmentCriterion` for Perkovic et al. 2018 on MAGs/PAGs, `AdjustmentSelector`, and `DeclaredAdjustmentPolicy` refusal/repair strategies). Ranks valid adjustment sets by minimizing under-supported training cells and reports identified, partially identified, or unidentified outcomes.

> **Module docstring:** Choosing the set of variables to adjust for from a causal graph, so that adjusting for
it gives the effect of a cause on an effect: the adjustment criterion of Perković et al.
(2015) in every directed acyclic graph a causal graph stands for, or their generalized
adjustment criterion (2018) in an ancestral graph.

## Contents

- **Classes:** [`AdjustmentSet`](#class-adjustmentset) (2 methods), [`InvalidAdjustmentReason`](#class-invalidadjustmentreason) (0 methods), [`AdjustmentCheck`](#class-adjustmentcheck) (4 methods), [`Identification`](#class-identification) (4 methods), [`IdentifiedEffect`](#class-identifiedeffect) (2 methods), [`PartiallyIdentifiedEffect`](#class-partiallyidentifiedeffect) (2 methods), [`UnidentifiedReason`](#class-unidentifiedreason) (0 methods), [`UnidentifiedEffect`](#class-unidentifiedeffect) (2 methods), [`AdjustmentFailure`](#class-adjustmentfailure) (0 methods), [`AdjustmentCriterion`](#class-adjustmentcriterion) (6 methods), [`MemberGraphAdjustmentCriterion`](#class-membergraphadjustmentcriterion) (5 methods), [`GeneralizedAdjustmentCriterion`](#class-generalizedadjustmentcriterion) (6 methods), [`AdjustmentSelector`](#class-adjustmentselector) (5 methods), [`DeclaredAdjustmentPolicy`](#class-declaredadjustmentpolicy) (1 methods), [`InvalidDeclaredAdjustmentRefusal`](#class-invaliddeclaredadjustmentrefusal) (1 methods), [`InvalidDeclaredAdjustmentRepair`](#class-invaliddeclaredadjustmentrepair) (2 methods)

## Classes

### Class `AdjustmentSet`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L46-L67`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L46-L67) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 25 prod, 14 test

A set of nodes to adjust for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `frozenset[GraphNode]` | `frozenset()` | The nodes. |

#### `AdjustmentSet.names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L57-L61`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L57-L61) (5 LOC)

```python
@property
def names(self) -> list[str]
```

**Explanation:** Read-only property returning `sorted((node.name for node in self.nodes))`.

**Returns:** `list[str]` — The names of the nodes, sorted.

**Implementation Details:**
- Key calls: `sorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 18, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/exceptions.py:272 (InvalidAdjustmentSet.error_message)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:67 (AdjustmentSet.__lt__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:735 (AdjustmentSelector.under_supported_cells)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:70 (test_direct_limits_empty)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:419 (test_velocity_strategy_builds_inequality_blocks)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:80 (TrueGraph.observed_names)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:87 (TrueGraph.causal_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/ancestral_graphs.py:126 (TrueGraph.partial_ancestral_graph)` (+2 more)

#### `AdjustmentSet.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L63-L67`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L63-L67) (5 LOC)

```python
def __lt__(self, other: AdjustmentSet) -> bool
```

**Explanation:** Order smaller sets first, and sets of one size by their sorted names.

**Parameters:**
- `other`: `AdjustmentSet`

**Returns:** `bool` — Returns `(len(self.nodes), self.names) < (len(other.nodes), other.names)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `InvalidAdjustmentReason`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L70-L106`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L70-L106) | **Bases:** `StrEnum` | **Class references:** 11 prod, 18 test

Why a set of variables fails the adjustment criterion in a causal graph.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AdjustmentCheck`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L110-L180`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L110-L180) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

The adjustment criterion for one cause and one effect in one directed acyclic graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `member_graph` | `MemberGraph` | *(required)* | The directed acyclic graph. |
| `cause` | `GraphNode` | *(required)* | The cause. |
| `effect` | `GraphNode` | *(required)* | The effect. |

#### `AdjustmentCheck.causal_path_nodes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L131-L138`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L131-L138) (8 LOC)

```python
@cached_property
def causal_path_nodes(self) -> set[GraphNode]
```

**Explanation:** Cached property returning `self.member_graph.descendants(self.cause) & (self.member_graph.ancestors(self.effect) | {self.effect})`.

**Returns:** `set[GraphNode]` — The nodes other than the cause on a directed path from the cause to the effect, the effect included if there is such a path.

**Implementation Details:**
- Key calls: `self.member_graph.descendants`, `self.member_graph.ancestors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:148 (AdjustmentCheck.forbidden_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:160 (AdjustmentCheck.proper_backdoor_graph)`

#### `AdjustmentCheck.forbidden_nodes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L141-L150`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L141-L150) (10 LOC)

```python
@cached_property
def forbidden_nodes(self) -> set[GraphNode]
```

**Explanation:** Cached property returning `{self.cause}.union(*(self.member_graph.descendants(node) | {node} for node in self.causal_path_nodes))`.

**Returns:** `set[GraphNode]` — The cause, and every node on a causal path with its descendants.

**Implementation Details:**
- Key calls: `{self.cause}.union`, `self.member_graph.descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:174 (AdjustmentCheck.failure_reason)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:373 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `AdjustmentCheck.proper_backdoor_graph`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L153-L162`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L153-L162) (10 LOC)

```python
@cached_property
def proper_backdoor_graph(self) -> MemberGraph
```

**Explanation:** Cached property returning `self.member_graph.without_edges(((self.cause, node) for node in self.causal_path_nodes if self.member_graph.has_edge(self.cause, node)))`.

**Returns:** `MemberGraph` — The graph without the edges from the cause into a node on a causal path, which leaves only the paths that are not causal to connect the two.

**Implementation Details:**
- Key calls: `self.member_graph.without_edges`, `self.member_graph.has_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:176 (AdjustmentCheck.failure_reason)`

#### `AdjustmentCheck.failure_reason`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L164-L180`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L164-L180) (17 LOC)

```python
def failure_reason(self, adjustment: AdjustmentSet) -> InvalidAdjustmentReason | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `adjustment`: `AdjustmentSet` — The nodes to adjust for.

**Returns:** `InvalidAdjustmentReason | None` — The first condition of the adjustment criterion the set fails, or `None` if it meets them all.

**Implementation Details:**
- Key calls: `self.proper_backdoor_graph.is_directionally_separated`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:479 (MemberGraphAdjustmentCriterion.failure_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:335 (test_every_identified_set_is_valid_in_the_true_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:96 (failure_of)`

### Class `Identification`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L186-L220`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L186-L220) | **Bases:** `ABC` | **Class references:** 14 prod, 3 test

What a causal graph says about the effect of a cause on an effect.

#### `Identification.candidate_adjustments`

- **Kind:** `abstract_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L193-L197`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L193-L197) (5 LOC)

```python
@property
@abstractmethod
def candidate_adjustments(self) -> list[AdjustmentSet]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[AdjustmentSet]` — Every set the effect may be identified by adjusting for; none if the effect is not identified.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.IdentifiedEffect.candidate_adjustments`, `krrood.probabilistic_models.causal_structure.identification.PartiallyIdentifiedEffect.candidate_adjustments`, `krrood.probabilistic_models.causal_structure.identification.UnidentifiedEffect.candidate_adjustments`

#### `Identification.is_identified`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L200-L204`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L200-L204) (5 LOC)

```python
@property
def is_identified(self) -> bool
```

**Explanation:** Read-only property returning `False`.

**Returns:** `bool` — Whether a single set identifies the effect.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.IdentifiedEffect.is_identified`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:378 (ProbabilisticBackend.choose_adjustment_sets)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:332 (test_every_identified_set_is_valid_in_the_true_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:268 (test_partially_identified_effect_offers_every_parent_set)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:282 (test_unidentified_effect_offers_nothing)`

#### `Identification.includes_no_effect`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L207-L212`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L207-L212) (6 LOC)

```python
@property
def includes_no_effect(self) -> bool
```

**Explanation:** Read-only property returning `False`.

**Returns:** `bool` — Whether, in some graph the causal graph stands for, the cause has no effect on the effect at all.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.PartiallyIdentifiedEffect.includes_no_effect`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:594 (ProbabilisticBackend._range_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:259 (test_identified_effect_offers_its_one_set)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:269 (test_partially_identified_effect_offers_every_parent_set)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:283 (test_unidentified_effect_offers_nothing)`

#### `Identification.correction`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L215-L220`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L215-L220) (6 LOC)

```python
@property
def correction(self) -> str | None
```

**Explanation:** Implementation defined in source.

**Returns:** `str | None` — What to change so that the graph identifies the effect, where the identification itself says it; `None` otherwise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.UnidentifiedEffect.correction`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:1518 (EffectNotIdentified.suggest_correction)`, `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:1517 (EffectNotIdentified.suggest_correction)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:132 (test_an_edge_that_is_not_visible_names_itself_as_the_one_to_settle)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:412 (test_an_effect_a_hidden_confounder_may_confound_is_refused)`

### Class `IdentifiedEffect`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L224-L240`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L224-L240) | **Bases:** `Identification` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 15 test

The effect is identified by adjusting for one set of variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `adjustment` | `AdjustmentSet` | *(required)* | The nodes to adjust for. |

#### `IdentifiedEffect.candidate_adjustments`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L235-L236`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L235-L236) (2 LOC)

```python
@property
def candidate_adjustments(self) -> list[AdjustmentSet]
```

**Explanation:** Read-only property returning `[self.adjustment]`.

**Returns:** `list[AdjustmentSet]` — Every set the effect may be identified by adjusting for; none if the effect is not identified.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.Identification.candidate_adjustments`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:257 (test_identified_effect_offers_its_one_set)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:267 (test_partially_identified_effect_offers_every_parent_set)`

#### `IdentifiedEffect.is_identified`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L239-L240`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L239-L240) (2 LOC)

```python
@property
def is_identified(self) -> bool
```

**Explanation:** Read-only property returning `True`.

**Returns:** `bool` — Whether a single set identifies the effect.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.Identification.is_identified`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:378 (ProbabilisticBackend.choose_adjustment_sets)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:332 (test_every_identified_set_is_valid_in_the_true_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:258 (test_identified_effect_offers_its_one_set)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:268 (test_partially_identified_effect_offers_every_parent_set)`

### Class `PartiallyIdentifiedEffect`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L244-L268`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L244-L268) | **Bases:** `Identification` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

The graphs the causal graph stands for disagree on the cause's parents, so the
effect is one of several, one per parent set (Maathuis, Kalisch and Bühlmann, 2009).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent_sets` | `list[AdjustmentSet]` | *(required)* | Each distinct parent set of the cause that does not hold the effect, the smallest first. |
| `includes_member_without_causal_path` | `bool` | *(required)* | Whether the effect is a parent of the cause in some member graph, where the cause has no effect on it at all. |

#### `PartiallyIdentifiedEffect.candidate_adjustments`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L263-L264`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L263-L264) (2 LOC)

```python
@property
def candidate_adjustments(self) -> list[AdjustmentSet]
```

**Explanation:** Read-only property returning `self.parent_sets`.

**Returns:** `list[AdjustmentSet]` — Every set the effect may be identified by adjusting for; none if the effect is not identified.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.Identification.candidate_adjustments`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:267 (test_partially_identified_effect_offers_every_parent_set)`

#### `PartiallyIdentifiedEffect.includes_no_effect`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L267-L268`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L267-L268) (2 LOC)

```python
@property
def includes_no_effect(self) -> bool
```

**Explanation:** Read-only property returning `self.includes_member_without_causal_path`.

**Returns:** `bool` — Whether, in some graph the causal graph stands for, the cause has no effect on the effect at all.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.Identification.includes_no_effect) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.Identification.includes_no_effect`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:269 (test_partially_identified_effect_offers_every_parent_set)`

### Class `UnidentifiedReason`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L271-L311`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L271-L311) | **Bases:** `StrEnum` | **Class references:** 8 prod, 14 test

Why a causal graph leaves an effect unidentified.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnidentifiedEffect`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L315-L347`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L315-L347) | **Bases:** `Identification` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 8 test

The effect is not identified.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `UnidentifiedReason` | *(required)* | Why. |
| `unsettled_edge` | `GraphEdge \| None` | `None` | For `UnidentifiedReason.NOT_AMENABLE`, the edge out of the cause that may hide a confounder; `None` otherwise. |

#### `UnidentifiedEffect.candidate_adjustments`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L332-L333`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L332-L333) (2 LOC)

```python
@property
def candidate_adjustments(self) -> list[AdjustmentSet]
```

**Explanation:** Read-only property returning `[]`.

**Returns:** `list[AdjustmentSet]` — Every set the effect may be identified by adjusting for; none if the effect is not identified.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.Identification.candidate_adjustments`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:267 (test_partially_identified_effect_offers_every_parent_set)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:281 (test_unidentified_effect_offers_nothing)`

#### `UnidentifiedEffect.correction`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L336-L347`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L336-L347) (12 LOC)

```python
@property
def correction(self) -> str | None
```

**Explanation:** Implementation defined in source.

**Returns:** `str | None` — For an edge that may hide a confounder, to record that confounder; `None` otherwise.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.Identification.correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.Identification.correction`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:132 (test_an_edge_that_is_not_visible_names_itself_as_the_one_to_settle)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:412 (test_an_effect_a_hidden_confounder_may_confound_is_refused)`

### Class `AdjustmentFailure`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L354-L368`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L354-L368) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 8 prod, 0 test

Why an adjustment set fails the criterion of a graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `InvalidAdjustmentReason` | *(required)* | The first condition the set fails. |
| `member_index` | `int \| None` | `None` | The position of a member graph the set fails in; `None` for a graph that stands for no list of member graphs. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AdjustmentCriterion`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L372-L448`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L372-L448) | **Bases:** `Generic[MarkedGraphType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

The adjustment criterion of one kind of causal graph, for one cause and one effect.

A subclass binds the kind of graph it checks.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `MarkedGraphType` | *(required)* | The causal graph. |
| `cause` | `GraphNode` | *(required)* | The cause. |
| `effect` | `GraphNode` | *(required)* | The effect. |

#### `AdjustmentCriterion.graph_class`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L395-L399`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L395-L399) (5 LOC)

```python
@classproperty
def graph_class(cls) -> type[EdgeMarkedGraph]
```

**Explanation:** Class-level property returning `cls.get_type_of_generic_parameter(parameter=MarkedGraphType)`.

**Returns:** `type[EdgeMarkedGraph]` — The kind of graph the criterion checks, as the subclass binds it.

**Implementation Details:**
- Key calls: `cls.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:414 (AdjustmentCriterion.from_graph)`

#### `AdjustmentCriterion.from_graph`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L402-L417`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L402-L417) (16 LOC)

```python
@classmethod
def from_graph(cls, *, graph: EdgeMarkedGraph, cause: GraphNode, effect: GraphNode) -> AdjustmentCriterion
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graph`: `EdgeMarkedGraph` — A causal graph.
- `cause`: `GraphNode` — The cause.
- `effect`: `GraphNode` — The effect.

**Returns:** `AdjustmentCriterion` — The criterion of the graph's kind.

**Implementation Details:**
- Key calls: `NoAdjustmentCriterionForGraph`, `type`, `recursive_subclasses`, `inspect.isabstract`, `isinstance`, `criterion`
- Raises: `NoAdjustmentCriterionForGraph` (If no criterion checks that kind.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:643 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:681 (AdjustmentSelector.check_declared)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:815 (InvalidDeclaredAdjustmentRepair.identify)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:203 (test_each_kind_of_graph_is_checked_by_its_own_criterion)`

#### `AdjustmentCriterion.precondition_failure`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L421-L425`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L421-L425) (5 LOC)

```python
@property
@abstractmethod
def precondition_failure(self) -> UnidentifiedEffect | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `UnidentifiedEffect | None` — Why the graph identifies the effect by no set at all; `None` if it may identify it by some set.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.MemberGraphAdjustmentCriterion.precondition_failure`, `krrood.probabilistic_models.causal_structure.identification.GeneralizedAdjustmentCriterion.precondition_failure`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:647 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:646 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:819 (InvalidDeclaredAdjustmentRepair.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:818 (InvalidDeclaredAdjustmentRepair.identify)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:359 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `AdjustmentCriterion.forbidden_nodes`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L429-L432`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L429-L432) (4 LOC)

```python
@property
@abstractmethod
def forbidden_nodes(self) -> set[GraphNode]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `set[GraphNode]` — The cause, and every node no valid set may hold.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.MemberGraphAdjustmentCriterion.forbidden_nodes`, `krrood.probabilistic_models.causal_structure.identification.GeneralizedAdjustmentCriterion.forbidden_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:648 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:822 (InvalidDeclaredAdjustmentRepair.identify)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:373 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `AdjustmentCriterion.failure_of`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L435-L439`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L435-L439) (5 LOC)

```python
@abstractmethod
def failure_of(self, *, adjustment: AdjustmentSet) -> AdjustmentFailure | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `adjustment`: `AdjustmentSet` — The nodes to adjust for.

**Returns:** `AdjustmentFailure | None` — Why the set fails the criterion; `None` if it meets it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.MemberGraphAdjustmentCriterion.failure_of`, `krrood.probabilistic_models.causal_structure.identification.GeneralizedAdjustmentCriterion.failure_of`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:652 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:681 (AdjustmentSelector.check_declared)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:820 (InvalidDeclaredAdjustmentRepair.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:830 (InvalidDeclaredAdjustmentRepair.identify)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:377 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:363 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `AdjustmentCriterion.identification_without_valid_set`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L442-L448`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L442-L448) (7 LOC)

```python
@abstractmethod
def identification_without_valid_set(self, *, eligible: set[GraphNode]) -> Identification
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.

**Returns:** `Identification` — What the graph says about the effect when no eligible set is valid.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.MemberGraphAdjustmentCriterion.identification_without_valid_set`, `krrood.probabilistic_models.causal_structure.identification.GeneralizedAdjustmentCriterion.identification_without_valid_set`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:655 (AdjustmentSelector.identify)`

### Class `MemberGraphAdjustmentCriterion`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L452-L509`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L452-L509) | **Bases:** `AdjustmentCriterion[CausalGraph]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

The adjustment criterion in every directed acyclic graph a causal graph stands for.

#### `MemberGraphAdjustmentCriterion.checks`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L458-L465`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L458-L465) (8 LOC)

```python
@cached_property
def checks(self) -> list[AdjustmentCheck]
```

**Explanation:** Cached property returning `[AdjustmentCheck(member, self.cause, self.effect) for member in self.graph.member_graphs()]`.

**Returns:** `list[AdjustmentCheck]` — The adjustment criterion in every member graph.

**Implementation Details:**
- Key calls: `AdjustmentCheck`, `self.graph.member_graphs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:475 (MemberGraphAdjustmentCriterion.forbidden_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:478 (MemberGraphAdjustmentCriterion.failure_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:493 (MemberGraphAdjustmentCriterion.identification_without_valid_set)`

#### `MemberGraphAdjustmentCriterion.precondition_failure`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L468-L471`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L468-L471) (4 LOC)

```python
@property
def precondition_failure(self) -> UnidentifiedEffect | None
```

**Explanation:** Computes and returns the `precondition_failure` value via `UnidentifiedEffect`.

**Returns:** `UnidentifiedEffect | None` — Why the graph identifies the effect by no set at all; `None` if it may identify it by some set.

**Implementation Details:**
- Key calls: `UnidentifiedEffect`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.precondition_failure) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.precondition_failure`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:359 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `MemberGraphAdjustmentCriterion.forbidden_nodes`

- **Kind:** `cached_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L474-L475`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L474-L475) (2 LOC)

```python
@cached_property
def forbidden_nodes(self) -> set[GraphNode]
```

**Explanation:** Cached property returning `set().union(*(check.forbidden_nodes for check in self.checks))`.

**Returns:** `set[GraphNode]` — The cause, and every node no valid set may hold.

**Implementation Details:**
- Key calls: `set().union`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.forbidden_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.forbidden_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:373 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `MemberGraphAdjustmentCriterion.failure_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L477-L482`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L477-L482) (6 LOC)

```python
def failure_of(self, *, adjustment: AdjustmentSet) -> AdjustmentFailure | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `adjustment`: `AdjustmentSet` — The nodes to adjust for.

**Returns:** `AdjustmentFailure | None` — Why the set fails the criterion; `None` if it meets it.

**Implementation Details:**
- Key calls: `enumerate`, `check.failure_reason`, `AdjustmentFailure`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.failure_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.failure_of`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:377 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:363 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `MemberGraphAdjustmentCriterion.identification_without_valid_set`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L484-L509`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L484-L509) (26 LOC)

```python
def identification_without_valid_set(self, *, eligible: set[GraphNode]) -> Identification
```

**Explanation:** Handles the fallback case in `MemberGraphAdjustmentCriterion` when no single adjustment set is simultaneously valid across all member DAGs of a `CausalGraph`. It collects the distinct parent sets of `self.cause` across `self.checks`: if all member graphs agree on one parent set it returns `UnidentifiedEffect(NO_VALID_SET_AMONG_ELIGIBLE)`; otherwise it filters out parent sets containing `self.effect`, verifies eligibility against `eligible`, and returns a `PartiallyIdentifiedEffect` (noting whether any member graph has `self.effect` as a parent of `self.cause`).

**Parameters:**
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.

**Returns:** `Identification` — One candidate per distinct parent set of the cause if the member graphs disagree on it, else a refusal.

**Implementation Details:**
- Key calls: `PartiallyIdentifiedEffect`, `any`, `all`, `UnidentifiedEffect`, `sorted`, `AdjustmentSet`, `len`, `frozenset`, `check.member_graph.predecessors`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.identification_without_valid_set) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.identification_without_valid_set`

### Class `GeneralizedAdjustmentCriterion`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L513-L592`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L513-L592) | **Bases:** `AdjustmentCriterion[AncestralGraph]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

The generalized adjustment criterion in an ancestral graph, which holds in every
maximal ancestral graph it stands for, whatever hidden variables they leave out.

#### `GeneralizedAdjustmentCriterion.possibly_causal_paths`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L520-L524`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L520-L524) (5 LOC)

```python
@cached_property
def possibly_causal_paths(self) -> list[list[GraphNode]]
```

**Explanation:** Cached property returning `self.graph.possibly_causal_paths(cause=self.cause, effect=self.effect)`.

**Returns:** `list[list[GraphNode]]` — Every possibly directed path from the cause to the effect.

**Implementation Details:**
- Key calls: `self.graph.possibly_causal_paths`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:532 (GeneralizedAdjustmentCriterion.precondition_failure)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:546 (GeneralizedAdjustmentCriterion.forbidden_nodes)`

#### `GeneralizedAdjustmentCriterion.precondition_failure`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L527-L541`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L527-L541) (15 LOC)

```python
@cached_property
def precondition_failure(self) -> UnidentifiedEffect | None
```

**Explanation:** Computes and returns the `precondition_failure` value via `self.graph.edge_between, self.graph.is_parent_of, self.graph.is_visible, UnidentifiedEffect`.

**Returns:** `UnidentifiedEffect | None` — Why the graph identifies the effect by no set at all; `None` if it may identify it by some set.

**Implementation Details:**
- Key calls: `self.graph.edge_between`, `self.graph.is_parent_of`, `self.graph.is_visible`, `UnidentifiedEffect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.precondition_failure`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:567 (GeneralizedAdjustmentCriterion.failure_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:565 (GeneralizedAdjustmentCriterion.failure_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:359 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `GeneralizedAdjustmentCriterion.forbidden_nodes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L544-L547`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L544-L547) (4 LOC)

```python
@cached_property
def forbidden_nodes(self) -> set[GraphNode]
```

**Explanation:** Cached property returning `self.graph.forbidden_nodes(possibly_causal_paths=self.possibly_causal_paths) | {self.cause}`.

**Returns:** `set[GraphNode]` — The cause, and every node no valid set may hold.

**Implementation Details:**
- Key calls: `self.graph.forbidden_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.forbidden_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:573 (GeneralizedAdjustmentCriterion.failure_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:373 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `GeneralizedAdjustmentCriterion.back_door_graph`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L550-L557`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L550-L557) (8 LOC)

```python
@cached_property
def back_door_graph(self) -> AncestralGraph
```

**Explanation:** Cached property returning `self.graph.representative_maximal_ancestral_graph.without_causal_first_edges(cause=self.cause, effect=self.effect)`.

**Returns:** `AncestralGraph` — The graph's representative maximal ancestral graph without the edges from the cause into a node on a causal path to the effect.

**Implementation Details:**
- Key calls: `self.graph.representative_maximal_ancestral_graph.without_causal_first_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:577 (GeneralizedAdjustmentCriterion.failure_of)`

#### `GeneralizedAdjustmentCriterion.failure_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L559-L583`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L559-L583) (25 LOC)

```python
def failure_of(self, *, adjustment: AdjustmentSet) -> AdjustmentFailure | None
```

**Explanation:** Evaluates Perkovic et al. (2018)'s generalized adjustment criterion on a candidate `AdjustmentSet` in an `AncestralGraph` (MAG/PAG). It checks in order: (1) any graph-level `precondition_failure`, (2) overlap with `{self.cause, self.effect}`, (3) overlap with `self.forbidden_nodes`, and (4) whether `adjustment.nodes` d-separates `self.cause` from `self.effect` in `self.back_door_graph.directed_graph_with_hidden_causes`, returning an `AdjustmentFailure` reason or `None` if valid.

**Parameters:**
- `adjustment`: `AdjustmentSet` — The nodes to adjust for.

**Returns:** `AdjustmentFailure | None` — Why the set fails the criterion, or, by the member of the same name, why the graph identifies the effect by no set; `None` if the set meets the criterion.

**Implementation Details:**
- Key calls: `self.back_door_graph.directed_graph_with_hidden_causes.is_directionally_separated`, `set`, `AdjustmentFailure`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.failure_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.failure_of`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:377 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:363 (test_some_valid_set_exists_exactly_when_the_constructive_set_is_valid)`

#### `GeneralizedAdjustmentCriterion.identification_without_valid_set`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L585-L592`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L585-L592) (8 LOC)

```python
def identification_without_valid_set(self, *, eligible: set[GraphNode]) -> Identification
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.

**Returns:** `Identification` — A refusal: the parent sets of the cause are no adjustment sets once hidden variables may cause both.

**Implementation Details:**
- Key calls: `UnidentifiedEffect`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.identification_without_valid_set) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.AdjustmentCriterion.identification_without_valid_set`

### Class `AdjustmentSelector`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L599-L742`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L599-L742) | **Decorators:** `@dataclass` | **Class references:** 11 prod, 18 test

Chooses the set of variables to adjust for from a causal graph, and checks a set
declared for it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `EdgeMarkedGraph` | *(required)* | The causal graph. |
| `maximum_adjustment_size` | `int` | `3` | How many variables an adjustment set may hold. |
| `minimum_rows_per_cell` | `int` | `10` | How many training rows a combination of the cause's and the adjustment set's values needs to count as supported. |
| `discretizer` | `Discretizer` | `field(default_factory=Discretizer)` | How the training rows are cut into combinations of values. |

#### `AdjustmentSelector.identify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L626-L669`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L626-L669) (44 LOC)

```python
def identify(self, cause: GraphNode, effect: GraphNode, eligible: set[GraphNode], training_rows: pd.DataFrame | None=None) -> Identification
```

**Explanation:** Selects the optimal valid adjustment set for estimating the causal effect of `cause` on `effect` given `eligible` observable nodes and optional `training_rows`. It constructs the appropriate `AdjustmentCriterion` for `self.graph`, prunes `cause`, `effect`, and `forbidden_nodes` from `eligible`, filters candidate sets via `criterion.failure_of`, delegates to `criterion.identification_without_valid_set` if none are valid, and otherwise discretizes `training_rows` to pick the valid `AdjustmentSet` minimizing `(under_supported_cells, adjustment)`.

**Parameters:**
- `cause`: `GraphNode` — The cause.
- `effect`: `GraphNode` — The effect.
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.
- `training_rows`: `pd.DataFrame | None` = `None` — The rows the model was fitted on, whose support ranks the valid adjustment sets.

**Returns:** `Identification` — The best valid adjustment set; else what the graph's criterion says without one, as `AdjustmentCriterion.identification_without_valid_set` says it.

**Implementation Details:**
- Key calls: `IdentifiedEffect`, `min`, `self.under_supported_cells`, `self.discretize_training_rows`, `criterion.identification_without_valid_set`, `self.candidate_adjustments`, `criterion.failure_of`, `sorted`, `AdjustmentCriterion.from_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:493 (ProbabilisticBackend.adjustment_candidates)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:833 (InvalidDeclaredAdjustmentRepair.identify)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:59 (identification_in)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:329 (test_every_identified_set_is_valid_in_the_true_graph)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:82 (identify)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:211 (test_ranking_the_valid_sets_discretizes_the_training_rows_once)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_learning.py:143 (test_learned_fork_supplies_the_confounder)`

#### `AdjustmentSelector.check_declared`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L671-L688`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L671-L688) (18 LOC)

```python
def check_declared(self, cause: GraphNode, effect: GraphNode, declared: AdjustmentSet) -> IdentifiedEffect
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cause`: `GraphNode` — The cause.
- `effect`: `GraphNode` — The effect.
- `declared`: `AdjustmentSet` — The nodes declared to adjust for.

**Returns:** `IdentifiedEffect` — The declared set, if it meets the graph's criterion.

**Implementation Details:**
- Key calls: `IdentifiedEffect`, `InvalidAdjustmentSet`, `AdjustmentCriterion.from_graph(graph=self.graph, cause=cause, effect=effect).failure_of`, `AdjustmentCriterion.from_graph`
- Raises: `InvalidAdjustmentSet` (If it fails it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:795 (InvalidDeclaredAdjustmentRefusal.identify)`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:249 (test_a_valid_declared_set_is_kept)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:276 (test_a_declared_set_in_a_graph_that_identifies_nothing_is_refused_as_such)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:294 (test_declared_mediator_is_refused)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:304 (test_declared_confounder_is_accepted)`

#### `AdjustmentSelector.candidate_adjustments`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L690-L700`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L690-L700) (11 LOC)

```python
def candidate_adjustments(self, pool: list[GraphNode]) -> list[AdjustmentSet]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `pool`: `list[GraphNode]` — The nodes that may be adjusted for, sorted by name.

**Returns:** `list[AdjustmentSet]` — Every set of at most `maximum_adjustment_size` of them, the smallest first, sets of one size in the order of their sorted names.

**Implementation Details:**
- Key calls: `AdjustmentSet`, `frozenset`, `range`, `itertools.combinations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:651 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:828 (InvalidDeclaredAdjustmentRepair.identify)`

#### `AdjustmentSelector.discretize_training_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L702-L717`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L702-L717) (16 LOC)

```python
def discretize_training_rows(self, *, training_rows: pd.DataFrame | None, nodes: list[GraphNode]) -> pd.DataFrame | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `training_rows`: `pd.DataFrame | None` — The rows the model was fitted on.
- `nodes`: `list[GraphNode]` — The nodes whose columns to discretize.

**Returns:** `pd.DataFrame | None` — The rows' columns of those nodes they have, as levels of `discretizer`; `None` if there are no rows or they have none of those columns.

**Implementation Details:**
- Key calls: `self.discretizer.fit_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:656 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:834 (InvalidDeclaredAdjustmentRepair.identify)`

#### `AdjustmentSelector.under_supported_cells`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L719-L742`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L719-L742) (24 LOC)

```python
def under_supported_cells(self, *, cause: GraphNode, adjustment: AdjustmentSet, levels: pd.DataFrame | None) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cause`: `GraphNode` — The cause.
- `adjustment`: `AdjustmentSet` — The nodes to adjust for.
- `levels`: `pd.DataFrame | None` — The training rows as `discretize_training_rows` discretizes them.

**Returns:** `int` — How many combinations of the cause's and the set's values hold some training rows but fewer than `minimum_rows_per_cell`; nothing if there are no rows, or they lack a column for one of the variables.

**Implementation Details:**
- Key calls: `int`, `((cell_sizes > 0) & (cell_sizes < self.minimum_rows_per_cell)).sum`, `np.bincount`, `np.ravel_multi_index`, `cells.max`, `levels[columns].to_numpy`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:663 (AdjustmentSelector.identify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:842 (InvalidDeclaredAdjustmentRepair.identify)`

### Class `DeclaredAdjustmentPolicy`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L748-L773`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L748-L773) | **Bases:** `Interface` | **Class references:** 4 prod, 2 test

What a causal graph's identification of an effect does with a set of nodes declared
to adjust for.

#### `DeclaredAdjustmentPolicy.identify`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L755-L773`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L755-L773) (19 LOC)

```python
@abstractmethod
def identify(self, selector: AdjustmentSelector, cause: GraphNode, effect: GraphNode, declared: AdjustmentSet, eligible: set[GraphNode], training_rows: pd.DataFrame | None=None) -> Identification
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `selector`: `AdjustmentSelector` — Chooses and checks adjustment sets in the causal graph.
- `cause`: `GraphNode` — The cause.
- `effect`: `GraphNode` — The effect.
- `declared`: `AdjustmentSet` — The nodes declared to adjust for.
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.
- `training_rows`: `pd.DataFrame | None` = `None` — The rows the model was fitted on, whose support ranks the valid adjustment sets.

**Returns:** `Identification` — What the graph says about the effect, given the declared set.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.causal_structure.identification.InvalidDeclaredAdjustmentRefusal.identify`, `krrood.probabilistic_models.causal_structure.identification.InvalidDeclaredAdjustmentRepair.identify`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:484 (ProbabilisticBackend.adjustment_candidates)`

### Class `InvalidDeclaredAdjustmentRefusal`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L777-L795`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L777-L795) | **Bases:** `DeclaredAdjustmentPolicy` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Keeps a declared set that meets the causal graph's adjustment criterion and refuses
any other.

#### `InvalidDeclaredAdjustmentRefusal.identify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L783-L795`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L783-L795) (13 LOC)

```python
def identify(self, selector: AdjustmentSelector, cause: GraphNode, effect: GraphNode, declared: AdjustmentSet, eligible: set[GraphNode], training_rows: pd.DataFrame | None=None) -> Identification
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selector`: `AdjustmentSelector` — Chooses and checks adjustment sets in the causal graph.
- `cause`: `GraphNode` — The cause.
- `effect`: `GraphNode` — The effect.
- `declared`: `AdjustmentSet` — The nodes declared to adjust for.
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.
- `training_rows`: `pd.DataFrame | None` = `None` — The rows the model was fitted on, whose support ranks the valid adjustment sets.

**Returns:** `Identification` — What the graph says about the effect, given the declared set.

**Implementation Details:**
- Key calls: `selector.check_declared`
- Raises: `InvalidAdjustmentSet` (If the declared set fails the criterion.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.DeclaredAdjustmentPolicy.identify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.DeclaredAdjustmentPolicy.identify`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:231 (test_a_declared_set_that_fails_the_criterion_is_refused_with_its_reason)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:374 (test_a_refusal_raises_for_an_invalid_declared_set)`

### Class `InvalidDeclaredAdjustmentRepair`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L799-L865`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L799-L865) | **Bases:** `DeclaredAdjustmentPolicy` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 10 test

Keeps a declared set that meets the causal graph's adjustment criterion, and repairs
any other: of the valid sets, those that drop the fewest declared nodes win,
ranked among themselves as `AdjustmentSelector.identify` ranks its sets.

#### `InvalidDeclaredAdjustmentRepair.identify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L806-L848`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L806-L848) (43 LOC)

```python
def identify(self, selector: AdjustmentSelector, cause: GraphNode, effect: GraphNode, declared: AdjustmentSet, eligible: set[GraphNode], training_rows: pd.DataFrame | None=None) -> Identification
```

**Explanation:** Implements the repair policy for user-declared adjustment sets (`declared`) that may violate a causal graph's adjustment criterion. If `declared` is already valid it returns it directly; otherwise it preserves as many non-forbidden nodes from `declared` (`keepable`) as possible while adding subsets of `addable` eligible nodes, preferring valid repairs minimizing `(dropped_declared_count, under_supported_cells, adjustment)` and falling back to unconstrained `selector.identify` if no repair succeeds.

**Parameters:**
- `selector`: `AdjustmentSelector` — Chooses and checks adjustment sets in the causal graph.
- `cause`: `GraphNode` — The cause.
- `effect`: `GraphNode` — The effect.
- `declared`: `AdjustmentSet` — The nodes declared to adjust for.
- `eligible`: `set[GraphNode]` — The nodes the model can adjust for.
- `training_rows`: `pd.DataFrame | None` = `None` — The rows the model was fitted on, whose support ranks the valid adjustment sets.

**Returns:** `Identification` — What the graph says about the effect, given the declared set.

**Implementation Details:**
- Key calls: `IdentifiedEffect`, `min`, `len`, `selector.under_supported_cells`, `selector.discretize_training_rows`, `selector.identify`, `self.sets_keeping`, `selector.candidate_adjustments`, `criterion.failure_of`, `sorted` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.causal_structure.identification.DeclaredAdjustmentPolicy.identify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.causal_structure.identification.DeclaredAdjustmentPolicy.identify`
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:260 (test_repair_keeps_the_declared_nodes_and_adds_the_confounder)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_generalized_adjustment.py:289 (test_repair_in_a_graph_that_identifies_nothing_refuses)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:332 (test_a_repair_keeps_a_declared_set_as_far_as_the_graph_allows)`, `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:353 (test_a_repair_ranks_its_valid_sets_from_one_discretization)`

#### `InvalidDeclaredAdjustmentRepair.sets_keeping`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L851-L865`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py#L851-L865) (15 LOC)

```python
@staticmethod
def sets_keeping(keepable: list[GraphNode], added: list[AdjustmentSet]) -> list[AdjustmentSet]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keepable`: `list[GraphNode]` — The declared nodes a set may keep.
- `added`: `list[AdjustmentSet]` — The sets of other nodes a set may add.

**Returns:** `list[AdjustmentSet]` — Every combination of some of the keepable nodes with one of the added sets.

**Implementation Details:**
- Key calls: `AdjustmentSet`, `frozenset`, `range`, `len`, `itertools.combinations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:827 (InvalidDeclaredAdjustmentRepair.identify)`
