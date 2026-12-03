[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.jpt.variables`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py) (138 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 1 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AnnotatedVariable` (attaching empirical mean, standard deviation, minimal distance, Nyga split penalty, minimum samples per quantile, and JPT impurity threshold metadata to a `Variable`) and `infer_variables_from_dataframe`, the widely used cross-package utility that converts pandas DataFrames into annotated random variables.

> **Module docstring:** Variables of joint probability trees, annotated with what learning needs to know about
them.

## Contents

- **Top-Level Functions:** [`infer_variables_from_dataframe`](#infer_variables_from_dataframe)
- **Classes:** [`AnnotatedVariable`](#class-annotatedvariable) (1 methods)

## Top-Level Functions

### `infer_variables_from_dataframe`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:L79-L138`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py#L79-L138) (60 LOC)

```python
def infer_variables_from_dataframe(data: pd.DataFrame, minimal_distance: float=1.0, split_penalty_factor: float=1.0, minimum_samples_per_quantile: int=10, minimum_impurity_improvement: float=0) -> list[AnnotatedVariable]
```

**Explanation:** Inspects every column and dtype of pandas `DataFrame` `data` and builds a corresponding list of `AnnotatedVariable`s carrying JPT/Nyga hyperparameters. Maps integer columns to `Integer` and float columns to `Continuous` (with empirical mean and std), boolean columns to `Symbolic` over `{True, False}`, and object/string columns to `Symbolic` over observed unique values, raising `ValueError` on unsupported dtypes; actively invoked cross-package in `experiments/circuit_learning/methods.py` and `layered_circuit_speed.py`.

**Contract (Docstring):** Infer the variables from a dataframe.

The variables are inferred by the column names and types of the dataframe.

**Parameters:**
- `data`: `pd.DataFrame` — The dataframe to infer the variables from.
- `minimal_distance`: `float` = `1.0` — The minimal distance between two values of the variable.
- `split_penalty_factor`: `float` = `1.0` — The factor on the penalty a split of the Nyga Distributions of the continuous variables has to outweigh in log likelihood.
- `minimum_samples_per_quantile`: `int` = `10` — The minimum number of samples per quantile passed to the Continuous Variables.
- `minimum_impurity_improvement`: `float` = `0` — The minimum impurity improvement for JPT learning.

**Returns:** `list[AnnotatedVariable]` — The inferred variables.

**Implementation Details:**
- Key calls: `zip`, `get_default_value`, `is_integer_dtype`, `data[column].mean`, `data[column].std`, `is_float_dtype`, `is_bool_dtype`, `Set.from_iterable`, `is_string_dtype`, `data[column].unique` (+4 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 7, dynamic: 0, tests: 27)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:640 (JointProbabilityTreeBaseline.learn)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:100 (CorrelatedNormalTreeFactory.learn_circuit)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:227 (TrialModel.registry_near_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:88 (StratifiedLearning.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:52 (GaussianMixtureLearningMethod._variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:310 (JointProbabilityTree.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:74 (RowKernelMixture.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:411 (RelationalProbabilisticCircuit._fit_exchangeable_part)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/circuit_building.py:153 (fit_joint_probability_tree)`, `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:44 (set_up_impurity)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:106 (test_inferred_variables_are_named_after_their_columns)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:115 (test_a_column_of_unknown_type_is_refused)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:123 (test_string_dtype_column_is_treated_as_symbolic)` (+22 more)

## Classes

### Class `AnnotatedVariable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:L24-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py#L24-L76) | **Decorators:** `@dataclass` | **Class references:** 23 prod, 5 test

AnnotatedVariable is a wrapper around the variables that are used in the JPTs.

They consist of an association object and some additional parameters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable that is annotated. |
| `mean` | `float \| None` | `field(default=0)` | Mean of the random variable. |
| `standard_deviation` | `float \| None` | `field(default=1)` | Standard Deviation of the random variable. |
| `minimal_distance` | `float \| None` | `field(default=1.0)` | The minimal distance between two values of the variable. |
| `split_penalty_factor` | `float` | `1.0` | The factor on the penalty a split of the Nyga Distributions has to outweigh in log likelihood. |
| `minimum_samples_per_quantile` | `int \| None` | `field(default=10)` | The minimum number of samples per quantile passed to the Nyga Distributions. |
| `minimum_impurity_improvement` | `float \| None` | `field(default=0)` | The minimum impurity improvement for JPT learning. |
| `maximum_standard_deviation` | `float \| None` | `field(default=None)` | The precision a JPT has to reach for this variable: a node is only split while the standard deviation of some numeric target in it is above that target's maximum.  `None` sets no maximum, so this variable never stops a split. |

#### `AnnotatedVariable.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:L75-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py#L75-L76) (2 LOC)

```python
def __lt__(self, other)
```

**Explanation:** Defines total ordering on `AnnotatedVariable` by delegating to `self.variable < other.variable`, allowing variable lists to be sorted deterministically inside `JointProbabilityTree`.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
