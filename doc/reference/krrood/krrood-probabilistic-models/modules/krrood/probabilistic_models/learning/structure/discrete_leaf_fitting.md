[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.discrete_leaf_fitting`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py) (113 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `DiscreteLeafFitting` to fit Laplace-smoothed `SymbolicDistribution` and `IntegerDistribution` leaves from observed value frequencies inside top-down circuit structure learners.

> **Module docstring:** Leaves of symbolic and integer variables fitted to the frequencies of their values.

## Contents

- **Classes:** [`DiscreteLeafFitting`](#class-discreteleaffitting) (3 methods)

## Classes

### Class `DiscreteLeafFitting`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:L30-L113`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py#L30-L113) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 8 test

Fits the leaf of a symbolic or integer variable to the frequencies of its values,
smoothed by a pseudocount.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pseudocount` | `float` | `0.0` | The count added to every state of a symbolic variable, and to every candidate value of an integer variable. |

#### `DiscreteLeafFitting.smoothed_frequencies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:L42-L59`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py#L42-L59) (18 LOC)

```python
def smoothed_frequencies(self, *, keys: list[int], counts: npt.NDArray[np.int64]) -> MissingDict
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keys`: `list[int]` — The key of every state in the probability table of a distribution.
- `counts`: `npt.NDArray[np.int64]` — How often every state occurs.

**Returns:** `MissingDict` — The smoothed frequency of every state, leaving out the states whose frequency is zero.

**Implementation Details:**
- Key calls: `MissingDict`, `float`, `zip`, `smoothed.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:78 (DiscreteLeafFitting.symbolic_leaf)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:105 (DiscreteLeafFitting.integer_leaf)`

#### `DiscreteLeafFitting.symbolic_leaf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:L61-L84`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py#L61-L84) (24 LOC)

```python
def symbolic_leaf(self, *, circuit: ProbabilisticCircuit, variable: Symbolic, indices: npt.NDArray[np.int64]) -> Unit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `ProbabilisticCircuit` — The circuit the leaf is added to.
- `variable`: `Symbolic` — The variable of the leaf.
- `indices`: `npt.NDArray[np.int64]` — The position in the domain of every value.

**Returns:** `Unit` — The leaf of the smoothed frequencies of the domain elements.

**Implementation Details:**
- Key calls: `leaf`, `SymbolicDistribution`, `self.smoothed_frequencies`, `hash`, `np.bincount`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:472 (JointProbabilityTree.create_leaf_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:710 (LearnSumProductNetwork.leaf_unit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_structure/test_discrete_leaf_fitting.py:31 (test_symbolic_leaf_is_keyed_by_the_hashes_of_the_domain_elements)`, `test/krrood_probabilistic_models_test/test_learning/test_structure/test_discrete_leaf_fitting.py:47 (test_symbolic_leaf_gives_every_state_its_smoothed_frequency)`, `test/krrood_probabilistic_models_test/test_learning/test_structure/test_discrete_leaf_fitting.py:67 (test_unsmoothed_leaf_leaves_out_unseen_states)`

#### `DiscreteLeafFitting.integer_leaf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py:L86-L113`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/discrete_leaf_fitting.py#L86-L113) (28 LOC)

```python
def integer_leaf(self, *, circuit: ProbabilisticCircuit, variable: Integer, values: npt.NDArray[np.float64], candidates: npt.NDArray[np.float64]) -> Unit
```

**Explanation:** Fits an `IntegerDistribution` leaf inside `circuit` for `variable` over observed `values` and sorted support `candidates`. Counts occurrences via `np.bincount(np.searchsorted(candidates, values), minlength=len(candidates))`, applies Laplace/pseudocount smoothing via `self.smoothed_frequencies`, and mounts the distribution as a `leaf`.

**Parameters:**
- `circuit`: `ProbabilisticCircuit` — The circuit the leaf is added to.
- `variable`: `Integer` — The variable of the leaf.
- `values`: `npt.NDArray[np.float64]` — The values of the variable.
- `candidates`: `npt.NDArray[np.float64]` — The sorted values that can get a probability, every one of the values among them.

**Returns:** `Unit` — The leaf of the smoothed frequencies of the candidates.

**Implementation Details:**
- Key calls: `leaf`, `IntegerDistribution`, `self.smoothed_frequencies`, `int`, `np.bincount`, `np.searchsorted`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:481 (JointProbabilityTree.create_leaf_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:718 (LearnSumProductNetwork.leaf_unit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_structure/test_discrete_leaf_fitting.py:87 (test_integer_leaf_gives_every_candidate_its_smoothed_frequency)`
