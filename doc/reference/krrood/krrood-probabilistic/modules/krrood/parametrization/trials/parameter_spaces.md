[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.parameter_spaces`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py) (212 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 4 classes, 0 top-level functions, 12 total functions/methods (10 active, 2 test-only, 0 unreferenced)

## Overview

Defines `ParameterSpace[ParametersTypeVar]` for declaratively specifying allowed trial parameter regions as EQL `Match` statements (recursively building underspecified patterns across nested dataclasses and mapping optimal values back to action defaults via `InformedField`/`AdoptedValue`), together with `ParameterSource` implementations (`DrawnParameters` and `GivenParameters`) that feed `TrialCampaign`.

> **Module docstring:** The values the parameters of a trial may take, and the parameters a campaign tries.

## Contents

- **Classes:** [`ParameterSpace`](#class-parameterspace) (9 methods), [`ParameterSource`](#class-parametersource) (1 methods), [`DrawnParameters`](#class-drawnparameters) (1 methods), [`GivenParameters`](#class-givenparameters) (1 methods)

## Classes

### Class `ParameterSpace`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L34-L146`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L34-L146) | **Bases:** `Generic[ParametersTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

The values the parameters of a trial may take, as a statement a model answers.

#### `ParameterSpace.conditions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L40-L51`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L40-L51) (12 LOC)

```python
@abstractmethod
def conditions(self, *, parameters: Match[ParametersTypeVar]) -> list[ConditionType]
```

**Explanation:** > **Note:**
    Reach a nested parameter through `parameters`, such as
    `parameters.offset.forward`, so the model's backend can bound it.

**Parameters:**
- `parameters`: `Match[ParametersTypeVar]` — The pattern of the parameters, to reach every parameter from.

**Returns:** `list[ConditionType]` — The conditions every draw meets, such as the bounds of each parameter.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:111 (ParameterSpace.statement)`

#### `ParameterSpace.pattern`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L53-L61`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L53-L61) (9 LOC)

```python
def pattern(self) -> Match[ParametersTypeVar]
```

**Explanation:** Implementation defined in source.

**Returns:** `Match[ParametersTypeVar]` — The pattern of the parameters, with every field left to be drawn.

**Implementation Details:**
- Key calls: `self.underspecified_pattern`, `self.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:110 (ParameterSpace.statement)`

#### `ParameterSpace.underspecified_pattern`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L64-L82`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L64-L82) (19 LOC)

```python
@classmethod
def underspecified_pattern(cls, *, parameter_type: type) -> Match
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameter_type`: `type` — The parameters or a dataclass nested in them.

**Returns:** `Match` — The pattern of the dataclass, with every field that is no dataclass left to be drawn.

**Implementation Details:**
- Recursive implementation.
- Key calls: `a(parameter_type)`, `a`, `dataclasses.is_dataclass`, `cls.underspecified_pattern`, `dataclasses.fields`, `get_type_hints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:57 (ParameterSpace.pattern)`

#### `ParameterSpace.informed_fields`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L85-L89`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L85-L89) (5 LOC)

```python
@classproperty
def informed_fields(cls) -> list[InformedField]
```

**Explanation:** The fields of actions whose defaults the parameters inform; none by default.

**Returns:** `list[InformedField]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:103 (ParameterSpace.adopted_values)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:658 (test_the_best_values_are_adopted_for_the_fields_they_inform)`

#### `ParameterSpace.adopted_values`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L91-L104`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L91-L104) (14 LOC)

```python
def adopted_values(self, *, parameters: ParametersTypeVar) -> list[AdoptedValue]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `ParametersTypeVar` — Parameters of this space, such as those that worked best.

**Returns:** `list[AdoptedValue]` — Their value for every field they inform.

**Implementation Details:**
- Key calls: `AdoptedValue`, `informed_field.parameter.apply_mapping_on_external_root`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:651 (test_the_best_values_are_adopted_for_the_fields_they_inform)`

#### `ParameterSpace.statement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L106-L111`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L106-L111) (6 LOC)

```python
def statement(self) -> Match[ParametersTypeVar]
```

**Explanation:** Implementation defined in source.

**Returns:** `Match[ParametersTypeVar]` — The statement of every parameters this space allows.

