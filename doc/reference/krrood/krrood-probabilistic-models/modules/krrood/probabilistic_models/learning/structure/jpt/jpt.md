[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.jpt.jpt`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py) (680 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 21 total functions/methods (21 active, 0 test-only, 0 unreferenced)

## Overview

Implements `JointProbabilityTree` and `RowRangeToLearn` (building on `TopDownStructureLearning` and Cython-compiled `Impurity`) to learn deterministic tree-structured `ProbabilisticCircuit`s over heterogeneous continuous, symbolic, and integer DataFrames. Recursively splits sample ranges to minimize target variance/Gini impurity, fits Nyga uniform histograms (`NygaInduction`) or smoothed discrete leaves while enforcing disjoint sibling supports, and supports full JSON round-tripping.

> **Module docstring:** Joint probability trees, learned by splitting the data where the variables become most
independent.

## Contents

- **Classes:** [`RowRangeToLearn`](#class-rowrangetolearn) (0 methods), [`JointProbabilityTree`](#class-jointprobabilitytree) (21 methods)

## Classes

### Class `RowRangeToLearn`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L51-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L51-L76) | **Bases:** `SubcircuitToLearn` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A range of the training rows, in the order the impurity sorts them in, that still
has to be split or fitted by a leaf.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `npt.NDArray[np.float64]` | *(required)* | The preprocessed training rows. |
| `start` | `int` | *(required)* | The position in `JointProbabilityTree.indices` of the first row of the range. |
| `end` | `int` | *(required)* | The position in `JointProbabilityTree.indices` after the last row of the range. |
| `depth` | `int` | *(required)* | The number of splits above the range. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointProbabilityTree`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L80-L680`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L80-L680) | **Bases:** `LearningMethod`, `SubclassJSONSerializer`, `TopDownStructureLearning[RowRangeToLearn]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 50 test

Class that implements the JPT learning algorithm for probabilistic circuits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotated_variables` | `tuple[AnnotatedVariable, ...]` | `field(default_factory=tuple)` | The variables from initialization, sorted.  Since variables will be overwritten as soon as the model is learned, we need to store the variables from initialization here.  Left empty when the variables are only known at `fit` time. |
| `targets` | `Iterable[Variable] \| None` | `field(default=None)` | The variables to optimize for. |
| `features` | `Iterable[Variable] \| None` | `field(default=None)` | The variables that are used to craft criteria. |
| `minimum_samples_per_leaf` | `int \| float` | `field(default=1)` | The minimum number of samples to create another sum node.  If this is smaller than one, it will be reinterpreted as fraction w. r. t. the number of samples total. |
| `minimum_impurity_improvement` | `float` | `field(default=0.0)` | The minimum impurity improvement to create another sum node. |
| `maximum_leaves` | `int \| float` | `field(default=float('inf'))` | The maximum number of leaves. |
| `maximum_depth` | `int \| float` | `field(default=float('inf'))` | The maximum depth of the tree. |
| `dependencies` | `VariableMap \| None` | `field(default=None)` | The dependencies between the variables. |
| `probabilistic_circuit` | `ProbabilisticCircuit` | `field(init=False)` | The probabilistic circuit the result will appear in. |
| `total_samples` | `int` | `field(default=1)` | The total amount of samples that were used to fit the model. |
| `indices` | `np.ndarray \| None` | `field(default=None)` | The indices of the samples that were used to fit the model. |
| `impurity` | `Impurity \| None` | `field(default=None)` | The impurity object that is used to calculate the best split. |
| `keep_sample_indices` | `bool` | `field(default=False)` | Rather to store the sample indices in the leaves or not. |
| `root` | `SumUnit \| None` | `field(default=None)` | The root of the circuit that will be learned. |

#### `JointProbabilityTree.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L167-L176`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L167-L176) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook for `JointProbabilityTree` that sorts `self.annotated_variables`, resolves `self.targets` and `self.features` via `set_targets_and_features`, defaults `self.dependencies` to full feature-to-all-targets mappings when unspecified, and initializes an empty `ProbabilisticCircuit`.

**Implementation Details:**
- Mutates state: `self.annotated_variables`, `self.dependencies`, `self.probabilistic_circuit`
- Key calls: `ProbabilisticCircuit`, `VariableMap`, `list`, `self.set_targets_and_features`, `tuple`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JointProbabilityTree.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L179-L183`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L179-L183) (5 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Property returning the sorted tuple of underlying `Variable` instances extracted from `self.annotated_variables`.

**Returns:** `tuple[Variable, ...]`

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (14 sites) (cross-pkg: 0, intra-pkg: 14, dynamic: 16, tests: 51)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:216 (JointProbabilityTree.set_targets_and_features)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:209 (JointProbabilityTree.set_targets_and_features)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:206 (JointProbabilityTree.set_targets_and_features)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:205 (JointProbabilityTree.set_targets_and_features)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:237 (JointProbabilityTree.numeric_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:260 (JointProbabilityTree.symbolic_variables)` (+8 more)
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:284 (test_variable_dependencies_to_json)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:402 (whole_domain)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:428 (test_truncation_to_an_interval_holds_all_mass_inside_it)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:431 (test_truncation_to_an_interval_holds_all_mass_inside_it)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:446 (test_univariate_marginal)` (+46 more)

#### `JointProbabilityTree.set_targets_and_features`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L185-L221`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L185-L221) (37 LOC)

```python
def set_targets_and_features(self, targets: Iterable[Variable] | None, features: Iterable[Variable] | None) -> None
```

**Explanation:** Resolves the `targets` and `features` variable tuples of a `JointProbabilityTree`: if neither is specified, both default to all `self.variables`; if only one is supplied, the other is assigned its sorted set complement within `self.variables`; if both are supplied, both are stored as sorted deduplicated tuples.

**Contract (Docstring):** Set the targets and features of the model.

If only one of them is provided, the other is set as the complement of the
provided one. If none are provided, both of them are set as the variables of the
model. If both are provided, they are taken as given.

**Parameters:**
- `targets`: `Iterable[Variable] | None` — The targets of the model.
- `features`: `Iterable[Variable] | None` — The features of the model.

**Returns:** `None` — None

**Implementation Details:**
- Mutates state: `self.features`, `self.targets`
- Key calls: `tuple`, `sorted`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:169 (JointProbabilityTree.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:313 (JointProbabilityTree.fit)`

#### `JointProbabilityTree.minimum_samples_leaf`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L224-L231`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L224-L231) (8 LOC)

```python
@property
def minimum_samples_leaf(self)
```

**Explanation:** The minimum number of samples to create another sum node.

**Implementation Details:**
- Key calls: `math.ceil`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:351 (JointProbabilityTree.expand)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:502 (JointProbabilityTree.construct_impurity)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:609 (JointProbabilityTree.empty_copy)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:213 (test_fit_has_at_most_one_leaf_per_minimal_number_of_samples)`

#### `JointProbabilityTree.numeric_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L234-L239`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L234-L239) (6 LOC)

```python
@property
def numeric_variables(self)
```

**Explanation:** Property returning all `Continuous` and `Integer` variables among `self.variables`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:524 (JointProbabilityTree.construct_impurity)`

#### `JointProbabilityTree.numeric_targets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L242-L247`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L242-L247) (6 LOC)

```python
@property
def numeric_targets(self)
```

**Explanation:** Property returning all `Continuous` and `Integer` variables among `self.targets`, used to set up Cython impurity computation for numeric target variance reduction.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:508 (JointProbabilityTree.construct_impurity)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:551 (JointProbabilityTree.construct_impurity)`

#### `JointProbabilityTree.numeric_features`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L250-L255`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L250-L255) (6 LOC)

```python
@property
def numeric_features(self)
```

**Explanation:** Property returning all `Continuous` and `Integer` variables among `self.features` eligible for threshold splits during JPT induction.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:530 (JointProbabilityTree.construct_impurity)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:560 (JointProbabilityTree.construct_impurity)`

#### `JointProbabilityTree.symbolic_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L258-L261`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L258-L261) (4 LOC)

```python
@property
def symbolic_variables(self)
```

**Explanation:** Property returning all `Symbolic` variables among `self.variables`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:523 (JointProbabilityTree.construct_impurity)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:544 (JointProbabilityTree.construct_impurity)`

#### `JointProbabilityTree.symbolic_targets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L264-L265`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L264-L265) (2 LOC)

```python
@property
def symbolic_targets(self)
```

**Explanation:** Property returning all `Symbolic` variables present in `self.targets`, used to configure categorical Gini impurity calculations in the Cython `Impurity` splitter.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:516 (JointProbabilityTree.construct_impurity)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:521 (JointProbabilityTree.construct_impurity)`

#### `JointProbabilityTree.symbolic_features`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L268-L271`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L268-L271) (4 LOC)

