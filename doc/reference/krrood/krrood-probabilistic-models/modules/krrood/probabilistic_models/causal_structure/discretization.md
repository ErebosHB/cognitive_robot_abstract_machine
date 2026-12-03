[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.causal_structure.discretization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py) (101 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (0 active, 2 test-only, 1 unreferenced)

## Overview

Provides `Discretizer`, a scikit-learn `TransformerMixin` and `BaseEstimator` that turns mixed tabular DataFrames into integer-coded categorical levels for discrete conditional independence tests and adjustment support counting. Numeric columns exceeding `maximum_levels` unique values are quantile-binned via `KBinsDiscretizer`, while remaining columns are string-cast and ordinally encoded via `OrdinalEncoder`.

> **Module docstring:** Turning the columns of a table into a few levels each, so that rows can be counted per
combination of values.

## Contents

- **Classes:** [`Discretizer`](#class-discretizer) (3 methods)

## Classes

### Class `Discretizer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L23-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py#L23-L101) | **Bases:** `TransformerMixin`, `BaseEstimator` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 8 test

A scikit-learn transformer that turns the columns of a table into a few integer
levels each: a numeric column with many values into quantile bins, every other
column into one level per value, whatever type the values have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bin_count` | `int` | `4` | Into how many quantile bins a numeric column with more than `maximum_levels` values is cut. |
| `maximum_levels` | `int` | `6` | How many values a numeric column may have and still keep one level per value. |
| `column_encoder` | `ColumnTransformer \| None` | `field(init=False, default=None, repr=False)` | The bins and values learned by `fit`, or `None` before it. |

#### `Discretizer.__sklearn_is_fitted__`

- **Kind:** `dunder` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L48-L49`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py#L48-L49) (2 LOC)

```python
def __sklearn_is_fitted__(self) -> bool
```

**Explanation:** Scikit-learn fittedness protocol hook returning `True` once `fit` has constructed and stored `self.column_encoder` (`self.column_encoder is not None`). Used internally by `sklearn.utils.validation.check_is_fitted` before calling `transform`.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Discretizer.fit`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L51-L92`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py#L51-L92) (42 LOC)

```python
def fit(self, rows: pd.DataFrame, labels: None=None) -> Self
```

**Explanation:** Fits the `Discretizer` transformer on a tabular `DataFrame` (`rows`) to map mixed-type columns to compact integer levels. Numeric columns with strictly more than `self.maximum_levels` unique values are assigned to an ordinal quantile `KBinsDiscretizer` with `self.bin_count` bins (`averaged_inverted_cdf`), while all remaining columns are cast to strings and encoded via `OrdinalEncoder` inside a pandas-output `ColumnTransformer`.

**Contract (Docstring):** Learn which columns to bin and where, and the values of every other column.

**Parameters:**
- `rows`: `pd.DataFrame` — A table.
- `labels`: `None` = `None` — Unused; scikit-learn hands it to every step of a pipeline.

**Returns:** `Self` — The discretizer.

**Implementation Details:**
- Mutates state: `self.column_encoder`
- Key calls: `ColumnTransformer([('binned', KBinsDiscretizer(n_bins=self.bin_count, encode='ordinal', strategy='quantile', quantile_me`, `ColumnTransformer([('binned', KBinsDiscretizer(n_bins=self.bin_count, encode='ordinal', strategy='quantile', quantile_me`, `ColumnTransformer`, `KBinsDiscretizer`, `make_pipeline`, `FunctionTransformer`, `dict`, `OrdinalEncoder`, `is_numeric_dtype`, `rows[column].nunique`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_identification.py:199 (FitCountingDiscretizer.fit)`

#### `Discretizer.transform`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L94-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py#L94-L101) (8 LOC)

```python
def transform(self, rows: pd.DataFrame) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `pd.DataFrame` — A table with the columns the discretizer was fitted on.

**Returns:** `pd.DataFrame` — Each column as integer levels, in the order of the rows and columns.

**Implementation Details:**
- Key calls: `self.column_encoder.transform(rows)[list(rows.columns)].astype`, `self.column_encoder.transform`, `list`, `check_is_fitted`
- Raises: `sklearn.exceptions.NotFittedError` (If the discretizer was not fitted.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_causal_structure/test_graph.py:467 (test_transforming_before_fitting_raises)`