**Implementation Details:**
- Key calls: `parameters.where`, `self.conditions`, `self.pattern`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:129 (ParameterSpace.drawn_parameters)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:97 (test_the_statement_names_its_variables_like_the_features_of_the_parameters)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:318 (test_bowl_grasps_approach_from_above)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:329 (test_bowl_grasp_fingers_close_across_the_rim_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:344 (test_bowl_grasps_close_on_the_middle_of_the_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:119 (test_drawn_grasps_lie_where_the_annotation_states)` (+5 more)

#### `ParameterSpace.accepts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L113-L118`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L113-L118) (6 LOC)

```python
def accepts(self, *, parameters: ParametersTypeVar) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `ParametersTypeVar` — Drawn parameters.

**Returns:** `bool` — Whether they are tried; by default every draw is.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:134 (ParameterSpace.drawn_parameters)`

#### `ParameterSpace.drawn_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L120-L135`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L120-L135) (16 LOC)

```python
def drawn_parameters(self, *, number_of_draws: int, model_registry: ModelRegistry) -> list[ParametersTypeVar]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_draws`: `int` — How many parameters to draw.
- `model_registry`: `ModelRegistry` — Answers the statement of `statement`.

**Returns:** `list[ParametersTypeVar]` — The draws `accepts`; fewer than asked for where some are not.

**Implementation Details:**
- Key calls: `self.accepts`, `self.statement().limit(n=number_of_draws).evaluate`, `self.statement().limit`, `self.statement`, `ProbabilisticBackend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:194 (DrawnParameters.parameters_to_try)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:65 (drawn)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:108 (test_draws_the_space_does_not_accept_are_left_out)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:483 (many_drawn)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:613 (test_the_next_campaign_drawn_near_the_successes_succeeds_more_often)`

#### `ParameterSpace.conditions_within`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L138-L146`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L138-L146) (9 LOC)

```python
@staticmethod
def conditions_within(*, value: Attribute, bounds: Bounds[float]) -> list[ConditionType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Attribute` — A parameter, reached from the pattern of the parameters.
- `bounds`: `Bounds[float]` — Where it lies; the upper bound is excluded.

**Returns:** `list[ConditionType]` — The conditions that keep the parameter within the bounds.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/dataset/throwing_trials.py:257 (ThrowSpace.conditions)`, `test/krrood_test/dataset/throwing_trials.py:256 (ThrowSpace.conditions)`, `test/krrood_test/dataset/throwing_trials.py:255 (ThrowSpace.conditions)`

### Class `ParameterSource`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L153-L162`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L153-L162) | **Bases:** `Generic[ParametersTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Gives the parameters a campaign tries.

#### `ParameterSource.parameters_to_try`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L159-L162`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L159-L162) (4 LOC)

```python
@abstractmethod
def parameters_to_try(self) -> list[ParametersTypeVar]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[ParametersTypeVar]` — The parameters to try, each once, in the order they are tried.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.parametrization.trials.parameter_spaces.DrawnParameters.parameters_to_try`, `krrood.parametrization.trials.parameter_spaces.GivenParameters.parameters_to_try`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:133 (TrialCampaign.run)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:265 (test_a_single_worker_keeps_every_trial_it_tries)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:287 (test_several_workers_keep_every_trial_of_their_share)`

### Class `DrawnParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L166-L196`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L166-L196) | **Bases:** `ParameterSource[ParametersTypeVar]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Parameters a model draws from a space.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameter_space` | `ParameterSpace[ParametersTypeVar]` | *(required)* | What the parameters are drawn from. |
| `model_registry` | `ModelRegistry` | *(required)* | Answers the statement of `parameter_space`. |
| `number_of_draws` | `int` | `10` | How many parameters to draw; fewer are tried where the space does not accept some. |
| `draw_seed` | `int` | `0` | Seeds the draws, so the same source draws the same parameters. |

#### `DrawnParameters.parameters_to_try`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L191-L196`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L191-L196) (6 LOC)

```python
def parameters_to_try(self) -> list[ParametersTypeVar]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ParametersTypeVar]` — The parameters to try, each once, in the order they are tried.

**Implementation Details:**
- Key calls: `self.parameter_space.drawn_parameters`, `np.random.seed`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.trials.parameter_spaces.ParameterSource.parameters_to_try) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.parametrization.trials.parameter_spaces.ParameterSource.parameters_to_try`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:265 (test_a_single_worker_keeps_every_trial_it_tries)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:287 (test_several_workers_keep_every_trial_of_their_share)`

### Class `GivenParameters`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L200-L212`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L200-L212) | **Bases:** `ParameterSource[ParametersTypeVar]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

Parameters chosen beforehand, such as the most promising ones of an earlier
campaign, to retry them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameters` | `list[ParametersTypeVar]` | *(required)* | The parameters to try, in order. |

#### `GivenParameters.parameters_to_try`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L211-L212`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py#L211-L212) (2 LOC)

```python
def parameters_to_try(self) -> list[ParametersTypeVar]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ParametersTypeVar]` — The parameters to try, each once, in the order they are tried.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.trials.parameter_spaces.ParameterSource.parameters_to_try) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.parametrization.trials.parameter_spaces.ParameterSource.parameters_to_try`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:265 (test_a_single_worker_keeps_every_trial_it_tries)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:287 (test_several_workers_keep_every_trial_of_their_share)`
