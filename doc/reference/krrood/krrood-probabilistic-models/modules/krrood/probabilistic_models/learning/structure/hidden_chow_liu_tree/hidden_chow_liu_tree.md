[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py) (475 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 7 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Implements Hidden Chow-Liu Tree (HCLT, Liu & Van den Broeck 2021) tensorized circuit construction via `ChowLiuTree`, `UniformWeightRange`, `GaussianParameters`, `InitialParameters`, `RandomInitialParameters`, `CountedParameters`, and `HiddenChowLiuTree`. Builds a maximum-spanning tree from pairwise mutual information and compiles bottom-up `ProductLayer`/`SumLayer` latent transitions directly into a `LayeredProbabilisticCircuit`.

> **Module docstring:** Hidden Chow-Liu tree circuits of :cite:`liu2021tractable`: a Chow-Liu tree
:cite:`chow1968approximating` over the variables whose every variable is replaced by a
latent variable with a fixed number of states that the observed variable hangs below.

## Contents

- **Classes:** [`ChowLiuTree`](#class-chowliutree) (1 methods), [`UniformWeightRange`](#class-uniformweightrange) (1 methods), [`GaussianParameters`](#class-gaussianparameters) (0 methods), [`InitialParameters`](#class-initialparameters) (4 methods), [`RandomInitialParameters`](#class-randominitialparameters) (4 methods), [`CountedParameters`](#class-countedparameters) (4 methods), [`HiddenChowLiuTree`](#class-hiddenchowliutree) (1 methods)

## Classes

### Class `ChowLiuTree`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L65-L97`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L65-L97) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

The spanning tree over the variables that maximizes the summed pairwise mutual
information, rooted at the first variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parents` | `VariableIndices` | *(required)* | The parent of every variable, `-1` for the root. |
| `order` | `VariableIndices` | *(required)* | The variables in breadth-first order from the root, parents before children. |

#### `ChowLiuTree.from_mutual_information`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L82-L97`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L82-L97) (16 LOC)

```python
@classmethod
def from_mutual_information(cls, *, mutual_information: npt.NDArray[np.float64]) -> ChowLiuTree
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mutual_information`: `npt.NDArray[np.float64]` — The symmetric matrix of pairwise mutual information.

**Returns:** `ChowLiuTree` — The maximum spanning tree of the complete graph weighted by it.

**Implementation Details:**
- Key calls: `cls`, `parents.astype`, `order.astype`, `np.where`, `breadth_first_order`, `minimum_spanning_tree`, `np.fill_diagonal`, `mutual_information.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:426 (HiddenChowLiuTree.build_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:59 (test_chow_liu_tree_joins_the_most_dependent_pairs)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:84 (test_chow_liu_tree_of_a_chain_is_the_chain_rooted_at_the_first_variable)`

### Class `UniformWeightRange`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L104-L127`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L104-L127) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The interval unnormalized initial weights are drawn uniformly from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lowest` | `float` | `0.1` | The lowest weight, above zero so that no state or transition starts impossible. |
| `highest` | `float` | `1.0` | The highest weight. |

#### `UniformWeightRange.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L119-L127`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L119-L127) (9 LOC)

```python
def sample(self, *, random_number_generator: np.random.Generator, shape: tuple[int, ...]) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `random_number_generator`: `np.random.Generator` — The source of the weights.
- `shape`: `tuple[int, ...]` — The shape of the weights.

**Returns:** `npt.NDArray[np.float64]` — Weights drawn uniformly from the interval.

**Implementation Details:**
- Key calls: `random_number_generator.uniform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:254 (RandomInitialParameters.symbolic_probabilities)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:277 (RandomInitialParameters.transition_weights)`

### Class `GaussianParameters`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L131-L144`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L131-L144) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The location and scale of the Gaussian of a variable under every latent state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `location` | `npt.NDArray[np.float64]` | *(required)* | The mean under every latent state. |
| `scale` | `npt.NDArray[np.float64]` | *(required)* | The standard deviation under every latent state. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InitialParameters`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L148-L221`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L148-L221) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The parameters a hidden Chow-Liu tree circuit starts from: one input distribution of
every variable and one transition from every parent's latent state to every child's.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables of the circuit, one per column of the data. |
| `data` | `npt.NDArray[np.float64]` | *(required)* | The rows, encoded as the circuits read them. |
| `hidden_states` | `int` | *(required)* | The number of states of every latent variable. |