```python
@property
def symbolic_features(self)
```

**Explanation:** Property returning all `Symbolic` variables present in `self.features` eligible for categorical split predicates during JPT structure learning.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:538 (JointProbabilityTree.construct_impurity)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:565 (JointProbabilityTree.construct_impurity)`

#### `JointProbabilityTree.preprocess_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L273-L292`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L273-L292) (20 LOC)

```python
def preprocess_data(self, data: pd.DataFrame) -> np.ndarray
```

**Explanation:** Preprocess the data to be used in the model.

**Parameters:**
- `data`: `pd.DataFrame` — The data to preprocess.

**Returns:** `np.ndarray` — The preprocessed data.

**Implementation Details:**
- Key calls: `enumerate`, `isinstance`, `column.apply`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:319 (JointProbabilityTree.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:49 (set_up_impurity)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:144 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:191 (test_leaf_node_splits_continuous_variables_with_their_split_penalty)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:314 (test_leaves_stay_deterministic_when_data_is_denser_than_tolerance)`

#### `JointProbabilityTree.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L294-L339`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L294-L339) (46 LOC)

```python
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> ProbabilisticCircuit
```

**Explanation:** Fits a `JointProbabilityTree` to pandas `DataFrame` `data` and returns the resulting deterministic rustworkx `ProbabilisticCircuit`. Infers `AnnotatedVariable`s when none were provided, resets `probabilistic_circuit` with a root `SumUnit`, preprocesses columns into a contiguous float matrix, initializes `self.indices` and the Cython `Impurity` engine via `construct_impurity()`, and drives iterative splitting with `self.learn_structure`. Actively used cross-package in `experiments/circuit_learning/methods.py` and `layered_circuit_speed.py`.

