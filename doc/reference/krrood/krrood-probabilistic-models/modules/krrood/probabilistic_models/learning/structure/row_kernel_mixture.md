[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.row_kernel_mixture`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py) (138 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RowKernelMixture`, a non-parametric `LearningMethod` that builds an equal-weight `SumUnit` over one factorized kernel `ProductUnit` per training row (Gaussian for `Continuous`, symmetric `BinomialDistribution` for `Integer`, and smoothed `SymbolicDistribution` for `Symbolic`), using explicit or Scott's-rule bandwidth scaling.

> **Module docstring:** Fitting a circuit that puts a kernel on every row, so that samples of it lie near the
rows it was fitted on.

## Contents

- **Classes:** [`RowKernelMixture`](#class-rowkernelmixture) (2 methods)

## Classes

### Class `RowKernelMixture`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:L40-L138`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py#L40-L138) | **Bases:** `LearningMethod` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 12 test

Fits an equal mixture of one product of kernels per row, each centred on the row's
value of its variable: a Gaussian for a continuous variable and a symmetric binomial
for an integer, both `bandwidth` times the variable's annotated standard
deviation wide, and for a symbol most of the probability on the row's symbol.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bandwidth` | `float \| None` | `None` | The width of every kernel as a fraction of its variable's standard deviation, and for a symbol the fraction of the way from the row's symbol to all symbols being equally likely; `None` for Scott's rule, the number of rows to the power of ``-1 / (d + 4)` for `d`` variables. |

#### `RowKernelMixture.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:L57-L97`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py#L57-L97) (41 LOC)

```python
@called_positionally
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> ProbabilisticCircuit
```

**Explanation:** Implements `LearningMethod.fit` by constructing a non-parametric kernel density mixture `ProbabilisticCircuit` with one equal-weight (`-log(N)`) `ProductUnit` per row of `data`. Raises `NoRowsToFitError` on empty DataFrames, infers `AnnotatedVariable`s if omitted (or reuses externally supplied annotations so kernel bandwidths reflect broader campaign variance), defaults `bandwidth` to Scott's rule `N^(-1/(d+4))`, and mounts one univariate leaf per column via `self.kernel`.

**Contract (Docstring):** Unlike `LearningMethod.fit`, the variables may be annotated from other
rows than those fitted on, such as every trial of a campaign when fitting on the
successful ones, so that the kernels are as wide as the data varies.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `ProbabilisticCircuit` — The fitted circuit.

**Implementation Details:**
- Key calls: `data.iterrows`, `ProductUnit`, `kernel.add_subcircuit`, `leaf`, `self.kernel`, `mixture.add_subcircuit`, `math.log`, `len`, `SumUnit`, `ProbabilisticCircuit` (+3 more)
- Raises: `NoRowsToFitError` (If the dataframe has no rows.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:225 (TrialModel.registry_near_successes)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:42 (test_samples_lie_near_the_rows_fitted_on)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:62 (test_every_row_gets_a_kernel_of_equal_weight)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:77 (test_kernels_are_as_wide_as_the_annotating_rows_vary)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:92 (test_a_dataframe_without_rows_is_refused)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:146 (test_rows_of_every_variable_type_are_fitted)` (+2 more)

#### `RowKernelMixture.kernel`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:L100-L138`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py#L100-L138) (39 LOC)

```python
@staticmethod
def kernel(*, annotated_variable: AnnotatedVariable, value: Any, bandwidth: float) -> UnivariateDistribution
```

**Explanation:** Builds a single univariate kernel `UnivariateDistribution` centered on `value` with width determined by `bandwidth` and `annotated_variable.standard_deviation`. Returns a `GaussianDistribution` for `Continuous` variables, a symmetric `BinomialDistribution.from_location` for `Integer` variables, and a smoothed `SymbolicDistribution` assigning `1 - spread` to `value` and `spread / (K - 1)` uniformly across all other symbols (where `spread = bandwidth * (K - 1) / K`).

**Parameters:**
- `annotated_variable`: `AnnotatedVariable` — The variable of the kernel, with its standard deviation.
- `value`: `Any` — The row's value of the variable.
- `bandwidth`: `float` — The width of the kernel, as in `bandwidth`.

**Returns:** `UnivariateDistribution` — The kernel of the variable centred on the value.

**Implementation Details:**
- Key calls: `SymbolicDistribution`, `MissingDict`, `hash`, `len`, `list`, `isinstance`, `BinomialDistribution.from_location`, `int`, `GaussianDistribution`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:88 (RowKernelMixture.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:104 (test_an_integer_kernel_is_a_binomial_around_the_row)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:122 (test_a_symbol_kernel_keeps_most_probability_on_the_rows_symbol)`
