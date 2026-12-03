[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.latent_variable_distillation.latent_variable_distillation`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py) (390 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 5 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements Latent Variable Distillation (Liu et al. 2023) for initializing Hidden Chow-Liu Tree circuits via `TransformerArchitecture`, `TabularMaskedAutoencoder`, `MaskedAutoencoderTraining`, `EmbeddingBatch`, and `LatentVariableDistillation`. Trains a PyTorch masked Transformer autoencoder on tabular columns, clusters per-variable contextual embeddings via KMeans into discrete `latent_states`, and passes them to `HiddenChowLiuTree.build_circuit`.

> **Module docstring:** Latent variable distillation of :cite:`liu2023scaling` for hidden Chow-Liu tree
circuits: a masked autoencoder trained on the rows embeds every variable, the embeddings
of every variable are clustered into the states of its latent variable, and the
circuit's initial parameters are counted from the completed rows.

## Contents

- **Classes:** [`TransformerArchitecture`](#class-transformerarchitecture) (0 methods), [`TabularMaskedAutoencoder`](#class-tabularmaskedautoencoder) (3 methods), [`MaskedAutoencoderTraining`](#class-maskedautoencodertraining) (1 methods), [`EmbeddingBatch`](#class-embeddingbatch) (0 methods), [`LatentVariableDistillation`](#class-latentvariabledistillation) (5 methods)

## Classes

### Class `TransformerArchitecture`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L42-L65`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L42-L65) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

The size of the transformer encoder of a `TabularMaskedAutoencoder`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `int` | `64` | The size of a token. |
| `layers` | `int` | `2` | The number of transformer layers. |
| `heads` | `int` | `4` | The number of attention heads. |
| `feedforward_width` | `int` | `128` | The size of the hidden layer of every transformer layer's feed-forward network. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TabularMaskedAutoencoder`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L69-L165`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L69-L165) | **Bases:** `torch.nn.Module` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 2 test