**Contract (Docstring):** Fit the model to the data, into a circuit of its own.

**Parameters:**
- `data`: `pd.DataFrame` — The data to fit the model to.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The annotated variables to fit over, replacing the ones given at initialization, with all of them as targets and features. `None` keeps the initialized ones, or infers them from the data if none were given at initialization either.

**Returns:** `ProbabilisticCircuit` — The fitted model.

**Implementation Details:**
- Mutates state: `self.annotated_variables`, `self.dependencies`, `self.impurity`, `self.indices`, `self.probabilistic_circuit`, `self.root`, `self.total_samples`
- Key calls: `self.learn_structure`, `RowRangeToLearn`, `len`, `self.impurity.setup`, `self.construct_impurity`, `np.ascontiguousarray`, `np.arange`, `self.preprocess_data`, `SumUnit`, `ProbabilisticCircuit` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 2, tests: 18)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:643 (JointProbabilityTreeBaseline.learn)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:103 (CorrelatedNormalTreeFactory.learn_circuit)`
- Test references: `test/krrood_probabilistic_models_test/circuit_building.py:156 (fit_joint_probability_tree)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:203 (test_fit_without_an_improving_split_is_one_leaf)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:211 (test_fit_has_at_most_one_leaf_per_minimal_number_of_samples)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:244 (test_the_leaves_of_a_tree_partition_its_training_rows)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:269 (test_every_training_row_is_likely_under_the_fitted_tree)` (+13 more)

#### `JointProbabilityTree.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L341-L379`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L341-L379) (39 LOC)

```python
def expand(self, *, subcircuit_to_learn: RowRangeToLearn) -> list[RowRangeToLearn]
```

**Explanation:** Implements `TopDownStructureLearning.expand` for a `RowRangeToLearn` slice `[start, end)`. Computes the optimal split gain via `self.impurity.compute_best_split(start, end)` unless `depth >= maximum_depth` or `number_of_samples < 2 * minimum_samples_leaf`; if gain does not exceed `minimum_impurity_improvement`, it creates and attaches a factorized leaf via `create_leaf_node` (passing complement rows `other_rows` to prevent support overlap and optionally saving `sample_indices`), otherwise it returns left and right child `RowRangeToLearn` slices weighted by `log(child_size / total_rows)`.

**Inherited Contract (`krrood.probabilistic_models.learning.structure.top_down.TopDownStructureLearning.expand`):** Adds the unit learned for a part of the data to the circuit.

**Parameters:**
- `subcircuit_to_learn`: `RowRangeToLearn` — The part of the data.

**Returns:** `list[RowRangeToLearn]` — The parts of the data below the unit that still need a subcircuit.

**Implementation Details:**
- Key calls: `RowRangeToLearn`, `float`, `np.log`, `len`, `np.concatenate`, `subcircuit_to_learn.attach`, `self.create_leaf_node`, `self.impurity.compute_best_split`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.top_down.TopDownStructureLearning.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.top_down.TopDownStructureLearning.expand`

