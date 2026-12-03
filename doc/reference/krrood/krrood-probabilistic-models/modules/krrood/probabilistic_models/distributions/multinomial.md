[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.multinomial`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py) (291 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 19 total functions/methods (16 active, 1 test-only, 2 unreferenced)

## Overview

Implements `MultinomialDistribution`, a full joint probability table represented as an N-dimensional NumPy tensor indexed by a tuple of `Symbolic` variables. Supports exact marginalization, conditioning, mode finding (`log_mode`), sampling, and conversion into a deterministic decomposable `ProbabilisticCircuit` via `as_probabilistic_circuit`.

> **Module docstring:** The multinomial distribution, a joint probability table over several discrete variables.

## Contents

- **Classes:** [`MultinomialDistribution`](#class-multinomialdistribution) (19 methods)

## Classes

### Class `MultinomialDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L35-L291`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L35-L291) | **Bases:** `ProbabilisticModel`, `DataclassDeepcopyMixin` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 14 test

A multinomial distribution over symbolic random variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution_variables` | `tuple[Symbolic, ...]` | *(required)* | The variables of the distribution. |
| `probabilities` | `npt.NDArray \| None` | `field(default=None)` | The probability mass function.  The dimensions correspond to the variables in the same order. The first dimension indexes over the first variable and so on. If no probabilities are provided in the constructor, the probabilities are initialized with ones. |

#### `MultinomialDistribution.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L54-L62`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L54-L62) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook for `MultinomialDistribution` that derives the expected tensor `shape` from the cardinalities of `variable.domain.simple_sets` for each variable in `self.variables`. When `self.probabilities` is `None` it initializes a uniform probability tensor of that shape; otherwise it validates shape agreement and raises `ShapeMismatchError` on mismatch.

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `ShapeMismatchError`, `np.ones`, `self.probabilities.sum`, `tuple`, `len`
- Raises: `ShapeMismatchError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultinomialDistribution.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L65-L66`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L65-L66) (2 LOC)

```python
@property
def variables(self) -> tuple[Symbolic, ...]
```

**Explanation:** Property returning the tuple of `Symbolic` variables (`tuple(self.distribution_variables)`) in axis order matching the dimensions of `self.probabilities`. Heavily used across marginalization, conditioning, and circuit conversion.