#### `InitialParameters.input_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L169-L196`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L169-L196) (28 LOC)

```python
def input_layer(self, *, variable_index: int) -> Layer
```

**Explanation:** Constructs the tensorized input layer of `self.hidden_states` univariate components for variable `variable_index` inside an HCLT circuit. Returns a `SymbolicLayer` with dense log-probability table for `Symbolic` variables, a `GaussianLayer` with initial locations and log-scales for `Continuous` variables, or raises `UnsupportedStructureVariableError` for unsupported types.

**Parameters:**
- `variable_index`: `int` — The index of the variable.

**Returns:** `Layer` — One input distribution of the variable per state of its latent variable.

**Implementation Details:**
- Key calls: `UnsupportedStructureVariableError`, `isinstance`, `self.gaussian_parameters`, `GaussianLayer`, `np.log`, `SymbolicLayer`, `np.arange`, `len`, `DenseProbabilityTable`, `self.symbolic_probabilities` (+1 more)
- Raises: `UnsupportedStructureVariableError` (If the variable is neither symbolic nor continuous.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:452 (HiddenChowLiuTree.build_circuit)`

#### `InitialParameters.symbolic_probabilities`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L199-L204`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L199-L204) (6 LOC)

```python
@abstractmethod
def symbolic_probabilities(self, *, variable_index: int) -> npt.NDArray[np.float64]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `variable_index`: `int` — The index of a symbolic variable.

**Returns:** `npt.NDArray[np.float64]` — The probability of every state of the variable under every latent state, shape (#hidden states, #states).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.RandomInitialParameters.symbolic_probabilities`, `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.CountedParameters.symbolic_probabilities`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:185 (InitialParameters.input_layer)`

#### `InitialParameters.gaussian_parameters`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L207-L211`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L207-L211) (5 LOC)

```python
@abstractmethod
def gaussian_parameters(self, *, variable_index: int) -> GaussianParameters
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `variable_index`: `int` — The index of a continuous variable.

**Returns:** `GaussianParameters` — The Gaussian of the variable under every latent state.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.RandomInitialParameters.gaussian_parameters`, `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.CountedParameters.gaussian_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:190 (InitialParameters.input_layer)`

#### `InitialParameters.transition_weights`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L214-L221`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L214-L221) (8 LOC)

```python
@abstractmethod
def transition_weights(self, *, parent: int | None, child: int) -> DenseEdgeValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `parent`: `int | None` — The index of the parent variable, `None` for the root.
- `child`: `int` — The index of the child variable.

**Returns:** `DenseEdgeValues` — The unnormalized weight of every state of the child's latent variable given every state of the parent's, shape (#hidden states or 1 for the root, #hidden states).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.RandomInitialParameters.transition_weights`, `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.CountedParameters.transition_weights`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:463 (HiddenChowLiuTree.build_circuit)`

### Class `RandomInitialParameters`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L225-L280`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L225-L280) | **Bases:** `InitialParameters` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Random initial parameters: categorical probabilities and transition weights drawn
from `weight_range` and normalized, Gaussians centered at random values of
their column with the column's standard deviation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seed` | `int` | *(required)* | The seed of the parameters. |
| `weight_range` | `UniformWeightRange` | `field(default_factory=UniformWeightRange)` | The interval the categorical probabilities and transition weights are drawn from. |
| `random_number_generator` | `np.random.Generator` | `field(init=False, repr=False)` | The source of the parameters, drawn from `seed`. |

