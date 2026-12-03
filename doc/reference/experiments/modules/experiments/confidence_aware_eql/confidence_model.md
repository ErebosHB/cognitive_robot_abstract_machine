[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.confidence_aware_eql.confidence_model`

- **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py) (268 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 4 classes, 1 top-level functions, 13 total functions/methods (11 active, 2 test-only, 0 unreferenced)

## Overview

Implements per-class familiarity scoring (`ConfidenceModel`, `PerClassConfidenceModel`) backed by `RelationalProbabilisticCircuit`, along with recursive DAO-schema-driven grounding query construction (`_build_grounding_query`) and custom exceptions (`UnmodeledClassError`, `AmbiguousThresholdError`). Each observed domain class gets its own fitted relational circuit and a familiarity threshold calibrated to the 1st percentile of training log-likelihoods.

> **Module docstring:** Learn a confidence model over familiar objects and score new ones.

The confidence model is a relational probabilistic circuit fitted per class on the
familiar instances of that class. It answers one question about a new object: how likely
is it under the distribution of familiar instances of its own class. An object whose
likelihood falls below its class's calibrated threshold does not resemble anything the
model was trained on and is judged unfamiliar.

## Contents

- **Top-Level Functions:** [`_build_grounding_query`](#_build_grounding_query)
- **Classes:** [`UnmodeledClassError`](#class-unmodeledclasserror) (2 methods), [`AmbiguousThresholdError`](#class-ambiguousthresholderror) (2 methods), [`PerClassConfidenceModel`](#class-perclassconfidencemodel) (2 methods), [`ConfidenceModel`](#class-confidencemodel) (6 methods)

## Top-Level Functions

### `_build_grounding_query`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L71-L106`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L71-L106) (36 LOC)

```python
def _build_grounding_query(domain_class: type, instance: Any) -> Match
```

**Explanation:** Recursively builds and resolves an EQL `Match` query mirroring the runtime collection structure of `instance` for `RelationalProbabilisticCircuit.ground`. Inspects `get_dao_schema(get_data_access_object_class(type(instance))).collection_relationships` to expand each collection field into a list of recursively constructed child queries matching the exact number of child elements, while filling every required non-default dataclass field with `...` so the grounded circuit structure matches the scored object.

**Contract (Docstring):** Build a query mirroring an instance's collection structure for relational grounding.

Every constructor field of `domain_class` without a default is filled with an
ellipsis placeholder, except for the class's collection relationships - found
through the same DAO schema `RelationalProbabilisticCircuit` uses to
discover its exchangeable parts - which are expanded into one recursively built
sub-query per actual child, so the grounded circuit's structure matches the
instance being scored.

**Parameters:**
- `domain_class`: `type` — The domain class the query is built for.
- `instance`: `Any` — The domain instance whose collection structure the query mirrors.

**Returns:** `Match` — A resolved query ready to pass to `RelationalProbabilisticCircuit.ground`.

**Implementation Details:**
- Recursive implementation.
- Key calls: `query.resolve`, `a(domain_class)`, `a`, `dataclasses.fields`, `_build_grounding_query`, `getattr`, `get_dao_schema`, `get_data_access_object_class`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:162 (PerClassConfidenceModel.log_likelihood_of)`

## Classes

### Class `UnmodeledClassError`

**Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L31-L46`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L31-L46) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Raised when scoring an instance whose class no per-class model was fitted for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance_class` | `type` | *(required)* | The class no confidence model was fitted for. |

#### `UnmodeledClassError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L39-L40`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L39-L40) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnmodeledClassError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L42-L46`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L42-L46) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousThresholdError`

**Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L50-L65`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L50-L65) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Raised when reading the single-class threshold of a model fitted on several classes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fitted_classes` | `list[type]` | *(required)* | The classes this confidence model was actually fitted on. |

#### `AmbiguousThresholdError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L58-L62`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L58-L62) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousThresholdError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L64-L65`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L64-L65) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PerClassConfidenceModel`

**Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L113-L173`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L113-L173) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A relational probabilistic circuit and familiarity threshold fitted on one class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `RelationalProbabilisticCircuit` | *(required)* | The relational probabilistic circuit fitted on this class's training instances. |
| `threshold` | `float` | *(required)* | The log-likelihood below which an instance of this class is judged unfamiliar. |