**Returns:** `tuple[Symbolic, ...]`

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (18 sites) (cross-pkg: 0, intra-pkg: 18, dynamic: 1, tests: 8)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:55 (MultinomialDistribution.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:62 (MultinomialDistribution.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:80 (MultinomialDistribution.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:79 (MultinomialDistribution.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:99 (MultinomialDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:107 (MultinomialDistribution.log_mode)` (+12 more)
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:155 (test_a_deep_copy_of_a_model_shares_its_variables)`, `test/krrood_probabilistic_models_test/test_copying.py:165 (test_a_deep_copy_of_a_circuit_shares_variables_across_its_leaves)`, `test/krrood_probabilistic_models_test/test_copying.py:192 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:139 (test_marginal_is_normalized)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:226 (test_truncation)` (+3 more)

#### `MultinomialDistribution.support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L69-L70`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L69-L70) (2 LOC)

```python
@property
def support(self) -> Event
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `Event` — The support of the model.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support`

#### `MultinomialDistribution.sample`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L72-L73`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L72-L73) (2 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`

#### `MultinomialDistribution.marginal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L75-L89`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L75-L89) (15 LOC)

```python
def marginal(self, variables: Iterable[Symbolic]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`):** Calculate the marginal distribution of a set of variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Symbolic]` — The variables to calculate the marginal distribution on.

**Returns:** `Self` — The marginal distribution over the variables.

**Implementation Details:**
- Key calls: `result.normalize`, `MultinomialDistribution`, `np.sum`, `tuple`, `self.variables.index`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:137 (test_marginal_is_normalized)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:143 (test_marginal)`

#### `MultinomialDistribution.log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L91-L115`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L91-L115) (25 LOC)

```python
def log_mode(self) -> LogMode
```

**Explanation:** Finds all maximum-probability joint assignments of a `MultinomialDistribution` by locating every tensor index equal to `np.max(self.probabilities)` via `.nonzero()`. For each maximizing index tuple it maps integer positions back through each variable's `domain.hash_map.values()` into a `SimpleEvent`, unions all ties with `|=`, and returns `LogMode(mode, np.log(likelihood))`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`):** Calculate the mode of the model.

Check the documentation of `mode` for more information.

**Returns:** `LogMode` — The mode and its log-likelihood.

**Implementation Details:**
- Key calls: `LogMode`, `np.log`, `SimpleEvent.from_data({variable: hash_map_variable_values[variable][value] for variable, value in zip(self.variables, in`, `SimpleEvent.from_data`, `zip`, `list`, `variable.domain.hash_map.values`, `np.transpose`, `np.asarray(self.probabilities == likelihood).nonzero`, `np.asarray` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`

#### `MultinomialDistribution.log_conditional`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L117-L121`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L117-L121) (5 LOC)

```python
def log_conditional(self, point: dict[Variable, Any]) -> LogConditioning[Self]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`):** Calculate the conditioned distribution P(*| point) and the probability of the
event. Check the documentation of `conditional` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `dict[Variable, Any]` — A partial point to calculate the conditioned distribution on.

**Returns:** `LogConditioning[Self]` — The conditioned distribution and the log-likelihood of the point.

**Implementation Details:**
- Key calls: `LogConditioning`, `self.log_truncated`, `event.as_composite_set`, `event.fill_missing_variables`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`

#### `MultinomialDistribution.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L123-L135`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L123-L135) (13 LOC)

```python
def __eq__(self, other: Self) -> bool
```

**Explanation:** Compare self with other and return the boolean result.

Two discrete random variables are equal only if the probability mass functions
are equal and the order of dimensions are equal.

**Parameters:**
- `other`: `Self`

**Returns:** `bool` — Returns `isinstance(other, self.__class__) and self.variables == other.variables and (self.probabilities.shape == other.probabilities.shape) and np.allclose(self.probabilities, other.probab`.

**Implementation Details:**
- Key calls: `isinstance`, `np.allclose`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultinomialDistribution.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L137-L140`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L137-L140) (4 LOC)

```python
def __str__(self)
```

**Explanation:** Formats a `MultinomialDistribution` as `P(<var1, var2, ...>): \n` followed by the NumPy string representation of its joint probability array `self.probabilities`.

**Implementation Details:**
- Key calls: `'P({}): \n'.format`, `', '.join`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultinomialDistribution.to_tabulate`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L142-L160`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L142-L160) (19 LOC)

```python
def to_tabulate(self) -> list[list[str]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[list[str]]` — a pretty table of the distribution.

**Implementation Details:**
- Key calls: `np.concatenate((events, self.probabilities.reshape(-1, 1)), axis=1).tolist`, `np.concatenate`, `self.probabilities.reshape`, `list`, `itertools.product`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:119 (test_table_has_a_header_and_a_row_per_assignment)`

#### `MultinomialDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L162-L164`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L162-L164) (3 LOC)

```python
def probability_of_simple_event(self, event: SimpleEvent) -> float
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`):** Calculate the probability of a simple event.

The event belongs to the class of marginal queries.

> **Note:** You can read more about queries of this class in Definition 11 in :cite:p:`choi2020probabilistic`
    or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=8aEGIqmoDTiUR2u6&t=1089>`_.
    :cite:p:`youtube2020probabilistic`

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `SimpleEvent` — The event.

**Returns:** `float` — The probability of the event.

**Implementation Details:**
- Key calls: `self.probabilities[np.ix_(*indices)].sum`, `np.ix_`, `self.indices_from_simple_event`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`

#### `MultinomialDistribution.log_likelihood`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L166-L167`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L166-L167) (2 LOC)

```python
def log_likelihood(self, *, events: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`):** Calculate the log-likelihood of an event.

