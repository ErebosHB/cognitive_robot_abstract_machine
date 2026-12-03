[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.submatrix_cache`

- **Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py) (182 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SubmatrixKey`, `SubmatrixSelection`, and LRU-bounded `SubmatrixCache` to accelerate repeated row/column slicing of SciPy CSC sparse matrices whose sparsity pattern remains constant across control ticks. Recognizes sparsity patterns by `id(matrix.indices)` and caches the flat `kept_entries` gather indices and target CSC buffer so subsequent ticks update values in place via a single `np.take(..., out=submatrix.data)` copy.

> **Module docstring:** Submatrices of sparse matrices whose sparsity pattern stays the same from one control
cycle to the next, such as the constraint matrices a compiled QP writes every cycle.

## Contents

- **Classes:** [`SubmatrixKey`](#class-submatrixkey) (0 methods), [`SubmatrixSelection`](#class-submatrixselection) (3 methods), [`SubmatrixCache`](#class-submatrixcache) (1 methods)

## Classes

### Class `SubmatrixKey`

**Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L20-L39`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L20-L39) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

Identifies a submatrix by the sparsity pattern it is taken from and by the rows and
columns it keeps.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pattern_identity` | `int` | *(required)* | The identity of the row index array of the matrix the submatrix is taken from. |
| `kept_rows` | `bytes` | *(required)* | The flags of the kept rows, one byte per row. |
| `kept_columns` | `bytes` | *(required)* | The flags of the kept columns, one byte per column. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SubmatrixSelection`

**Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L43-L118`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L43-L118) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The entries of a sparse matrix that lie in the kept rows and columns, and the
submatrix they form.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_row_indices` | `NDArray[np.int32]` | *(required)* | The row index array of the matrix the submatrix is taken from, kept alive for as long as the selection is cached. |
| `kept_entries` | `NDArray[np.intp]` | *(required)* | The positions of the kept entries among the stored entries of the source matrix. |
| `submatrix` | `sp.csc_matrix` | *(required)* | The submatrix, holding the values of the source matrix it was last taken from. |

#### `SubmatrixSelection.from_matrix`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L66-L102`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L66-L102) (37 LOC)

```python
@classmethod
def from_matrix(cls, *, matrix: sp.csc_matrix, kept_rows: NDArray[np.bool_], kept_columns: NDArray[np.bool_]) -> SubmatrixSelection
```

**Explanation:** Computes the sparse index mapping required to extract `matrix[kept_rows, :][:, kept_columns]` from a SciPy CSC matrix without invoking slow general sparse slicing on future ticks. Maps every stored CSC entry to its column via `find_column_of_each_entry()`, finds `kept_entries` where both column and row masks hold, computes remapped row indices and `indptr` counts via `np.cumsum` and `np.bincount`, constructs the destination `sp.csc_matrix`, and retains a strong reference to `matrix.indices` so `id(matrix.indices)` cannot be reused while cached.

**Parameters:**
- `matrix`: `sp.csc_matrix` — The matrix the submatrix is taken from.
- `kept_rows`: `NDArray[np.bool_]` — Which rows of `matrix` are kept, one flag per row.
- `kept_columns`: `NDArray[np.bool_]` — Which columns of `matrix` are kept, one flag per column.

**Returns:** `SubmatrixSelection` — The selection of the kept rows and columns of `matrix`.

**Implementation Details:**
- Key calls: `cls`, `sp.csc_matrix`, `np.concatenate`, `np.cumsum`, `int`, `np.bincount`, `np.flatnonzero`, `cls.find_column_of_each_entry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/submatrix_cache.py:176 (SubmatrixCache.take_submatrix)`
- Test references: `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:59 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)`, `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:101 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)`

#### `SubmatrixSelection.take_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L104-L110`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L104-L110) (7 LOC)

```python
def take_values(self, *, matrix: sp.csc_matrix) -> sp.csc_matrix
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `matrix`: `sp.csc_matrix` — A matrix with the sparsity pattern this selection was made for.

**Returns:** `sp.csc_matrix` — `submatrix`, now holding the values of `matrix`.

**Implementation Details:**
- Key calls: `np.take`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/submatrix_cache.py:175 (SubmatrixCache.take_submatrix)`

