[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.controller`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py) (143 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ModelController`, the central MVC state holder for the PySide6 probabilistic model GUI. Manages the active `ProbabilisticModel`, maps variable names to objects, precomputes univariate prior marginals (`calculate_priors`), deserializes `ProbabilisticCircuit` JSON files (`load_model_from_json_file`), and executes conditional probability, posterior truncation, and mode inference queries.

> **Module docstring:** The state of the model GUI: the loaded model and the queries asked of it.

## Contents

- **Classes:** [`ModelController`](#class-modelcontroller) (7 methods)

## Classes

### Class `ModelController`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L24-L143`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L24-L143) | **Decorators:** `@dataclass` | **Class references:** 11 prod, 7 test

Controller for managing the state and operations of a ProbabilisticModel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel \| None` | `None` | The probabilistic model being managed. |
| `variable_map` | `dict[str, Variable]` | `field(default_factory=dict)` | A mapping from variable names to variable objects. |
| `priors` | `VariableMap \| None` | `None` | The prior distributions for all variables in the model. |

#### `ModelController.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L44-L51`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L44-L51) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the controller.

If a model is provided, sets it.

**Implementation Details:**
- Key calls: `self.set_model`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ModelController.set_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L53-L59`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L53-L59) (7 LOC)

```python
def set_model(self, model: ProbabilisticModel) -> None
```

**Explanation:** Sets the current model and updates related states.

**Parameters:**
- `model`: `ProbabilisticModel`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.model`, `self.priors`, `self.variable_map`
- Key calls: `self.calculate_priors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:51 (ModelController.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:143 (ModelController.load_model_from_json_file)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/conftest.py:83 (controller)`, `test/krrood_probabilistic_models_test/test_gui/test_homepage.py:13 (test_setting_a_model_records_its_variables_and_their_priors)`, `test/krrood_probabilistic_models_test/test_gui/test_homepage.py:35 (test_home_widget_lists_the_variables_of_a_model_set_later)`

#### `ModelController.calculate_priors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L61-L71`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L61-L71) (11 LOC)

```python
def calculate_priors(self) -> VariableMap
```

**Explanation:** Calculates the prior distributions (marginals) for all variables in the model.

**Returns:** `VariableMap`

**Implementation Details:**
- Key calls: `self.model.marginal`, `VariableMap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:59 (ModelController.set_model)`

#### `ModelController.calculate_probability`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L73-L94`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L73-L94) (22 LOC)

```python
def calculate_probability(self, query: Event, evidence: Event) -> float
```

**Explanation:** Calculates P(query | evidence) = P(query AND evidence) / P(evidence).

**Parameters:**
- `query`: `Event`
- `evidence`: `Event`

**Returns:** `float`

**Implementation Details:**
- Key calls: `self.model.probability`, `query.intersection_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:197 (QueryWidget.on_calculate)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:112 (test_probability_of_a_query_given_evidence)`

#### `ModelController.calculate_posterior`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L96-L113`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L96-L113) (18 LOC)

```python
def calculate_posterior(self, evidence: Event) -> ProbabilisticModel | None
```

**Explanation:** Calculates the posterior distribution given evidence.

**Parameters:**
- `evidence`: `Event`

**Returns:** `ProbabilisticModel | None`

**Implementation Details:**
- Key calls: `self.model.truncated`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:275 (PosteriorWidget.on_calculate)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:47 (test_posterior_holds_all_mass_inside_the_evidence)`

#### `ModelController.calculate_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L115-L133`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L115-L133) (19 LOC)

```python
def calculate_mode(self, evidence: Event) -> Mode | None
```

**Explanation:** Calculates the mode of the model given evidence.

**Parameters:**
- `evidence`: `Event`

**Returns:** `Mode | None`

**Implementation Details:**
- Key calls: `self.model.truncated`, `truncation.distribution.mode`, `self.model.mode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:260 (ModeWidget.on_calculate)`

#### `ModelController.load_model_from_json_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:L135-L143`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py#L135-L143) (9 LOC)

```python
def load_model_from_json_file(self, file_path: str) -> None
```

**Explanation:** Loads a ProbabilisticCircuit model from a JSON file.

**Parameters:**
- `file_path`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `open`, `json.load`, `ProbabilisticCircuit.from_json`, `self.set_model`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:176 (MainWindow.load_model)`
