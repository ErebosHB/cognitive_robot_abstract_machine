[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.query_results`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py) (188 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 9 classes, 0 top-level functions, 8 total functions/methods (5 active, 3 test-only, 0 unreferenced)

## Overview

Defines structured dataclass return types for probabilistic inference queries: mode containers (`AbstractMode`, `Mode`, `LogMode`, `UnivariateLogMode`), generic posterior base `AbstractPosterior[DistributionType]`, interval truncation results (`Truncation`, `LogTruncation`), and point-conditioning results (`Conditioning`, `LogConditioning`), each supporting `.impossible()` sentinels and `.exponentiated()` conversion from log space.

> **Module docstring:** The results of mode, truncation and conditioning queries.

## Contents

- **Classes:** [`AbstractMode`](#class-abstractmode) (0 methods), [`Mode`](#class-mode) (0 methods), [`LogMode`](#class-logmode) (1 methods), [`UnivariateLogMode`](#class-univariatelogmode) (0 methods), [`AbstractPosterior`](#class-abstractposterior) (1 methods), [`Truncation`](#class-truncation) (1 methods), [`LogTruncation`](#class-logtruncation) (2 methods), [`Conditioning`](#class-conditioning) (1 methods), [`LogConditioning`](#class-logconditioning) (2 methods)

## Classes

### Class `AbstractMode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L27-L35`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L27-L35) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

The most likely events of a model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `event` | `Event` | *(required)* | The set of most likely points. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Mode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L39-L47`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L39-L47) | **Bases:** `AbstractMode` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 4 test

The most likely events of a model and their likelihood.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `likelihood` | `float` | *(required)* | The likelihood of every point in `event`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LogMode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L51-L65`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L51-L65) | **Bases:** `AbstractMode` | **Decorators:** `@dataclass` | **Class references:** 23 prod, 3 test

The most likely events of a model and their log-likelihood.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_likelihood` | `float` | *(required)* | The log-likelihood of every point in `event`. |

#### `LogMode.exponentiated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L61-L65`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L61-L65) (5 LOC)

```python
def exponentiated(self) -> Mode
```

**Explanation:** Implementation defined in source.

**Returns:** `Mode` — This mode with its likelihood instead of its log-likelihood.

**Implementation Details:**
- Key calls: `Mode`, `float`, `np.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:196 (ProbabilisticModel.mode)`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:44 (test_an_exponentiated_log_mode_keeps_its_event_and_has_the_likelihood)`

### Class `UnivariateLogMode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L69-L82`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L69-L82) | **Decorators:** `@dataclass` | **Class references:** 16 prod, 0 test

The most likely values of a univariate distribution and their log-likelihood.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `assignment` | `AbstractCompositeSet` | *(required)* | The set of most likely values of the variable. |
| `log_likelihood` | `float` | *(required)* | The log-likelihood of every value in `assignment`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AbstractPosterior`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L89-L104`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L89-L104) | **Bases:** `Generic[DistributionType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

A model restricted to evidence, P(* | evidence), and how likely that evidence is.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `DistributionType \| None` | *(required)* | The distribution given the evidence, or *None* if the evidence is impossible. |

#### `AbstractPosterior.impossible`

- **Kind:** `abstract_classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L101-L104`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L101-L104) (4 LOC)

```python
@classmethod
@abstractmethod
def impossible(cls) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Self` — The posterior given evidence that cannot occur.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.query_results.Truncation.impossible`, `krrood.probabilistic_models.query_results.LogTruncation.impossible`, `krrood.probabilistic_models.query_results.Conditioning.impossible`, `krrood.probabilistic_models.query_results.LogConditioning.impossible`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:102 (test_every_impossible_posterior_has_no_distribution)`

### Class `Truncation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L111-L123`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L111-L123) | **Bases:** `AbstractPosterior[DistributionType]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 8 test

A model truncated to an event, P(* | event), and the probability of that event.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `probability` | `float` | *(required)* | The probability of the event. |

#### `Truncation.impossible`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L122-L123`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L122-L123) (2 LOC)

```python
@classmethod
def impossible(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The posterior given evidence that cannot occur.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.query_results.AbstractPosterior.impossible`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:64 (test_an_impossible_truncation_has_no_distribution_and_no_probability)`, `test/krrood_probabilistic_models_test/test_query_results.py:73 (test_an_impossible_log_truncation_has_no_distribution_and_no_log_probability)`, `test/krrood_probabilistic_models_test/test_query_results.py:102 (test_every_impossible_posterior_has_no_distribution)`, `test/krrood_probabilistic_models_test/test_query_results.py:119 (test_truncating_a_model_to_an_impossible_event_has_no_distribution)`

### Class `LogTruncation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L127-L145`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L127-L145) | **Bases:** `AbstractPosterior[DistributionType]` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 4 test

A model truncated to an event, P(* | event), and the log-probability of that event.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_probability` | `float` | *(required)* | The log-probability of the event. |