Check the documentation of `likelihood` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `npt.NDArray` — The full evidence event with shape (#events, #variables)

**Returns:** `npt.NDArray` — The log-likelihood of the event with shape (#events).

**Implementation Details:**
- Key calls: `np.log`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:189 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_copying.py:196 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`

#### `MultinomialDistribution.log_truncated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L169-L183`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L169-L183) (15 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`):** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[Self]` — The truncated distribution and the log-probability of the event.

**Implementation Details:**
- Key calls: `LogTruncation`, `np.log`, `result.normalize`, `MultinomialDistribution`, `LogTruncation.impossible`, `probabilities.sum`, `self.probabilities_from_simple_event`, `np.zeros_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:120 (MultinomialDistribution.log_conditional)`

#### `MultinomialDistribution.indices_from_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L185-L202`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L185-L202) (18 LOC)

```python
def indices_from_simple_event(self, event: SimpleEvent) -> tuple[list[int], ...]
```

**Explanation:** Calculate the indices that can be used to access the underlying probability
array from a simple event.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.

**Returns:** `tuple[list[int], ...]` — The indices.

**Implementation Details:**
- Key calls: `tuple`, `hash_map_variable_keys[variable].index`, `hash`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:163 (MultinomialDistribution.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:211 (MultinomialDistribution.probabilities_from_simple_event)`

#### `MultinomialDistribution.probabilities_from_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L204-L214`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L204-L214) (11 LOC)

```python
def probabilities_from_simple_event(self, event: SimpleEvent) -> npt.NDArray
```

**Explanation:** Calculate the probabilities array for a simple event.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.

**Returns:** `npt.NDArray` — The array of probabilities that apply to this event.

**Implementation Details:**
- Key calls: `np.zeros_like`, `np.ix_`, `self.indices_from_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:175 (MultinomialDistribution.log_truncated)`

#### `MultinomialDistribution.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L216-L221`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L216-L221) (6 LOC)

```python
def normalize(self)
```

**Explanation:** Normalize the distribution inplace.

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:88 (MultinomialDistribution.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:182 (MultinomialDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:290 (MultinomialDistribution.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:132 (test_normalize)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:186 (test_likelihood)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:201 (test_probability)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:233 (test_as_probabilistic_circuit_keeps_every_probability)`

#### `MultinomialDistribution.as_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L223-L267`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L223-L267) (45 LOC)

```python
def as_probabilistic_circuit(self) -> SumUnit
```

**Explanation:** Compiles a `MultinomialDistribution` into an equivalent deterministic, decomposable rustworkx `ProbabilisticCircuit` rooted at a `SumUnit`. It iterates over the Cartesian product of all discrete variable states via `itertools.product`, creates one `ProductUnit` per joint state containing one-hot `SymbolicDistribution` leaves for every variable, evaluates the state's probability via `self.likelihood`, and attaches each product unit with weight `np.log(probability)`.

**Contract (Docstring):** Convert this distribution to a probabilistic circuit.

A deterministic sum unit with decomposable children is used to describe every
state. The size of the circuit is equal to the size of `self.probabilities`.

**Returns:** `SumUnit` — The distribution as a probabilistic circuit.

**Implementation Details:**
- Key calls: `itertools.product`, `list`, `range`, `len`, `ProductUnit`, `zip`, `MissingDict`, `hash`, `SymbolicDistribution`, `product_unit.add_subcircuit` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:177 (BayesianNetwork.as_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:120 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:234 (test_as_probabilistic_circuit_keeps_every_probability)`

#### `MultinomialDistribution.encode_full_evidence_event`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L269-L278`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L269-L278) (10 LOC)

```python
def encode_full_evidence_event(self, event: Iterable) -> list[int]
```

**Explanation:** Encode a full evidence event into a list of integers.

**Parameters:**
- `event`: `Iterable` — The event to encode.

**Returns:** `list[int]` — The encoded event.

**Implementation Details:**
- Key calls: `variable.encode`, `zip`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultinomialDistribution.fit`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L280-L291`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py#L280-L291) (12 LOC)

```python
def fit(self, data: npt.NDArray) -> Self
```

**Explanation:** Fit the distribution to the data.

**Parameters:**
- `data`: `npt.NDArray` — The data to fit the distribution to.

**Returns:** `Self` — The fitted distribution.

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `self.normalize`, `tuple`, `uniques.astype`, `np.unique`, `np.zeros_like`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