#### `SubmatrixSelection.find_column_of_each_entry`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L113-L118`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L113-L118) (6 LOC)

```python
@staticmethod
def find_column_of_each_entry(*, matrix: sp.csc_matrix) -> NDArray[np.intp]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `matrix`: `sp.csc_matrix` — A matrix in compressed sparse column format.

**Returns:** `NDArray[np.intp]` — The column of every stored entry of `matrix`, in storage order.

**Implementation Details:**
- Key calls: `np.repeat`, `np.arange`, `np.diff`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:310 (QPDataExplicit._columns_with_coefficients)`, `giskardpy/src/giskardpy/qp/qp_data.py:329 (QPDataExplicit._rows_keeping_coefficients)`, `giskardpy/src/giskardpy/qp/submatrix_cache.py:79 (SubmatrixSelection.from_matrix)`

### Class `SubmatrixCache`

**Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L125-L182`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L125-L182) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 10 test

Remembers which entries form a submatrix, so that taking the same rows and columns
of the same sparsity pattern again only copies values.

> **Warning:** A submatrix it returns is overwritten when the same rows and columns of
    the same sparsity pattern are taken again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `maximum_number_of_selections` | `int` | `32` | How many selections are remembered; the least recently used one is forgotten first. |
| `selections` | `OrderedDict[SubmatrixKey, SubmatrixSelection]` | `field(default_factory=OrderedDict)` | The remembered selections, the most recently used one last. |

#### `SubmatrixCache.take_submatrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/submatrix_cache.py:L146-L182`](../../../../../../giskardpy/src/giskardpy/qp/submatrix_cache.py#L146-L182) (37 LOC)

```python
def take_submatrix(self, *, matrix: sp.csc_matrix, kept_rows: NDArray[np.bool_], kept_columns: NDArray[np.bool_]) -> sp.csc_matrix
```

**Explanation:** Returns the sparse CSC submatrix of `matrix` restricted to `kept_rows` and `kept_columns` (short-circuiting immediately for empty matrices). Looks up `(id(matrix.indices), kept_rows.tobytes(), kept_columns.tobytes())` in an LRU `OrderedDict`: on a cache hit it moves the entry to MRU and refreshes the cached `submatrix.data` buffer in place via `selection.take_values()`; on a miss it constructs a `SubmatrixSelection.from_matrix()` and evicts the oldest entry when exceeding `maximum_number_of_selections` (default `32`).

**Contract (Docstring):** > **Warning:** A matrix is recognised by its row index array alone, so the row
    indices of a matrix must never change in place once a submatrix was taken
    from it, for example by
    `scipy.sparse.csc_matrix.sort_indices`.

**Parameters:**
- `matrix`: `sp.csc_matrix` — A constraint matrix.
- `kept_rows`: `NDArray[np.bool_]` — Which rows of `matrix` are kept, one flag per row.
- `kept_columns`: `NDArray[np.bool_]` — Which columns of `matrix` are kept, one flag per column.

**Returns:** `sp.csc_matrix` — `matrix` with only the kept rows and columns, or `matrix` itself if it has no rows or columns.

**Implementation Details:**
- Key calls: `len`, `self.selections.popitem`, `SubmatrixSelection.from_matrix`, `self.selections.move_to_end`, `selection.take_values`, `self.selections.get`, `SubmatrixKey`, `id`, `kept_rows.tobytes`, `kept_columns.tobytes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 13)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:211 (QPDataExplicit.apply_filters)`, `giskardpy/src/giskardpy/qp/qp_data.py:205 (QPDataExplicit.apply_filters)`, `giskardpy/src/giskardpy/qp/qp_data.py:258 (QPDataExplicit.without_variables)`, `giskardpy/src/giskardpy/qp/qp_data.py:252 (QPDataExplicit.without_variables)`
- Test references: `test/giskardpy_test/test_qp/test_submatrix_cache.py:55 (test_submatrix_holds_the_kept_rows_and_columns)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:71 (test_stored_zeros_stay_stored_in_the_submatrix)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:89 (test_taking_the_same_submatrix_again_reads_the_new_values)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:94 (test_taking_the_same_submatrix_again_reads_the_new_values)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:112 (test_other_rows_and_columns_give_their_own_submatrix)` (+8 more)