#### `PerClassConfidenceModel.fit`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L129-L147`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L129-L147) (19 LOC)

```python
@classmethod
def fit(cls, instances: list[Any]) -> PerClassConfidenceModel
```

**Explanation:** Fit a relational probabilistic circuit and calibrate its threshold.

The threshold is calibrated as the first percentile of the training instances'
own log-likelihoods, so an instance less likely than almost every familiar one
is judged unfamiliar.

**Parameters:**
- `instances`: `list[Any]` — The familiar instances to learn from.

**Returns:** `PerClassConfidenceModel` — A fitted per-class confidence model.

**Implementation Details:**
- Key calls: `float`, `np.percentile`, `model.log_likelihood_of`, `cls`, `circuit.fit`, `RelationalProbabilisticCircuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:208 (ConfidenceModel.fit_from_instances)`

#### `PerClassConfidenceModel.log_likelihood_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L149-L173`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L149-L173) (25 LOC)

```python
def log_likelihood_of(self, instance: Any) -> float
```

**Explanation:** Computes the scalar log-likelihood of a single domain `instance` under `self.circuit`. Grounds `self.circuit` with `_build_grounding_query(self.circuit.class_, instance)`, extracts and preprocesses the instance's features through `self.circuit.feature_extractor`, populates a 1xN NumPy event array initialized to `np.nan` (leaving unmodeled or nested attributes marginalized out), and evaluates `grounded.log_likelihood(events=event)[0]`.

**Contract (Docstring):** Score a single instance of this model's class under the fitted circuit.

The instance is grounded into a concrete circuit matching its own collection
structure; any of its features not modeled at the top level (for instance, a
collection child's own attributes) are left unobserved and marginalized out
rather than raising.

**Parameters:**
- `instance`: `Any` — The instance to score; must belong to this model's class.

**Returns:** `float` — The instance's log-likelihood under the fitted circuit.

**Implementation Details:**
- Key calls: `float`, `grounded.log_likelihood`, `enumerate`, `np.full`, `len`, `self.circuit.feature_extractor.preprocess_dataframe`, `self.circuit.feature_extractor.create_dataframe`, `self.circuit.ground`, `_build_grounding_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:257 (ConfidenceModel.log_likelihood_of)`

### Class `ConfidenceModel`

**Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L180-L268`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L180-L268) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 8 test

Fitted per-class relational probabilistic circuits scoring object familiarity.

One `PerClassConfidenceModel` is fitted per distinct class found among the
training instances, each with its own calibrated threshold. Scoring an instance
dispatches to its own class's model, so instances of different classes are never
pooled into a shared distribution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `models_by_class` | `dict[type, PerClassConfidenceModel]` | *(required)* | Mapping from each observed class to its fitted per-class confidence model. |

#### `ConfidenceModel.fit_from_instances`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L196-L211`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L196-L211) (16 LOC)

```python
@classmethod
def fit_from_instances(cls, instances: list[Any]) -> ConfidenceModel
```

**Explanation:** Fit one confidence model per distinct class found among the instances.

**Parameters:**
- `instances`: `list[Any]` — The familiar instances the model is learned from, of any number of distinct classes.

**Returns:** `ConfidenceModel` — A fitted confidence model ready to score new instances.

**Implementation Details:**
- Key calls: `cls`, `PerClassConfidenceModel.fit`, `instances_by_class.items`, `instances_by_class.setdefault(type(instance), []).append`, `instances_by_class.setdefault`, `type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:37 (confidence_model)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:54 (test_familiar_cup_scores_higher_than_impossible_cup)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:66 (test_familiar_cup_is_accepted_and_impossible_cup_is_flagged)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:79 (test_every_familiar_object_scores_a_finite_log_likelihood)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:110 (test_generated_objects_flow_into_the_confidence_model_unchanged)`

#### `ConfidenceModel._model_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L213-L224`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L213-L224) (12 LOC)

```python
def _model_for(self, instance: Any) -> PerClassConfidenceModel
```

**Explanation:** Look up the per-class model for an instance's class.

**Parameters:**
- `instance`: `Any` — The instance whose class model is looked up.

**Returns:** `PerClassConfidenceModel` — The fitted model for `type(instance)`.