#### `JointProbabilityTree.leaf_support`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L382-L419`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L382-L419) (38 LOC)

```python
@staticmethod
def leaf_support(own_values: np.ndarray, other_values: np.ndarray, tolerance_at_extremes: float) -> SimpleInterval
```

**Explanation:** Computes the widest safe continuous `SimpleInterval` around `own_values` (`[min, max]` widened by up to `tolerance_at_extremes`) that does not overlap any sample in `other_values`. If a point in `other_values` lies closer than `tolerance_at_extremes` below `own_lower` or above `own_upper`, the interval is tightened to an open bound at that nearest exterior point so sibling JPT leaves remain strictly disjoint and the circuit remains deterministic.

**Contract (Docstring):** The largest span around the range of `own_values` that stays clear of
`other_values`, widened by at most `tolerance_at_extremes` on each side.

Passed as the `support` of the `NygaInduction` fit for a leaf, so that
widening that leaf's support for a variable to account for float
instabilities cannot cross into a sibling leaf's raw data for the same
variable - which would break the determinism of the tree the leaves are
mounted into. Considering only the nearest point on each side, rather than
every point in `other_values`, is sufficient because the widening cannot
reach further than `tolerance_at_extremes` in the first place.

**Parameters:**
- `own_values`: `np.ndarray` — The values of one continuous variable, for the rows of the leaf under construction.
- `other_values`: `np.ndarray` — The values of that variable, for every row outside that leaf.
- `tolerance_at_extremes`: `float` — The widening to apply where `other_values` leaves enough room for it.

**Returns:** `SimpleInterval` — The allowed support.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `len`, `above.min`, `float`, `below.max`, `own_values.min`, `own_values.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:450 (JointProbabilityTree.create_leaf_node)`

#### `JointProbabilityTree.create_leaf_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L421-L494`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L421-L494) (74 LOC)

```python
def create_leaf_node(self, *, data: npt.NDArray[np.float64], other_data: npt.NDArray[np.float64] | None=None) -> ProductUnit
```

**Explanation:** Constructs a fully decomposable `ProductUnit` modeling all `self.annotated_variables` independently over the leaf partition `data`. Fits `NygaInduction` histograms for `Continuous` variables (clamped via `leaf_support` when `other_data` is given and capping single-point `DiracDeltaDistribution`s by `1 / minimal_distance`), `DiscreteLeafFitting().symbolic_leaf` for `Symbolic`, and `DiscreteLeafFitting().integer_leaf` for `Integer`, raising `UnsupportedStructureVariableError` for other types.

**Contract (Docstring):** Create a fully decomposable product node from a 2D data array.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The preprocessed data to use for training.
- `other_data`: `npt.NDArray[np.float64] | None` = `None` — The preprocessed data of every row that does not belong to this leaf, used to keep continuous variables' fitted supports from overlapping a sibling leaf's data. If not given, no such reservation is made.

