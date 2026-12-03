[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.records`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py) (153 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 5 classes, 0 top-level functions, 2 total functions/methods (1 active, 1 test-only, 0 unreferenced)

## Overview

Defines the data model for behaviour trials: base dataclasses `TrialParameters`, `TrialMeasurements`, and generic `Trial[ParametersTypeVar, MeasurementsTypeVar]` (holding parameters, measurements, `succeeded`, and `starting_state_id`), plus `InformedField` and `AdoptedValue` for linking trial parameters to target action dataclass defaults with validation in `__post_init__`.

> **Module docstring:** What one trial of a behaviour varies by, what was measured while it ran, and whether it
succeeded.

## Contents

- **Classes:** [`InformedField`](#class-informedfield) (2 methods), [`AdoptedValue`](#class-adoptedvalue) (0 methods), [`TrialParameters`](#class-trialparameters) (0 methods), [`TrialMeasurements`](#class-trialmeasurements) (0 methods), [`Trial`](#class-trial) (0 methods)

## Classes

### Class `InformedField`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L23-L67`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L23-L67) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 7 test

A field of an action whose default a parameter of trials informs, so that the value
that worked best becomes that default.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameter` | `Attribute` | *(required)* | The parameter, reached from a variable of the parameters, such as `variable(ThrowParameters, domain=[]).angle`. |
| `informed` | `Attribute` | *(required)* | The field of the action, reached from a variable of the action. |

#### `InformedField.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L40-L53`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L40-L53) (14 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `dataclasses.fields`, `InformedFieldMissing`
- Raises: `InformedFieldMissing` (If the parameter or the field is not declared by the dataclass it is reached from, such as when it is misspelt.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InformedField.current_default`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L56-L67`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L56-L67) (12 LOC)

```python
@property
def current_default(self) -> Any
```

**Explanation:** The default the field has now, or `dataclasses.MISSING` when it has none.

**Returns:** `Any`

**Implementation Details:**
- Key calls: `informed.default_factory`, `dataclasses.fields`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:671 (test_an_informed_field_knows_the_default_it_would_replace)`

### Class `AdoptedValue`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L71-L85`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L71-L85) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The value of a parameter that worked best, to become the default of the field of an
action it informs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `informed_field` | `InformedField` | *(required)* | The field whose default the parameter informs. |
| `value` | `Any` | *(required)* | The value of the parameter. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrialParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L92-L95`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L92-L95) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Everything one trial of a behaviour varies by, each a feature of the trial.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrialMeasurements`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L99-L103`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L99-L103) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

What was measured while a trial ran, such as the pose actually reached or the
contacts made, which may mediate between the parameters and the outcome.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Trial`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L120-L147`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py#L120-L147) | **Bases:** `Generic[ParametersTypeVar, MeasurementsTypeVar]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

One try of a behaviour, with what came of it.

A subclass binds the parameters and the measurements, and may keep more, such as the
stage that failed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameters` | `ParametersTypeVar` | *(required)* | What the trial varied by. |
| `measurements` | `MeasurementsTypeVar` | *(required)* | What was measured while the trial ran. |
| `succeeded` | `bool` | *(required)* | Whether the trial did what it was tried for. |
| `starting_state_id` | `int \| None` | `None` | The database id of the state the trial started from; `None` while it is not stored. |

*No methods defined directly on this class (pure data/enum/marker class).*