**Implementation Details:**
- Key calls: `UnmodeledClassError`, `type`
- Raises: `UnmodeledClassError` (If no model was fitted for the instance's class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:247 (ConfidenceModel.threshold_for)`, `experiments/src/experiments/confidence_aware_eql/confidence_model.py:257 (ConfidenceModel.log_likelihood_of)`

#### `ConfidenceModel.threshold`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L227-L237`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L227-L237) (11 LOC)

```python
@property
def threshold(self) -> float
```

**Explanation:** The familiarity threshold, when exactly one class was fitted.

**Returns:** `float` — Returns `next(iter(self.models_by_class.values())).threshold`.

**Implementation Details:**
- Key calls: `next`, `iter`, `self.models_by_class.values`, `len`, `AmbiguousThresholdError`, `list`
- Raises: `AmbiguousThresholdError` (If more than one class was fitted, since the threshold then depends on which class an instance belongs to; use `threshold_for` instead.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:52 (UnfamiliarInstanceError.error_message)`, `experiments/src/experiments/confidence_aware_eql/confidence_model.py:146 (PerClassConfidenceModel.fit)`, `experiments/src/experiments/confidence_aware_eql/confidence_model.py:247 (ConfidenceModel.threshold_for)`
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:77 (test_unfamiliar_instance_raises_unfamiliar_instance_error)`, `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:78 (test_unfamiliar_instance_raises_unfamiliar_instance_error)`

#### `ConfidenceModel.threshold_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L239-L247`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L239-L247) (9 LOC)

```python
def threshold_for(self, instance: Any) -> float
```

**Explanation:** Return the familiarity threshold that applies to an instance's class.

**Parameters:**
- `instance`: `Any` — The instance whose class's threshold is looked up.

**Returns:** `float` — The familiarity threshold of the instance's class.

**Implementation Details:**
- Key calls: `self._model_for`
- Raises: `UnmodeledClassError` (If no model was fitted for the instance's class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:85 (ConfidenceGuardObserver.on_conclusions_processed)`, `experiments/src/experiments/confidence_aware_eql/confidence_model.py:268 (ConfidenceModel.is_familiar)`

#### `ConfidenceModel.log_likelihood_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L249-L257`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L249-L257) (9 LOC)

```python
def log_likelihood_of(self, instance: Any) -> float
```

**Explanation:** Return the log-likelihood of a single object under its class's model.

**Parameters:**
- `instance`: `Any` — The object whose familiarity is scored.

**Returns:** `float` — The instance's log-likelihood under its class's fitted circuit.

**Implementation Details:**
- Key calls: `self._model_for(instance).log_likelihood_of`, `self._model_for`
- Raises: `UnmodeledClassError` (If no model was fitted for the instance's class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 3)
- Intra-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:84 (ConfidenceGuardObserver.on_conclusions_processed)`, `experiments/src/experiments/confidence_aware_eql/confidence_model.py:268 (ConfidenceModel.is_familiar)`
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_model.py:55 (test_familiar_cup_scores_higher_than_impossible_cup)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:56 (test_familiar_cup_scores_higher_than_impossible_cup)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:81 (test_every_familiar_object_scores_a_finite_log_likelihood)`

#### `ConfidenceModel.is_familiar`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_model.py:L259-L268`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py#L259-L268) (10 LOC)

```python
def is_familiar(self, instance: Any) -> bool
```

**Explanation:** Whether an object is familiar under its class's model.

**Parameters:**
- `instance`: `Any` — The object to judge.

**Returns:** `bool` — `True` when the object's log-likelihood is at or above its class's familiarity threshold, `False` otherwise.

**Implementation Details:**
- Key calls: `self.log_likelihood_of`, `self.threshold_for`
- Raises: `UnmodeledClassError` (If no model was fitted for the instance's class.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_model.py:67 (test_familiar_cup_is_accepted_and_impossible_cup_is_flagged)`, `test/experiments_test/confidence_aware_eql/test_confidence_model.py:68 (test_familiar_cup_is_accepted_and_impossible_cup_is_flagged)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:115 (test_generated_objects_flow_into_the_confidence_model_unchanged)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:116 (test_generated_objects_flow_into_the_confidence_model_unchanged)`
