[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py) (141 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Defines structured StepMix column-schema builders (`MeasurementBlock`, `GaussianBlock`, `CategoricalBlock`, `Measurement`) that translate continuous and discrete `Variable` lists into StepMix's `measurement` dictionary specification.

> **Module docstring:** The description of the columns a StepMix mixture is fitted on.

## Contents

- **Classes:** [`MeasurementBlock`](#class-measurementblock) (4 methods), [`GaussianBlock`](#class-gaussianblock) (4 methods), [`CategoricalBlock`](#class-categoricalblock) (3 methods), [`Measurement`](#class-measurement) (2 methods)

## Classes

### Class `MeasurementBlock`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L19-L49`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L19-L49) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Columns that StepMix models with one measurement model.

#### `MeasurementBlock.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L26-L29`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L26-L29) (4 LOC)

```python
@property
@abstractmethod
def name(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The key of the block in StepMix's description and parameters.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.GaussianBlock.name`, `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.CategoricalBlock.name`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:103 (CategoricalBlock.name)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:141 (Measurement.to_stepmix)`

#### `MeasurementBlock.model`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L33-L36`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L33-L36) (4 LOC)

```python
@property
@abstractmethod
def model(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — StepMix's name of the measurement model.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.GaussianBlock.model`, `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.CategoricalBlock.model`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:49 (MeasurementBlock.to_stepmix)`

#### `MeasurementBlock.number_of_columns`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L40-L43`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L40-L43) (4 LOC)

```python
@property
@abstractmethod
def number_of_columns(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of columns of the block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.GaussianBlock.number_of_columns`, `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.CategoricalBlock.number_of_columns`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:49 (MeasurementBlock.to_stepmix)`

#### `MeasurementBlock.to_stepmix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L45-L49`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L45-L49) (5 LOC)

```python
def to_stepmix(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The block as StepMix describes it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.GaussianBlock.to_stepmix`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:86 (GaussianBlock.to_stepmix)`

### Class `GaussianBlock`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L53-L86`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L53-L86) | **Bases:** `MeasurementBlock` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

The continuous variables, modelled by one Gaussian per component.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[Continuous]` | *(required)* | The variables, in the order of their columns. |
| `covariance_type` | `CovarianceType` | *(required)* | The shape of the covariances. |
| `covariance_regularization` | `float` | *(required)* | The regularization added to the diagonal of the covariances. |

#### `GaussianBlock.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L74-L75`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L74-L75) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'continuous'`.

**Returns:** `str` — The key of the block in StepMix's description and parameters.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.name`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:131 (StepMixModel.fit)`

#### `GaussianBlock.model`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L78-L79`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L78-L79) (2 LOC)

```python
@property
def model(self) -> str
```

**Explanation:** Read-only property returning `self.covariance_type.stepmix_model`.

**Returns:** `str` — StepMix's name of the measurement model.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.model`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:117 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:118 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:120 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:129 (StepMixModel.fit)`

#### `GaussianBlock.number_of_columns`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L82-L83`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L82-L83) (2 LOC)

```python
@property
def number_of_columns(self) -> int
```

**Explanation:** Read-only property returning `len(self.variables)`.

**Returns:** `int` — The number of columns of the block.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.number_of_columns) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.number_of_columns`

#### `GaussianBlock.to_stepmix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L85-L86`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L85-L86) (2 LOC)

```python
def to_stepmix(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The block as StepMix describes it.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_stepmix`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.to_stepmix`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:141 (Measurement.to_stepmix)`

### Class `CategoricalBlock`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L90-L111`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L90-L111) | **Bases:** `MeasurementBlock` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

One symbolic or integer variable, modelled by one categorical distribution per
component.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Symbolic \| Integer` | *(required)* | The variable, whose column holds the code of each row's outcome. |

#### `CategoricalBlock.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L102-L103`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L102-L103) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `f'discrete {self.variable.name}'`.

**Returns:** `str` — The key of the block in StepMix's description and parameters.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.name`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:141 (Measurement.to_stepmix)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:101 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:125 (StepMixModel.fit)`

#### `CategoricalBlock.model`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L106-L107`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L106-L107) (2 LOC)

```python
@property
def model(self) -> str
```

**Explanation:** Read-only property returning `'categorical'`.

**Returns:** `str` — StepMix's name of the measurement model.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.model`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:117 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:118 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:120 (StepMixModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:129 (StepMixModel.fit)`

#### `CategoricalBlock.number_of_columns`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L110-L111`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L110-L111) (2 LOC)

```python
@property
def number_of_columns(self) -> int
```

**Explanation:** Read-only property returning `1`.

**Returns:** `int` — The number of columns of the block.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.number_of_columns) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.structure.gaussian_mixture.measurement.MeasurementBlock.number_of_columns`

### Class `Measurement`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L115-L141`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L115-L141) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

All columns of the data, as StepMix's `measurement` parameter describes them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gaussian` | `GaussianBlock \| None` | *(required)* | The block of the continuous columns, which lead the data, if there are any. |
| `categorical` | `list[CategoricalBlock]` | *(required)* | One block per discrete column, in the order of the columns. |

#### `Measurement.blocks`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L131-L135`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L131-L135) (5 LOC)

```python
@property
def blocks(self) -> list[MeasurementBlock]
```

**Explanation:** Read-only property returning `([self.gaussian] if self.gaussian else []) + self.categorical`.

**Returns:** `list[MeasurementBlock]` — All blocks, in the order of their columns.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 33)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:141 (Measurement.to_stepmix)`
- Test references: `test/krrood_test/dataset/stacking_blocks.py:216 (PutOnTray.effects)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:284 (test_insertion_effect_appends_to_the_collection)`, `test/krrood_test/test_planning/test_effect.py:84 (test_effect_changes_each_selected_binding_once)`, `test/krrood_test/test_planning/test_effect.py:89 (test_effect_changes_each_selected_binding_once)`, `test/krrood_test/test_planning/test_effect.py:113 (test_inserting_an_element_of_the_wrong_type_is_rejected)` (+28 more)

#### `Measurement.to_stepmix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:L137-L141`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py#L137-L141) (5 LOC)

```python
def to_stepmix(self) -> dict[str, dict[str, Any]]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, dict[str, Any]]` — The value of StepMix's `measurement` parameter.

**Implementation Details:**
- Key calls: `block.to_stepmix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:117 (StepMixModel.fit)`