#### `RandomInitialParameters.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L247-L251`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L247-L251) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Seeds `random_number_generator`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.random_number_generator`
- Key calls: `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RandomInitialParameters.symbolic_probabilities`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L253-L261`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L253-L261) (9 LOC)

```python
def symbolic_probabilities(self, *, variable_index: int) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_index`: `int` — The index of a symbolic variable.

**Returns:** `npt.NDArray[np.float64]` — The probability of every state of the variable under every latent state, shape (#hidden states, #states).

**Implementation Details:**
- Key calls: `probabilities.sum`, `self.weight_range.sample`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.symbolic_probabilities) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.symbolic_probabilities`

#### `RandomInitialParameters.gaussian_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L263-L273`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L263-L273) (11 LOC)

```python
def gaussian_parameters(self, *, variable_index: int) -> GaussianParameters
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_index`: `int` — The index of a continuous variable.

**Returns:** `GaussianParameters` — The Gaussian of the variable under every latent state.

**Implementation Details:**
- Key calls: `GaussianParameters`, `self.random_number_generator.choice`, `np.full`, `max`, `float`, `column.std`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.gaussian_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.gaussian_parameters`

#### `RandomInitialParameters.transition_weights`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L275-L280`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L275-L280) (6 LOC)

```python
def transition_weights(self, *, parent: int | None, child: int) -> DenseEdgeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `int | None` — The index of the parent variable, `None` for the root.
- `child`: `int` — The index of the child variable.

**Returns:** `DenseEdgeValues` — The unnormalized weight of every state of the child's latent variable given every state of the parent's, shape (#hidden states or 1 for the root, #hidden states).

**Implementation Details:**
- Key calls: `self.weight_range.sample`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.transition_weights) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.transition_weights`

### Class `CountedParameters`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L284-L364`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L284-L364) | **Bases:** `InitialParameters` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 8 test

The maximum likelihood parameters of the rows completed with the state of every
latent variable, smoothed by `pseudocount`; step 3 of latent variable
distillation :cite:`liu2023scaling`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `latent_states` | `npt.NDArray[np.int64]` | *(required)* | The state of every latent variable in every row, shape (#rows, #variables). |
| `pseudocount` | `float` | `0.1` | The count added to every value under every latent state and to every transition. |

#### `CountedParameters.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L301-L317`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L301-L317) (17 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `self.latent_states.min`, `self.latent_states.max`, `LatentStatesMismatchError`
- Raises: `LatentStatesMismatchError` (If the latent states do not hold one state below `hidden_states` per row and variable.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CountedParameters.symbolic_probabilities`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L319-L328`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L319-L328) (10 LOC)

```python
def symbolic_probabilities(self, *, variable_index: int) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_index`: `int` — The index of a symbolic variable.

**Returns:** `npt.NDArray[np.float64]` — The probability of every state of the variable under every latent state, shape (#hidden states, #states).

**Implementation Details:**
- Key calls: `counts.sum`, `np.add.at`, `np.full`, `len`, `SymbolicEncoding(variable=variable).indices_of_hashes`, `SymbolicEncoding`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.symbolic_probabilities) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.symbolic_probabilities`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:64 (test_symbolic_probabilities_are_the_smoothed_frequencies_under_each_latent_state)`

#### `CountedParameters.gaussian_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L330-L354`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L330-L354) (25 LOC)

```python
def gaussian_parameters(self, *, variable_index: int) -> GaussianParameters
```

**Explanation:** Computes initial per-latent-state Gaussian `(location, scale)` vectors for continuous variable `variable_index` from hard latent cluster assignments (`self.latent_states`). Uses `np.bincount` for weighted sums and squared deviations per state, falling back to the global column mean/variance for states with 0 or 1 rows and flooring standard deviations at `GaussianLayer.minimum_scale`.

**Parameters:**
- `variable_index`: `int` — The index of a continuous variable.

**Returns:** `GaussianParameters` — The Gaussian of the variable under every latent state.

**Implementation Details:**
- Key calls: `GaussianParameters`, `np.sqrt`, `np.maximum`, `np.where`, `np.bincount`, `column.var`, `column.mean`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.gaussian_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.gaussian_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:106 (test_gaussians_are_the_moments_of_the_rows_in_each_latent_state)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:125 (test_gaussians_keep_their_scale_for_values_far_from_zero)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:144 (test_a_latent_state_without_rows_takes_the_moments_of_the_whole_column)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:162 (test_a_latent_state_with_equal_values_keeps_the_minimum_scale)`

#### `CountedParameters.transition_weights`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L356-L364`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L356-L364) (9 LOC)

