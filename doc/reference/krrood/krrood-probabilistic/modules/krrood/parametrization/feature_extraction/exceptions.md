[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.feature_extraction.exceptions`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py) (118 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 5 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Defines 5 `DataclassException` types raised during relational feature extraction and aggregation evaluation: `NoInstancesProvidedError`, `MissingFieldNameError`, `InvalidAggregatedFieldError`, `OutOfDomainValueError`, and `UnsupportedFeatureTypeError`.

> **Module docstring:** Exceptions of extracting the features of relational instances and of the circuits
learned over them.

## Contents

- **Classes:** [`NoInstancesProvidedError`](#class-noinstancesprovidederror) (2 methods), [`MissingFieldNameError`](#class-missingfieldnameerror) (2 methods), [`InvalidAggregatedFieldError`](#class-invalidaggregatedfielderror) (2 methods), [`OutOfDomainValueError`](#class-outofdomainvalueerror) (2 methods), [`UnsupportedFeatureTypeError`](#class-unsupportedfeaturetypeerror) (2 methods)

## Classes

### Class `NoInstancesProvidedError`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L17-L27`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L17-L27) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a :class:`~krrood.parametrization.feature_extraction.feature_extractor.F
eatureExtractor` is constructed from an empty instance list.

#### `NoInstancesProvidedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L23-L24`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L23-L24) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoInstancesProvidedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L26-L27`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L26-L27) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingFieldNameError`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L31-L43`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L31-L43) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when :attr:`~krrood.parametrization.feature_extraction.aggregations.Aggregati
onStatistic.field_name` is `None` but :attr:`~krrood.parametrization.feature_extra
ction.aggregations.AggregationStatistic.aggregation_features` or a method that
depends on it is accessed.

#### `MissingFieldNameError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L39-L40`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L39-L40) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingFieldNameError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L42-L43`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L42-L43) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidAggregatedFieldError`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L47-L62`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L47-L62) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when :func:`~krrood.parametrization.feature_extraction.aggregations.aggregati
on_statistic` is given something other than a direct attribute of a variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aggregated_field` | `Any` | *(required)* | The object that was passed as the aggregated field. |

#### `InvalidAggregatedFieldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L58-L59`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L58-L59) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidAggregatedFieldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L61-L62`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L61-L62) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `OutOfDomainValueError`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L66-L89`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L66-L89) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Raised when a computed aggregation statistic falls outside the training domain of
its latent variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `feature_name` | `str` | *(required)* | The name of the feature whose value was out of domain. |
| `value` | `Any` | *(required)* | The computed value that violated the domain constraint. |

#### `OutOfDomainValueError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L82-L83`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L82-L83) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `OutOfDomainValueError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L85-L89`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L85-L89) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedFeatureTypeError`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L93-L118`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L93-L118) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a feature column has a type that cannot be preprocessed for a
`krrood.probabilistic_models.learning.structure.jpt.jpt.JointProbabilityTree`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `feature_type` | `type` | *(required)* | The unsupported type encountered during preprocessing. |
| `column_name` | `str` | *(required)* | The name of the dataframe column that triggered the error. |

#### `UnsupportedFeatureTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L109-L112`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L109-L112) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedFeatureTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py:L114-L118`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py#L114-L118) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