A masked autoencoder over the variables of a table: every variable is one token, a
transformer encodes the visible tokens together with a shared token for the hidden
ones, and one head per variable reconstructs its value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_states` | `list[int]` | *(required)* | The number of states of every symbolic variable, zero for a continuous one. |
| `architecture` | `TransformerArchitecture` | *(required)* | The size of the transformer encoder. |
| `initial_position_scale` | `float` | `0.02` | The standard deviation of the random initial position embeddings. |

#### `TabularMaskedAutoencoder.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L91-L118`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L91-L118) (28 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes the PyTorch `nn.Module` layers of `TabularMaskedAutoencoder`: per-column value embeddings (`nn.Embedding` for symbolic columns and `nn.Linear(1, width)` for continuous columns), learnable positional and mask token parameters, a batch-first `nn.TransformerEncoder` configured from `self.architecture`, and per-column linear reconstruction heads.

**Contract (Docstring):** Creates the embeddings, the encoder and the reconstruction heads.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.encoder`, `self.mask_embedding`, `self.position_embedding`, `self.reconstruction_heads`, `self.value_embeddings`
- Key calls: `torch.nn.ModuleList`, `torch.nn.Linear`, `torch.nn.TransformerEncoder`, `torch.nn.TransformerEncoderLayer`, `torch.nn.Parameter`, `torch.zeros`, `torch.randn`, `len`, `torch.nn.Embedding`, `super().__init__` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TabularMaskedAutoencoder.embeddings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L120-L141`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L120-L141) (22 LOC)

```python
def embeddings(self, *, values: torch.Tensor, masked: torch.Tensor) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `torch.Tensor` — The state index or the standardized value of every variable, shape (#rows, #variables).
- `masked`: `torch.Tensor` — Whether each value is hidden from the encoder.

**Returns:** `torch.Tensor` — The encoded token of every variable, shape (#rows, #variables, width).

**Implementation Details:**
- Key calls: `self.encoder`, `torch.where`, `torch.stack`, `embedding`, `values[:, index].long`, `enumerate`, `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:152 (TabularMaskedAutoencoder.reconstruction_loss)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:385 (LatentVariableDistillation.batch_embeddings)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:87 (test_autoencoder_encodes_one_token_per_variable)`

#### `TabularMaskedAutoencoder.reconstruction_loss`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L143-L165`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L143-L165) (23 LOC)

```python
def reconstruction_loss(self, *, values: torch.Tensor, masked: torch.Tensor) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `torch.Tensor` — The state index or the standardized value of every variable.
- `masked`: `torch.Tensor` — Whether each value is hidden from the encoder.

**Returns:** `torch.Tensor` — The mean loss of reconstructing the hidden values: cross entropy for symbolic and squared error for continuous variables.

**Implementation Details:**
- Key calls: `torch.stack(losses).sum`, `torch.stack`, `masked.sum().clamp`, `masked.sum`, `enumerate`, `zip`, `head`, `torch.nn.functional.cross_entropy`, `values[:, index].long`, `losses.append` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:230 (MaskedAutoencoderTraining.trained_autoencoder)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:114 (test_training_lowers_the_reconstruction_loss)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:111 (test_training_lowers_the_reconstruction_loss)`

### Class `MaskedAutoencoderTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L169-L232`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L169-L232) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 7 test

The architecture of a `TabularMaskedAutoencoder` and how it is trained to
reconstruct randomly hidden values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `architecture` | `TransformerArchitecture` | `field(default_factory=TransformerArchitecture)` | The size of the autoencoder's transformer encoder. |
| `mask_probability` | `float` | `0.5` | The probability that a value is hidden from the encoder during training. |
| `epochs` | `int` | `10` | The number of passes over the rows. |
| `batch_size` | `int` | `256` | The number of rows per step, also when the trained autoencoder embeds rows. |
| `learning_rate` | `float` | `0.001` | The learning rate of the Adam optimizer. |

#### `MaskedAutoencoderTraining.trained_autoencoder`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L202-L232`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L202-L232) (31 LOC)

```python
def trained_autoencoder(self, *, values: torch.Tensor, number_of_states: list[int], seed: int) -> TabularMaskedAutoencoder
```

**Explanation:** Trains a `TabularMaskedAutoencoder` on encoded tabular tensor `values` inside a scoped `torch.random.fork_rng` seeded with `seed` so PyTorch's global RNG state is unaffected. Runs `self.epochs` epochs of shuffled mini-batches with Adam (`lr=self.learning_rate`), sampling independent Bernoulli masks with probability `self.mask_probability` and minimizing `model.reconstruction_loss`, returning the trained model on `values.device`.

**Parameters:**
- `values`: `torch.Tensor` — The state index or the standardized value of every variable of every row, on the device to train on.
- `number_of_states`: `list[int]` — The number of states of every symbolic variable, zero for a continuous one.
- `seed`: `int` — The seed of the initial weights, the dropout, the order of the rows and the hidden values; torch's global random state is left as it was.

**Returns:** `TabularMaskedAutoencoder` — The trained autoencoder, on the device of the values.

**Implementation Details:**
- Key calls: `torch.random.fork_rng`, `torch.manual_seed`, `TabularMaskedAutoencoder(number_of_states=number_of_states, architecture=self.architecture).to`, `TabularMaskedAutoencoder`, `torch.optim.Adam`, `model.parameters`, `model.train`, `range`, `torch.randperm`, `len` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:341 (LatentVariableDistillation.latent_states)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:101 (test_training_lowers_the_reconstruction_loss)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:104 (test_training_lowers_the_reconstruction_loss)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:126 (test_training_leaves_the_global_random_state_unchanged)`

### Class `EmbeddingBatch`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L236-L250`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L236-L250) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The embeddings of consecutive rows with all values visible.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first_row` | `int` | *(required)* | The index of the batch's first row among all rows. |
| `embeddings` | `npt.NDArray[np.float32]` | *(required)* | The encoded token of every variable of every row in the batch, shape (#rows in the batch, #variables, width). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LatentVariableDistillation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L257-L390`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L257-L390) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 4 test

Builds a hidden Chow-Liu tree circuit whose initial parameters are counted from
latent states that a masked autoencoder trained on the same rows assigns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `structure` | `HiddenChowLiuTree` | *(required)* | The hidden Chow-Liu tree, whose variables, hidden states and seed the distillation shares. |
| `autoencoder` | `MaskedAutoencoderTraining` | `field(default_factory=MaskedAutoencoderTraining)` | The autoencoder and its training. |
| `clustering_rows` | `int` | `10000` | The most rows, sampled without replacement, whose embeddings the clusters are fitted on; every row is assigned to the nearest cluster. |
| `device` | `Device` | `Device.CENTRAL_PROCESSOR` | The device the autoencoder trains and embeds on. |

#### `LatentVariableDistillation.number_of_states`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L288-L296`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L288-L296) (9 LOC)

```python
@property
def number_of_states(self) -> list[int]
```

**Explanation:** Read-only property returning `[len(variable.domain.simple_sets) if isinstance(variable, Symbolic) else 0 for variable in self.structure.variables]`.

**Returns:** `list[int]` — The number of states of every symbolic variable, zero for a continuous one.

**Implementation Details:**
- Key calls: `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:342 (LatentVariableDistillation.latent_states)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:102 (test_training_lowers_the_reconstruction_loss)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:105 (test_training_lowers_the_reconstruction_loss)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:127 (test_training_leaves_the_global_random_state_unchanged)`

