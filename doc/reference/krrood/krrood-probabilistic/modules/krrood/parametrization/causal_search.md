[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.causal_search`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py) (188 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 6 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides immutable-style result and coordination dataclasses for interventional causal search in `ProbabilisticBackend`: `CauseEffectVariables` pairs cause candidates with the single effect variable and per-cause backdoor adjustment sets; `ScoredIntervention` captures each candidate's best-region interventional probability and narrowed circuit; and `CandidateAdjustment`, `AdjustmentCandidates`, `RegionRange`, and `InterventionalRange` represent partial-identification bounds across candidate adjustment sets (IDA-style ranges).

> **Module docstring:** The results of searching for the intervention on a cause that best explains an effect.

## Contents

- **Classes:** [`CauseEffectVariables`](#class-causeeffectvariables) (0 methods), [`ScoredIntervention`](#class-scoredintervention) (0 methods), [`CandidateAdjustment`](#class-candidateadjustment) (0 methods), [`AdjustmentCandidates`](#class-adjustmentcandidates) (1 methods), [`RegionRange`](#class-regionrange) (0 methods), [`InterventionalRange`](#class-interventionalrange) (0 methods)

## Classes

### Class `CauseEffectVariables`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L25-L54`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L25-L54) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The cause candidates and effect variable a `cause` search resolves to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_variables` | `list[krrood.random_events.variable.Variable]` | *(required)* | The variable(s) a `cause` intervention is searched over.  When there is more than one, each is tried independently -- there is no joint, multi-variable intervention -- and the one with the highest `krrood.parametrization.causal_search.ScoredIntervention.effect_probability_given_region` becomes the primary cause: the candidate whose own best region gives the highest `P(effect \| do(cause in best_region))`. |
| `effect_variable` | `krrood.random_events.variable.Variable` | *(required)* | The variable a `causes_effect(...)` condition declares as the effect. |
| `adjustment_variables_by_cause` | `dict[krrood.random_events.variable.Variable, list[krrood.random_events.variable.Variable]]` | *(required)* | Per cause candidate, the variables its interventional search adjusts for (Pearl's backdoor-criterion adjustment set): those marked `confounder` and those a learned causal structure chose for the candidate, empty for a candidate with neither. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ScoredIntervention`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L58-L85`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L58-L85) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 3 test

One cause candidate's best-region search result, scored for comparison against the
other candidates when a query has more than one `cause` field.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_variable` | `krrood.random_events.variable.Variable` | *(required)* | The candidate cause variable this result is for. |
| `effect_probability_given_region` | `float` | *(required)* | The interventional probability that the effect holds, given this variable is restricted to its best region.  Comparable across candidates whatever share of their domain the region covers: the higher one is the better explanation. |
| `narrowed_circuit` | `ProbabilisticCircuitRepresentation` | *(required)* | The interventional joint, truncated to the effect condition and this candidate's best region -- what the query samples from if this candidate turns out to be the primary cause.  Of the circuit type the causal circuit was read from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CandidateAdjustment`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L89-L98`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L89-L98) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

One set of a query's variables that the effect of a cause may be identified by
adjusting for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[krrood.random_events.variable.Variable]` | *(required)* | The variables to adjust for. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AdjustmentCandidates`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L102-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L102-L135) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

What a learned causal structure says one cause candidate adjusts for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_variable` | `krrood.random_events.variable.Variable` | *(required)* | The cause candidate. |
| `identification` | `Identification` | *(required)* | What the structure says about the effect of the cause. |
| `adjustments` | `list[CandidateAdjustment]` | *(required)* | Each set the effect may be identified by adjusting for: the one chosen set if the effect is identified, one per candidate if it is partially identified, none if it is not identified. |

#### `AdjustmentCandidates.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L125-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L125-L135) (11 LOC)

```python
@property
def variables(self) -> list[krrood.random_events.variable.Variable]
```

**Explanation:** Read-only property returning `list(dict.fromkeys((variable for adjustment in self.adjustments for variable in adjustment.variables)))`.

**Returns:** `list[krrood.random_events.variable.Variable]` — The variables of every candidate, each once, in order of first use.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:222 (ProbabilisticBackend.sample_bindings)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:252 (ProbabilisticBackend.compute_log_likelihood)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:385 (ProbabilisticBackend.choose_adjustment_sets)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:561 (ProbabilisticBackend.interventional_range)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:597 (ProbabilisticBackend._range_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:642 (ProbabilisticBackend._probability_within)` (+2 more)

### Class `RegionRange`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L139-L158`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L139-L158) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The effect's probability under an intervention setting the cause to one region,
across every candidate adjustment set.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_region` | `Event` | *(required)* | The region of the cause. |
| `lowest_effect_probability` | `float` | *(required)* | The lowest probability of the effect across the candidates. |
| `highest_effect_probability` | `float` | *(required)* | The highest probability of the effect across the candidates. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InterventionalRange`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py:L162-L188`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py#L162-L188) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The range an effect's interventional probability lies in, per region of one cause,
when the learned causal structure identifies it only up to a few candidate
adjustment sets.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_variable` | `krrood.random_events.variable.Variable` | *(required)* | The cause. |
| `candidate_adjustments` | `list[CandidateAdjustment]` | *(required)* | The candidate adjustment sets the range is taken across. |
| `includes_no_effect` | `bool` | *(required)* | Whether the range also takes in the effect's probability without any intervention, since in some graph the structure stands for the cause does not cause it at all. |
| `regions` | `list[RegionRange]` | *(required)* | The range per region of the cause. |

*No methods defined directly on this class (pure data/enum/marker class).*