```python
def transition_weights(self, *, parent: int | None, child: int) -> DenseEdgeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `int | None` — The index of the parent variable, `None` for the root.
- `child`: `int` — The index of the child variable.

**Returns:** `DenseEdgeValues` — The unnormalized weight of every state of the child's latent variable given every state of the parent's, shape (#hidden states or 1 for the root, #hidden states).

**Implementation Details:**
- Key calls: `np.add.at`, `np.full`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.transition_weights) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.learning.structure.hidden_chow_liu_tree.hidden_chow_liu_tree.InitialParameters.transition_weights`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:83 (test_transition_weights_count_the_pairs_of_parent_and_child_states)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:86 (test_transition_weights_count_the_pairs_of_parent_and_child_states)`

### Class `HiddenChowLiuTree`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L371-L475`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L371-L475) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 17 test

Builds a hidden Chow-Liu tree circuit from data.

Every latent variable is a layer of `hidden_states` product units, each an
input distribution of its variable times one mixture over the units of every child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables of the circuit, one per column of the data. |
| `hidden_states` | `int` | `12` | The number of states of every latent variable. |
| `mutual_information` | `MutualInformationEstimator` | `field(default_factory=BinnedMutualInformation)` | The estimator of the mutual information the tree is spanned over. |
| `seed` | `int` | `0` | The seed of the random initial parameters. |
| `initial_weight_range` | `UniformWeightRange` | `field(default_factory=UniformWeightRange)` | The interval the random initial categorical probabilities and transition weights are drawn from. |
| `pseudocount` | `float` | `0.1` | The count added to every value and every transition when the initial parameters are counted from latent states. |

#### `HiddenChowLiuTree.build_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:L413-L475`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py#L413-L475) (63 LOC)

```python
def build_circuit(self, *, data: npt.NDArray[np.float64], latent_states: npt.NDArray[np.int64] | None=None) -> LayeredProbabilisticCircuit
```

**Explanation:** Builds an initialized tensorized `LayeredProbabilisticCircuit` following the Hidden Chow-Liu Tree topology of Liu & Van den Broeck (2021). Estimates pairwise mutual information to construct a `ChowLiuTree`, chooses `RandomInitialParameters` or `CountedParameters` (when `latent_states` are provided, e.g., from Latent Variable Distillation), traverses tree nodes bottom-up combining each variable's `input_layer` with child `SumLayer`s via `ProductLayer.node_wise_product_of`, and wraps each level in a dense `SumLayer` parameterized by latent transition weights. Called cross-package in `experiments/circuit_learning/methods.py`.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.
- `latent_states`: `npt.NDArray[np.int64] | None` = `None` — The state of every latent variable in every row, shape (#rows, #variables); the initial parameters are counted from them, see `CountedParameters`, and random if `None`.

**Returns:** `LayeredProbabilisticCircuit` — The hidden Chow-Liu tree circuit with initial numpy parameters.

**Implementation Details:**
- Key calls: `LayeredProbabilisticCircuit`, `SortedSet`, `int`, `tree.order[::-1].tolist`, `parameters.input_layer`, `factors.extend`, `mixtures.pop`, `np.flatnonzero(tree.parents == variable_index).tolist`, `np.flatnonzero`, `len` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 12)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:751 (HiddenChowLiuTreeByExpectationMaximization.initial_circuit)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:306 (LatentVariableDistillation.build_circuit)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:101 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:80 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:47 (circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:202 (test_counted_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:223 (test_latent_states_that_copy_the_values_give_the_empirical_distribution)` (+7 more)
