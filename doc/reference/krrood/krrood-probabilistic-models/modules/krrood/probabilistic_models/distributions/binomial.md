[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.binomial`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py) (208 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BinomialDistribution` and `TruncatedBinomialDistribution` as subclasses of `IntegerDistribution` over shifted binomial counts (`offset` + successes in `number_of_trials` with `success_probability`). Supports symmetric construction from location and standard deviation (`from_location`), exact PMF derivation over allowed values, and truncation to arbitrary composite integer sets.

> **Module docstring:** The binomial distribution of an integer variable.

## Contents

- **Classes:** [`BinomialDistribution`](#class-binomialdistribution) (8 methods), [`TruncatedBinomialDistribution`](#class-truncatedbinomialdistribution) (2 methods)

## Classes

### Class `BinomialDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L28-L172`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L28-L172) | **Bases:** `IntegerDistribution` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 27 test

The distribution of `offset` plus the number of successes in
`number_of_trials` independent trials that each succeed with
`success_probability`.

Its `probabilities` follow from these parameters and cannot be given.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_trials` | `int` | *(required)* | How many trials are counted. |
| `success_probability` | `float` | *(required)* | The probability of each trial to succeed. |
| `offset` | `int` | `0` | The value of no success. |
| `probabilities` | `MissingDict` | `field(init=False, default_factory=lambda: MissingDict(float))` | The probability of every value the distribution can take, see `probabilities_from_parameters`. |

#### `BinomialDistribution.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L60-L69`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L60-L69) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `self.probabilities_from_parameters`, `SuccessProbabilityOutsideUnitIntervalError`
- Raises: `SuccessProbabilityOutsideUnitIntervalError` (If the success probability is not within [0, 1].)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.__post_init__`

#### `BinomialDistribution.probabilities_from_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L71-L92`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L71-L92) (22 LOC)

```python
def probabilities_from_parameters(self) -> MissingDict
```

**Explanation:** Implementation defined in source.

**Returns:** `MissingDict` — The probability of every one of the `allowed_values` that the distribution can take.

**Implementation Details:**
- Key calls: `MissingDict`, `probabilities.items`, `sum`, `probabilities.values`, `math.comb`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:69 (BinomialDistribution.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:154 (BinomialDistribution.apply_translation)`

#### `BinomialDistribution.from_location`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L95-L112`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L95-L112) (18 LOC)

```python
@classmethod
def from_location(cls, *, variable: Integer, location: int, standard_deviation: float) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Integer` — The variable the distribution is over.
- `location`: `int` — The value the distribution is symmetric around.
- `standard_deviation`: `float` — About how far the values spread around it.

**Returns:** `Self` — The symmetric binomial distribution around the location whose standard deviation comes closest to the one given, a single value where that is below a half.

**Implementation Details:**
- Key calls: `cls`, `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:118 (RowKernelMixture.kernel)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:58 (test_a_distribution_around_a_location_is_centred_on_it_and_spread_as_asked)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:74 (test_a_distribution_narrower_than_a_half_is_a_single_value)`

#### `BinomialDistribution.allowed_values`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L115-L120`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L115-L120) (6 LOC)

```python
@property
def allowed_values(self) -> Interval
```

**Explanation:** Read-only property returning `closed(self.offset, self.offset + self.number_of_trials)`.

**Returns:** `Interval` — The values the distribution may take, those from `offset` to `offset` plus `number_of_trials`.

**Implementation Details:**
- Key calls: `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 2)
- Overridden by: `krrood.probabilistic_models.distributions.binomial.TruncatedBinomialDistribution.allowed_values`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:76 (BinomialDistribution.probabilities_from_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:143 (BinomialDistribution.log_conditional_of_composite_set)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:196 (TruncatedBinomialDistribution.allowed_values)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:121 (test_a_truncated_distribution_is_a_truncated_binomial)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:155 (test_truncating_twice_restricts_to_both_events)`

#### `BinomialDistribution.log_conditional_of_composite_set`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L122-L146`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L122-L146) (25 LOC)

```python
def log_conditional_of_composite_set(self, *, event: AbstractCompositeSet) -> LogTruncation[TruncatedBinomialDistribution]
```

**Explanation:** Conditions a `BinomialDistribution` on an integer `AbstractCompositeSet` (`event`) and returns a `LogTruncation[TruncatedBinomialDistribution]`. It sums the probability mass of values in `self.probabilities` that fall inside `event`, returning `LogTruncation.impossible()` if the mass is zero, and otherwise constructs a `TruncatedBinomialDistribution` with `truncation_interval=self.allowed_values & event` paired with `math.log(probability)`.

**Contract (Docstring):** Like `DiscreteDistribution.log_conditional_of_composite_set`, but the
result is the binomial distribution truncated to its allowed values in the
event.

**Parameters:**
- `event`: `AbstractCompositeSet` — The values to keep.

**Returns:** `LogTruncation[TruncatedBinomialDistribution]` — The distribution restricted to the values of the event and renormalized, and the log-probability of the event; impossible where the event has none.

**Implementation Details:**
- Key calls: `LogTruncation`, `TruncatedBinomialDistribution`, `math.log`, `LogTruncation.impossible`, `sum`, `self.probabilities.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_conditional_of_composite_set) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_conditional_of_composite_set`

#### `BinomialDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L148-L154`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L148-L154) (7 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, int]) -> None
```

**Explanation:** Like `IntegerDistribution.apply_translation`, by moving the
`offset`.

**Parameters:**
- `translation`: `dict[Variable, int]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.offset`, `self.probabilities`
- Key calls: `self.probabilities_from_parameters`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_translation`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Overridden by: `krrood.probabilistic_models.distributions.binomial.TruncatedBinomialDistribution.apply_translation`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:208 (TruncatedBinomialDistribution.apply_translation)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:212 (test_a_translation_moves_the_offset_and_the_probabilities)`

#### `BinomialDistribution.apply_scaling`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L156-L163`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L156-L163) (8 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, int]) -> None
```

**Explanation:** Unlike `IntegerDistribution.apply_scaling`, a binomial distribution cannot
be scaled in place, since the scaled one is no binomial distribution.

**Parameters:**
- `scaling`: `dict[Variable, int]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `UndefinedOperationError`
- Raises: `UndefinedOperationError` (Always.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_scaling, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_scaling`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:227 (test_a_scaled_or_fitted_binomial_is_refused)`

#### `BinomialDistribution.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L165-L172`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L165-L172) (8 LOC)

```python
def fit(self, *, data: npt.NDArray) -> Self
```

**Explanation:** Unlike `IntegerDistribution.fit`, the frequencies of the data are no
binomial distribution.

**Parameters:**
- `data`: `npt.NDArray` — The data.

**Returns:** `Self` — The fitted distribution

**Implementation Details:**
- Key calls: `UndefinedOperationError`
- Raises: `UndefinedOperationError` (Always.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.fit`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:229 (test_a_scaled_or_fitted_binomial_is_refused)`

### Class `TruncatedBinomialDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L179-L208`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L179-L208) | **Bases:** `BinomialDistribution` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 8 test

A binomial distribution restricted to some of its values and renormalized, as
truncating a `BinomialDistribution` to an event gives it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `truncation_interval` | `Interval` | *(required)* | The values the distribution is restricted to. |

#### `TruncatedBinomialDistribution.allowed_values`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L191-L196`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L191-L196) (6 LOC)

```python
@property
def allowed_values(self) -> Interval
```

**Explanation:** Like `BinomialDistribution.allowed_values`, only those in the
`truncation_interval`.

**Returns:** `Interval` — The values the distribution may take, those from `offset` to `offset` plus `number_of_trials`.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.allowed_values`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:582 (TruncatedBinomialLayer.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:121 (test_a_truncated_distribution_is_a_truncated_binomial)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:155 (test_truncating_twice_restricts_to_both_events)`

#### `TruncatedBinomialDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:L198-L208`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py#L198-L208) (11 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, int]) -> None
```

**Explanation:** Like `BinomialDistribution.apply_translation`, moving the
`truncation_interval` with the `offset`.

**Parameters:**
- `translation`: `dict[Variable, int]`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.truncation_interval`
- Key calls: `super().apply_translation`, `super`, `singleton`, `Interval`, `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.binomial.BinomialDistribution.apply_translation, krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_translation, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.apply_translation`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.apply_translation`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:169 (test_a_translated_truncated_distribution_moves_its_values)`