#### `LatentVariableDistillation.build_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L298-L308`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L298-L308) (11 LOC)

```python
def build_circuit(self, *, data: npt.NDArray[np.float64]) -> LayeredProbabilisticCircuit
```

**Explanation:** End-to-end Latent Variable Distillation entry point that distills discrete per-variable `latent_states` from `data` via `self.latent_states(data=data)` and delegates to `self.structure.build_circuit(data=data, latent_states=...)` to construct an HCLT `LayeredProbabilisticCircuit` with counted initial parameters. Actively called cross-package in `experiments/circuit_learning/methods.py`.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `LayeredProbabilisticCircuit` — The hidden Chow-Liu tree circuit with the initial numpy parameters counted from the distilled latent states.

**Implementation Details:**
- Key calls: `self.structure.build_circuit`, `self.latent_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 2)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:803 (LatentVariableDistillationByExpectationMaximization.initial_circuit)`
- Test references: `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:80 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:210 (test_distilled_circuit_is_a_normalized_decomposable_circuit)`

#### `LatentVariableDistillation.autoencoder_inputs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L310-L331`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L310-L331) (22 LOC)

```python
def autoencoder_inputs(self, *, data: npt.NDArray[np.float64]) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `torch.Tensor` — The rows with every symbolic value replaced by its state index and every continuous value by its standard score, on `device`.

**Implementation Details:**
- Key calls: `torch.as_tensor`, `torch.device`, `TorchDeviceType.from_device`, `enumerate`, `isinstance`, `SymbolicEncoding(variable=variable).indices_of_hashes`, `SymbolicEncoding`, `column.mean`, `max`, `float` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:340 (LatentVariableDistillation.latent_states)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:99 (test_training_lowers_the_reconstruction_loss)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:123 (test_training_leaves_the_global_random_state_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:156 (test_autoencoder_inputs_are_on_the_torch_device_of_the_distillation)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:180 (test_symbolic_values_become_state_indices_and_continuous_ones_are_standardized)`

#### `LatentVariableDistillation.latent_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L333-L369`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L333-L369) (37 LOC)

```python
def latent_states(self, *, data: npt.NDArray[np.float64]) -> npt.NDArray[np.int64]
```

**Explanation:** Extracts discrete latent cluster assignments of shape `(#rows, #variables)` for HCLT parameter initialization. Standardizes inputs via `autoencoder_inputs`, trains a `TabularMaskedAutoencoder` via `trained_autoencoder`, computes unmasked contextual embeddings on up to `self.clustering_rows` randomly sampled rows, fits one `KMeans(n_clusters=hidden_states)` model per variable, and predicts cluster labels across all rows in memory-bounded batches.

**Parameters:**
- `data`: `npt.NDArray[np.float64]` — The rows, encoded as the circuits read them.

**Returns:** `npt.NDArray[np.int64]` — The cluster of the embedding of every variable in every row, with all values visible, shape (#rows, #variables).

**Implementation Details:**
- Key calls: `self.batch_embeddings`, `slice`, `len`, `enumerate`, `clustering.predict`, `np.empty`, `KMeans(n_clusters=self.structure.hidden_states, random_state=seed).fit`, `KMeans`, `range`, `np.concatenate` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:307 (LatentVariableDistillation.build_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:198 (test_latent_states_hold_one_cluster_per_row_and_variable)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:225 (test_same_seed_distills_the_same_latent_states)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:226 (test_same_seed_distills_the_same_latent_states)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:241 (test_clustering_on_fewer_rows_still_assigns_every_row)`

#### `LatentVariableDistillation.batch_embeddings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:L371-L390`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py#L371-L390) (20 LOC)

```python
def batch_embeddings(self, *, model: TabularMaskedAutoencoder, values: torch.Tensor) -> Iterator[EmbeddingBatch]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `model`: `TabularMaskedAutoencoder` — The trained autoencoder.
- `values`: `torch.Tensor` — The state index or the standardized value of every variable of every row.

**Returns:** `Iterator[EmbeddingBatch]` — The embeddings of the rows, in batches of the autoencoder's batch size.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `torch.no_grad`, `range`, `len`, `EmbeddingBatch`, `model.embeddings(values=batch, masked=torch.zeros_like(batch, dtype=torch.bool)).cpu().numpy`, `model.embeddings(values=batch, masked=torch.zeros_like(batch, dtype=torch.bool)).cpu`, `model.embeddings`, `torch.zeros_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:351 (LatentVariableDistillation.latent_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:363 (LatentVariableDistillation.latent_states)`