**Returns:** `ProductUnit` — The leaf node.

**Implementation Details:**
- Key calls: `enumerate`, `isinstance`, `NygaInduction`, `self.leaf_support`, `distribution.fit`, `self.probabilistic_circuit.mount`, `result.add_subcircuit`, `DiscreteLeafFitting().symbolic_leaf`, `DiscreteLeafFitting`, `data[:, index].astype` (+5 more)
- Raises: `UnsupportedStructureVariableError` (If a variable is neither continuous, symbolic nor an integer.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:360 (JointProbabilityTree.expand)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:144 (test_leaf_node_has_a_distribution_per_variable)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:182 (test_leaf_node_of_a_variable_without_leaf_distribution_is_refused)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:192 (test_leaf_node_splits_continuous_variables_with_their_split_penalty)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:319 (test_leaves_stay_deterministic_when_data_is_denser_than_tolerance)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:322 (test_leaves_stay_deterministic_when_data_is_denser_than_tolerance)`

#### `JointProbabilityTree.construct_impurity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L496-L591`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L496-L591) (96 LOC)

```python
def construct_impurity(self) -> Impurity
```

**Explanation:** Packs all JPT target/feature index arrays, symbolic domain cardinalities, numeric target maximum variances (`maximum_standard_deviation**2`), per-feature minimum impurity improvements, and integer-indexed `dependencies` maps into an `Impurity` object implemented in Cython for fast split search.

**Contract (Docstring):** Construct the impurity object to be used in the model.

An impurity object is used to calculate the best split.

**Returns:** `Impurity`

**Implementation Details:**
- Key calls: `Impurity`, `self.dependencies.items`, `self.variables.index`, `dict`, `np.array`, `len`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:326 (JointProbabilityTree.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_impurity.py:47 (set_up_impurity)`

#### `JointProbabilityTree._variable_dependencies_to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L593-L602`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L593-L602) (10 LOC)

```python
def _variable_dependencies_to_json(self) -> dict[str, list[str]]
```

**Explanation:** Convert the variable dependencies to a json compatible format.

The result maps variable names to lists of variable names.

**Returns:** `dict[str, list[str]]` — Returns `{variable.name: [dependency.name for dependency in dependencies] for variable, dependencies in self.dependencies.items()}`.

**Implementation Details:**
- Key calls: `self.dependencies.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:627 (JointProbabilityTree.to_json)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:285 (test_variable_dependencies_to_json)`

#### `JointProbabilityTree.empty_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L604-L614`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L604-L614) (11 LOC)

```python
def empty_copy(self)
```

**Explanation:** Creates an unfitted clone of this `JointProbabilityTree` preserving its `annotated_variables`, `targets`, `features`, `dependencies`, and stopping hyperparameters (`minimum_samples_per_leaf`, `minimum_impurity_improvement`, `maximum_depth`) with a fresh empty circuit.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:771 (SumUnit.mount_with_interaction_terms)`

#### `JointProbabilityTree.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L616-L630`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L616-L630) (15 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `to_json`, `self._variable_dependencies_to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `JointProbabilityTree._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L633-L672`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L633-L672) (40 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Deserializes a `JointProbabilityTree` from a JSON dictionary by reconstructing `AnnotatedVariable`s via `from_json`, indexing variables by name to rebuild `targets`, `features`, and `dependencies` (`VariableMap`), instantiating the tree with its saved hyperparameters, and restoring `total_samples` and `probabilistic_circuit` via `from_json`.

**Inherited Contract (`krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `from_json`, `cls`, `VariableMap`, `data['dependencies'].items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `JointProbabilityTree.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:L674-L680`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py#L674-L680) (7 LOC)

```python
def __eq__(self, other: Self)
```

**Explanation:** Compares two `JointProbabilityTree` instances for structural configuration equality by checking identical class and equal `variables`, `targets`, and `features` tuples.

**Parameters:**
- `other`: `Self`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
