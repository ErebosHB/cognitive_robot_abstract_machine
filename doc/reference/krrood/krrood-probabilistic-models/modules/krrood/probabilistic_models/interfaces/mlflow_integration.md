[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.interfaces.mlflow_integration`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py) (72 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 1 top-level functions, 4 total functions/methods (3 active, 0 test-only, 1 unreferenced)

## Overview

Integrates `ProbabilisticModel` with MLflow via `ProbabilisticModelWrapper` (an `mlflow.pyfunc.PythonModel` that loads serialized JSON models via `from_json` and serves `log_likelihood` predictions) and `infer_signature`, which maps `Continuous`, `Symbolic`, and `Integer` variables to an MLflow `ModelSignature`.

> **Module docstring:** Logging probabilistic models to MLflow as Python models that answer likelihood queries.

## Contents

- **Top-Level Functions:** [`infer_signature`](#infer_signature)
- **Classes:** [`ProbabilisticModelWrapper`](#class-probabilisticmodelwrapper) (3 methods)

## Top-Level Functions

### `infer_signature`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:L48-L72`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py#L48-L72) (25 LOC)

```python
def infer_signature(model: ProbabilisticModel) -> ModelSignature
```

**Explanation:** Constructs an MLflow `ModelSignature` from a `ProbabilisticModel`'s `variables` schema by mapping `Continuous` variables to `DataType.float`, `Symbolic` to `DataType.string`, and `Integer` to `DataType.integer` as optional `ColSpec` inputs (raising `ValueError` on unknown variable types).

**Contract (Docstring):** Infer the signature of a probabilistic model.

**Parameters:**
- `model`: `ProbabilisticModel` — The model to infer the signature from.

**Returns:** `ModelSignature` — The inferred signature.

**Implementation Details:**
- Key calls: `ModelSignature`, `Schema`, `isinstance`, `inputs.append`, `ColSpec`, `ValueError`, `type`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/mlflow_example.py:63 (<module>)`

## Classes

### Class `ProbabilisticModelWrapper`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:L20-L45`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py#L20-L45) | **Bases:** `mlflow.pyfunc.PythonModel` | **Class references:** 2 prod, 0 test

Wrapper for a probabilistic model to be used with MLflow.

The wrapper requires the artifact "model_path" to contain a path to a file that can
be parsed using the SubclassJSONSerializer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel \| None` | `None` |  |

#### `ProbabilisticModelWrapper.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:L30-L32`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py#L30-L32) (3 LOC)

```python
def __init__(self, model: ProbabilisticModel | None=None)
```

**Explanation:** Initializes the MLflow `PythonModel` wrapper with an optional in-memory `ProbabilisticModel` (`self.model`) before calling `super().__init__()`.

**Parameters:**
- `model`: `ProbabilisticModel | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.model`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticModelWrapper.load_context`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:L34-L37`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py#L34-L37) (4 LOC)

```python
def load_context(self, context)
```

**Explanation:** MLflow `PythonModel` lifecycle hook called when loading a logged artifact. Reads the JSON file referenced by `context.artifacts['model_path']` and reconstructs `self.model` via `krrood.adapters.json_serializer.from_json`.

**Parameters:**
- `context`

**Implementation Details:**
- Mutates state: `self.model`
- Key calls: `from_json`, `open`, `json.load`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticModelWrapper.predict`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:L39-L45`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py#L39-L45) (7 LOC)

```python
def predict(self, context: Any, model_input: npt.NDArray) -> npt.NDArray
```

**Explanation:** MLflow `PythonModel` inference hook that evaluates row-wise log-likelihoods on `model_input` (`npt.NDArray`) by delegating directly to `self.model.log_likelihood(events=model_input)`.

**Parameters:**
- `context`: `Any` — The context MLflow loads the model in.
- `model_input`: `npt.NDArray` — Rows of values of the variables of the model.

**Returns:** `npt.NDArray` — The log-likelihood of every row under the model.

**Implementation Details:**
- Key calls: `self.model.log_likelihood`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:366 (LatentVariableDistillation.latent_states)`, `robokudo/src/robokudo/annotators/human_and_pose.py:325 (HumanAndPoseAnnotator._predict)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:358 (YoloAnnotator._detect)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:508 (YoloAnnotator._detection_mask)`
