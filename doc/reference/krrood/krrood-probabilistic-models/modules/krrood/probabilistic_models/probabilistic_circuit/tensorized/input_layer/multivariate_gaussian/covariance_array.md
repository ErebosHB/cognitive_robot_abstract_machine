[Master Index](../../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.covariance_array`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py) (166 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CovarianceArray`, storing a batch of symmetric `d x d` covariance matrices compactly by their `d * (d + 1) // 2` lower-triangular entries (`lower_triangles`) on the host. Validates triangular shapes on init, lazily reconstructs full symmetric `matrices`, extracts diagonals (`variances`), slices subblocks (`between`, `marginal`), and applies variable-wise covariance scaling (`scaled`).

> **Module docstring:** Covariance matrices of the nodes of a multivariate Gaussian layer, stored as an array.

## Contents

- **Classes:** [`CovarianceArray`](#class-covariancearray) (15 methods)

## Classes

### Class `CovarianceArray`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L26-L166`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L26-L166) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 7 test

The covariance matrices of the nodes of a layer, one per node and all over the same
variables.

A covariance matrix is symmetric, so only the entries on and below its diagonal are
stored, the way
`krrood.probabilistic_models.distributions.multivariate_gaussian.Covariance` stores
a single matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_triangles` | `NodeScopeLowerTriangles` | *(required)* | The entries of every covariance matrix on and below its diagonal, row by row. |

#### `CovarianceArray.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L42-L44`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L42-L44) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Coerces `self.lower_triangles` to a float NumPy array upon `CovarianceArray` initialization and immediately calls `self.validate()` to ensure 2D triangular-number dimensions (`ShapeMismatchError` on invalid shapes).

**Implementation Details:**
- Mutates state: `self.lower_triangles`
- Key calls: `self.validate`, `np.asarray`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CovarianceArray.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L46-L56`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L46-L56) (11 LOC)

```python
def validate(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `ShapeMismatchError`
- Raises: `ShapeMismatchError` (If the entries are not one lower triangle of a square matrix per row.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:44 (CovarianceArray.__post_init__)`

#### `CovarianceArray.from_matrices`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L59-L72`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L59-L72) (14 LOC)

```python
@classmethod
def from_matrices(cls, matrices: NodeScopeMatrices) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `matrices`: `NodeScopeMatrices` — One covariance matrix per node, of which only the entries on and below the diagonal are read.

**Returns:** `Self` — The covariances.

**Implementation Details:**
- Key calls: `cls`, `np.tril_indices`, `ShapeMismatchError`, `len`, `np.asarray`
- Raises: `ShapeMismatchError` (If the matrices are not square.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:136 (CovarianceArray.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:219 (MultivariateGaussianArray.conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:37 (covariances)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:79 (test_entries_that_are_no_lower_triangles_are_rejected)`

#### `CovarianceArray.from_covariances`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L75-L80`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L75-L80) (6 LOC)

```python
@classmethod
def from_covariances(cls, covariances: Sequence[Covariance]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `covariances`: `Sequence[Covariance]` — Covariances of the same dimension.

**Returns:** `Self` — The covariances, stacked in that order.

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:67 (MultivariateGaussianArray.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:69 (test_from_covariances_stacks_single_covariances)`

#### `CovarianceArray.number_of_matrices`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L83-L87`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L83-L87) (5 LOC)

```python
@property
def number_of_matrices(self) -> int
```

**Explanation:** Read-only property returning `len(self.lower_triangles)`.

**Returns:** `int` — How many covariance matrices there are.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:54 (CovarianceArray.validate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:102 (CovarianceArray.matrices)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:51 (test_matrices_are_the_full_symmetric_matrices)`

#### `CovarianceArray.dimension`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L90-L94`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L90-L94) (5 LOC)

```python
@property
def dimension(self) -> int
```

**Explanation:** Read-only property returning `int((math.isqrt(8 * self.lower_triangles.shape[1] + 1) - 1) // 2)`.

**Returns:** `int` — How many rows, and columns, every matrix has.

**Implementation Details:**
- Key calls: `int`, `math.isqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:53 (CovarianceArray.validate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:101 (CovarianceArray.matrices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:102 (CovarianceArray.matrices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:112 (CovarianceArray.variances)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:144 (CovarianceArray.scaled)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:52 (test_matrices_are_the_full_symmetric_matrices)`

#### `CovarianceArray.matrices`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L97-L105`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L97-L105) (9 LOC)

```python
@functools.cached_property
def matrices(self) -> NodeScopeMatrices
```

**Explanation:** Cached property returning `matrices`.

**Returns:** `NodeScopeMatrices` — The full, symmetric matrices.

**Implementation Details:**
- Key calls: `np.empty`, `np.tril_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:129 (CovarianceArray.between)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:89 (MultivariateGaussianArray.log_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:154 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:128 (MultivariateGaussianLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:169 (MultivariateGaussianLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:202 (MultivariateGaussianLayer.samples_of_nodes)` (+2 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:53 (test_matrices_are_the_full_symmetric_matrices)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:72 (test_from_covariances_stacks_single_covariances)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:95 (test_marginal_keeps_the_indices_in_the_given_order)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:102 (test_scaled_multiplies_every_entry_once_per_index)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:109 (test_select_and_concatenate)` (+6 more)

#### `CovarianceArray.variances`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L108-L113`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L108-L113) (6 LOC)

```python
@property
def variances(self) -> NodeScopeValues
```

**Explanation:** Read-only property returning `self.lower_triangles[:, indices * (indices + 1) // 2 + indices]`.

**Returns:** `NodeScopeValues` — The diagonal of every matrix.

**Implementation Details:**
- Key calls: `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:145 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:189 (MultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:58 (test_variances_are_the_diagonals)`

#### `CovarianceArray.covariance_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L115-L120`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L115-L120) (6 LOC)

```python
def covariance_at(self, index: int) -> Covariance
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a matrix.

**Returns:** `Covariance` — That covariance on its own.

**Implementation Details:**
- Key calls: `Covariance`, `self.lower_triangles[index].copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:191 (AbstractMultivariateGaussianLayer.untruncated_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:63 (test_covariance_at_is_the_covariance_of_one_matrix)`

#### `CovarianceArray.between`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L122-L129`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L122-L129) (8 LOC)

```python
def between(self, rows: NodeIndices, columns: NodeIndices) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `NodeIndices` — Indices of rows.
- `columns`: `NodeIndices` — Indices of columns.

**Returns:** `np.ndarray` — The entries of every matrix at those rows and columns, with shape (#matrices, #rows, #columns).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:136 (CovarianceArray.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:207 (MultivariateGaussianArray.conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:210 (MultivariateGaussianArray.conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:220 (MultivariateGaussianArray.conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:88 (test_between_reads_the_entries_at_rows_and_columns)`

#### `CovarianceArray.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L131-L136`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L131-L136) (6 LOC)

```python
def marginal(self, indices: NodeIndices) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `NodeIndices` — The rows and columns to keep, in the order to keep them in.

**Returns:** `Self` — The covariances of only those.

**Implementation Details:**
- Key calls: `self.from_matrices`, `self.between`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:489 (AbstractMultivariateGaussianLayer.reorder_scope)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:196 (MultivariateGaussianArray.marginal)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:95 (test_marginal_keeps_the_indices_in_the_given_order)`

#### `CovarianceArray.scaled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L138-L145`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L138-L145) (8 LOC)

```python
def scaled(self, factors: np.ndarray) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `factors`: `np.ndarray` — What to multiply each index by.

**Returns:** `Self` — The covariances after every index is multiplied by its factor, which scales each entry once per index it relates.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `np.tril_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:504 (AbstractMultivariateGaussianLayer.apply_scaling_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:102 (test_scaled_multiplies_every_entry_once_per_index)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:92 (test_scaled_multiplies_both_ends_of_every_interval)`

#### `CovarianceArray.select`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L147-L152`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L147-L152) (6 LOC)

```python
def select(self, indices: NodeSelection) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `NodeSelection` — A mask or index array over the matrices.

**Returns:** `Self` — The covariances of only those matrices.

**Implementation Details:**
- Key calls: `type(self)`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 7, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:98 (MultivariateGaussianLayer.select_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:174 (TruncatedMultivariateGaussianLayer.with_nodes)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:133 (wait_until_ready)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:108 (test_select_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:67 (test_concatenate_joins_the_nodes_in_order)`

#### `CovarianceArray.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L155-L160`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L155-L160) (6 LOC)

```python
@classmethod
def concatenate(cls, arrays: list[Self]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arrays`: `list[Self]` — Covariances of the same dimension.

**Returns:** `Self` — All of their matrices, in order.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:106 (MultivariateGaussianLayer.concatenate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:188 (TruncatedMultivariateGaussianLayer.concatenate)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:110 (test_select_and_concatenate)`

#### `CovarianceArray.copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py:L162-L166`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/covariance_array.py#L162-L166) (5 LOC)

```python
def copy(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The same covariances, sharing no array with these.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `self.lower_triangles.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:236 (MultivariateGaussianLayer.log_truncated_of_hyperrectangle)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:362 (TruncatedMultivariateGaussianLayer.log_truncated_of_hyperrectangle)`
