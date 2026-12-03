[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.progressive.expectation_maximization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py) (95 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (1 active, 1 test-only, 0 unreferenced)

## Overview

Implements `ProgressiveExpectationMaximization` to train a single `CircuitColumn` of a `ProgressiveProbabilisticCircuit` via EM while freezing earlier task columns, updating the column's `sample_count`, and reweighting the global root across tasks.

> **Module docstring:** Expectation maximization that learns one column of a progressive probabilistic circuit
at a time.

## Contents

- **Classes:** [`ProgressiveExpectationMaximization`](#class-progressiveexpectationmaximization) (2 methods)

## Classes

### Class `ProgressiveExpectationMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:L28-L95`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py#L28-L95) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 17 test

Expectation maximization for one column of a progressive probabilistic circuit.

It is ordinary expectation maximization restricted to the units of the column, so
the earlier columns stay unchanged while the column learns how much to reuse them
through its edges to them. While the column is learned, the root gives it the whole
weight, so it is trained as the only model of its task. Afterwards the root weights
every column by its share of all rows the columns were learned from.

> **Warning:**

    Later columns read from earlier ones, so learning an earlier column again also
    changes the later columns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `progressive_circuit` | `ProgressiveProbabilisticCircuit` | *(required)* | The circuit whose columns are learned. |
| `expectation_maximization` | `ExpectationMaximization` | `field(default_factory=ExpectationMaximization)` | The expectation maximization the parameters of a column are learned with. |

#### `ProgressiveExpectationMaximization.learn`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:L56-L84`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py#L56-L84) (29 LOC)

```python
def learn(self, data: SampleArray, column: CircuitColumn, iterations: int=1) -> list[float]
```

**Explanation:** Trains the parameters of one task `column` in `self.progressive_circuit` on `data` for `iterations` EM epochs while leaving all earlier task columns frozen. Validates registration via `validate_column`, restricts the circuit root solely to `column` (`restrict_root_to`), invokes `self.expectation_maximization.learn` on `self.learnable_units(column)`, updates `column.sample_count = len(data)`, and restores sample-count-proportional root weights via `weight_root_by_sample_count()`.

**Contract (Docstring):** Learn the parameters of a column.

**Parameters:**
- `data`: `SampleArray` — One row per sample, columns ordered like the circuit's variables.
- `column`: `CircuitColumn` — The column to learn.
- `iterations`: `int` = `1` — Number of expectation maximization iterations.

**Returns:** `list[float]` — The average log-likelihood of the rows under the column before every iteration.

**Implementation Details:**
- Key calls: `self.progressive_circuit.weight_root_by_sample_count`, `len`, `self.expectation_maximization.learn`, `self.progressive_circuit.restrict_root_to`, `self.learnable_units`, `np.asarray`, `self.progressive_circuit.validate_column`
- Raises: `UnregisteredColumnError` (If the column belongs to another progressive circuit.); `UnsupportedLeafDistributionError` (If the column has a leaf that cannot be learned.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (20 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 20)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:454 (test_learn_fits_gaussian_leaf_to_data_of_single_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:477 (test_learn_floors_gaussian_variance_at_minimum_gaussian_variance)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:501 (test_learn_fits_symbolic_leaf_to_data_of_single_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:516 (test_learn_increases_likelihood)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:532 (test_learning_new_column_leaves_earlier_column_unchanged)` (+15 more)

#### `ProgressiveExpectationMaximization.learnable_units`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:L86-L95`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py#L86-L95) (10 LOC)

```python
def learnable_units(self, column: CircuitColumn) -> LearnableUnits
```

**Explanation:** Collect the units whose parameters learning a column updates.

**Parameters:**
- `column`: `CircuitColumn` — The column to learn.

**Returns:** `LearnableUnits` — The sum and leaf units of the column.

**Implementation Details:**
- Key calls: `LearnableUnits.from_units`, `self.progressive_circuit.units_of`
- Raises: `UnsupportedLeafDistributionError` (If the column has a leaf that cannot be learned.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:77 (ProgressiveExpectationMaximization.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:435 (test_learnable_units_are_column_units)`