#### `LogTruncation.impossible`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L138-L139`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L138-L139) (2 LOC)

```python
@classmethod
def impossible(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The posterior given evidence that cannot occur.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (25 sites) (cross-pkg: 0, intra-pkg: 25, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.query_results.AbstractPosterior.impossible`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:136 (BinomialDistribution.log_conditional_of_composite_set)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:157 (ContinuousDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:200 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:450 (DiscreteDistribution.log_conditional_of_composite_set)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:508 (SymbolicDistribution.log_conditional_of_composite_set)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:730 (DiracDeltaDistribution.log_conditional_from_simple_interval_if_not_singleton)` (+19 more)
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:70 (test_an_impossible_log_truncation_has_no_distribution_and_no_log_probability)`, `test/krrood_probabilistic_models_test/test_query_results.py:102 (test_every_impossible_posterior_has_no_distribution)`

#### `LogTruncation.exponentiated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L141-L145`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L141-L145) (5 LOC)

```python
def exponentiated(self) -> Truncation[DistributionType]
```

**Explanation:** Implementation defined in source.

**Returns:** `Truncation[DistributionType]` — This truncation with the probability instead of the log-probability.

**Implementation Details:**
- Key calls: `Truncation`, `float`, `np.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:239 (ProbabilisticModel.truncated)`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:49 (test_an_exponentiated_log_truncation_has_the_probability)`, `test/krrood_probabilistic_models_test/test_query_results.py:73 (test_an_impossible_log_truncation_has_no_distribution_and_no_log_probability)`

### Class `Conditioning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L152-L165`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L152-L165) | **Bases:** `AbstractPosterior[DistributionType]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 5 test

A model conditioned on a partial point, P(* | point), and the likelihood of that
point.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `likelihood` | `float` | *(required)* | The likelihood of the point. |

#### `Conditioning.impossible`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L164-L165`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L164-L165) (2 LOC)

```python
@classmethod
def impossible(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The posterior given evidence that cannot occur.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.query_results.AbstractPosterior.impossible`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:77 (test_an_impossible_conditioning_has_no_distribution_and_no_likelihood)`, `test/krrood_probabilistic_models_test/test_query_results.py:86 (test_an_impossible_log_conditioning_has_no_distribution_and_no_log_likelihood)`, `test/krrood_probabilistic_models_test/test_query_results.py:102 (test_every_impossible_posterior_has_no_distribution)`

### Class `LogConditioning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L169-L188`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L169-L188) | **Bases:** `AbstractPosterior[DistributionType]` | **Decorators:** `@dataclass` | **Class references:** 32 prod, 4 test

A model conditioned on a partial point, P(* | point), and the log-likelihood of that
point.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_likelihood` | `float` | *(required)* | The log-likelihood of the point. |

#### `LogConditioning.impossible`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L181-L182`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L181-L182) (2 LOC)

```python
@classmethod
def impossible(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The posterior given evidence that cannot occur.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.query_results.AbstractPosterior.impossible`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:175 (ContinuousDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:341 (TruncatedMultivariateGaussianDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1611 (ProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:687 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:691 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:701 (LayeredProbabilisticCircuit.log_conditional_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:83 (test_an_impossible_log_conditioning_has_no_distribution_and_no_log_likelihood)`, `test/krrood_probabilistic_models_test/test_query_results.py:102 (test_every_impossible_posterior_has_no_distribution)`

#### `LogConditioning.exponentiated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L184-L188`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py#L184-L188) (5 LOC)

```python
def exponentiated(self) -> Conditioning[DistributionType]
```

**Explanation:** Implementation defined in source.

**Returns:** `Conditioning[DistributionType]` — This conditioning with the likelihood instead of the log-likelihood.

**Implementation Details:**
- Key calls: `Conditioning`, `float`, `np.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:264 (ProbabilisticModel.conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_query_results.py:55 (test_an_exponentiated_log_conditioning_has_the_likelihood)`, `test/krrood_probabilistic_models_test/test_query_results.py:86 (test_an_impossible_log_conditioning_has_no_distribution_and_no_log_likelihood)`
