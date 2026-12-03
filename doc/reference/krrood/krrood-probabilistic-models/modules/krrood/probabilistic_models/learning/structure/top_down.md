[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.top_down`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py) (86 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides the iterative worklist framework `SubcircuitToLearn` and `TopDownStructureLearning[SubcircuitToLearnType]` shared by `JointProbabilityTree` and `LearnSumProductNetwork` to expand pending data slices into inner units and leaves without Python recursion depth limits.

> **Module docstring:** Structure learning top down: the rows and variables of a circuit are split into units
until what remains is fitted by leaves.

## Contents

- **Classes:** [`SubcircuitToLearn`](#class-subcircuittolearn) (1 methods), [`TopDownStructureLearning`](#class-topdownstructurelearning) (2 methods)

## Classes

### Class `SubcircuitToLearn`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py:L25-L48`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py#L25-L48) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 4 test

A part of the data that a subcircuit still has to be learned for, and where that
subcircuit attaches in the circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `InnerUnit \| None` | `None` | The unit the subcircuit becomes a child of, `None` for the root of the circuit. |
| `logarithmic_weight` | `float \| None` | `None` | The logarithm of the weight of the edge from a sum parent, `None` below a product. |

#### `SubcircuitToLearn.attach`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py:L41-L48`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py#L41-L48) (8 LOC)

```python
def attach(self, *, unit: Unit) -> Unit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `unit`: `Unit` — The unit learned for this part of the data.

**Returns:** `Unit` — The unit, added as a child of `parent`.

**Implementation Details:**
- Key calls: `self.parent.add_subcircuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:359 (JointProbabilityTree.expand)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:626 (LearnSumProductNetwork.expand)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:634 (LearnSumProductNetwork.expand)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:646 (LearnSumProductNetwork.expand)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:655 (LearnSumProductNetwork.expand)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_structure/test_top_down.py:94 (test_attach_adds_the_unit_below_a_sum_parent_with_its_weight)`, `test/krrood_probabilistic_models_test/test_learning/test_structure/test_top_down.py:107 (test_attach_without_parent_leaves_the_unit_a_root)`

### Class `TopDownStructureLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py:L58-L86`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py#L58-L86) | **Bases:** `Generic[SubcircuitToLearnType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Learns the structure of a circuit top down: every subcircuit still to learn is
either split into further subcircuits to learn or fitted by a leaf.

#### `TopDownStructureLearning.learn_structure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py:L66-L74`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py#L66-L74) (9 LOC)

```python
def learn_structure(self, *, root: SubcircuitToLearnType) -> None
```

**Explanation:** Expands the subcircuits to learn, starting at the root, until none is left.

**Parameters:**
- `root`: `SubcircuitToLearnType` — The whole data the circuit is learned for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `pending.extend`, `self.expand`, `pending.pop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:329 (JointProbabilityTree.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:612 (LearnSumProductNetwork.build_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_structure/test_top_down.py:76 (test_learning_expands_every_subcircuit_until_none_is_left)`

#### `TopDownStructureLearning.expand`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py:L77-L86`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py#L77-L86) (10 LOC)

```python
@abstractmethod
def expand(self, *, subcircuit_to_learn: SubcircuitToLearnType) -> list[SubcircuitToLearnType]
```

**Explanation:** Adds the unit learned for a part of the data to the circuit.

**Parameters:**
- `subcircuit_to_learn`: `SubcircuitToLearnType` — The part of the data.

**Returns:** `list[SubcircuitToLearnType]` — The parts of the data below the unit that still need a subcircuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.jpt.jpt.JointProbabilityTree.expand`, `krrood.probabilistic_models.learning.structure.learn_sum_product_network.learn_sum_product_network.LearnSumProductNetwork.expand`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/top_down.py:74 (TopDownStructureLearning.learn_structure)`
