[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.robocasa_condition_survey`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py) (114 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Configures static condition extraction for the RoboCasa kitchen benchmark (`RoboCasaPredicateVocabulary`, `RoboCasaConditionSurvey`). Reads `_check_success` methods with `ReturnedValue()` and classifies RoboCasa object utility (`OU.*`) checks and fixture predicates into discrete and continuous kinds without importing RoboCasa or MuJoCo.

> **Module docstring:** This module reads the success condition every RoboCasa task states.

RoboCasa states a task's condition in `_check_success`, returning it directly, and
names its predicates after the object utilities the suite provides.

The suite is read from source and never imported, so neither RoboCasa's own version
assertions nor its assets are involved.

## Contents

- **Classes:** [`RoboCasaPredicateVocabulary`](#class-robocasapredicatevocabulary) (0 methods), [`RoboCasaConditionSurvey`](#class-robocasaconditionsurvey) (1 methods)

## Classes

### Class `RoboCasaPredicateVocabulary`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py:L31-L79`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py#L31-L79) | **Bases:** `PredicateVocabulary` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Classifies the predicates RoboCasa's success conditions apply.

Recognises the frequent predicates by their exact name and the long tail by naming
convention, so a task using a per-fixture check the survey has never seen is still
classified rather than silently dropped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exact_kinds` | `dict[str, PredicateKind]` | `field(default_factory=lambda: {'OU.gripper_obj_far': PredicateKind.CONTINUOUS, 'OU.gripper_fxtr_far': PredicateKind.CONTINUOUS, 'OU.obj_fixture_bbox_min_dist': PredicateKind.CONTINUOUS, 'self.dist_between_obj': PredicateKind.CONTINUOUS, 'OU.check_obj_in_receptacle': PredicateKind.DISCRETE, 'OU.obj_inside_of': PredicateKind.DISCRETE, 'OU.check_obj_fixture_contact': PredicateKind.DISCRETE, 'OU.check_obj_any_counter_contact': PredicateKind.DISCRETE, 'self.check_contact': PredicateKind.DISCRETE, 'abs': PredicateKind.CONTINUOUS, 'np.abs': PredicateKind.CONTINUOUS, 'min': PredicateKind.CONTINUOUS, 'max': PredicateKind.CONTINUOUS, 'isinstance': PredicateKind.DISCRETE, 'hasattr': PredicateKind.DISCRETE})` | Kinds of the predicates the suite applies most often, keyed by dotted name. |
| `name_rules` | `tuple[PredicateNameRule, ...]` | `(PredicateNameRule('_far', PredicateKind.CONTINUOUS), PredicateNameRule('_dist', PredicateKind.CONTINUOUS), PredicateNameRule('norm', PredicateKind.CONTINUOUS), PredicateNameRule('close_to', PredicateKind.CONTINUOUS), PredicateNameRule('check_', PredicateKind.DISCRETE), PredicateNameRule('is_', PredicateKind.DISCRETE), PredicateNameRule('has_', PredicateKind.DISCRETE), PredicateNameRule('get_state', PredicateKind.DISCRETE), PredicateNameRule('_state', PredicateKind.DISCRETE), PredicateNameRule('inside_of', PredicateKind.DISCRETE), PredicateNameRule('_on_', PredicateKind.DISCRETE))` | Rules recognising the long tail of per-fixture predicates by naming convention, consulted in order once no exact name matched. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoboCasaConditionSurvey`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py:L86-L114`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py#L86-L114) | **Bases:** `ComputedConditionReader` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Reads every RoboCasa task's success condition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vocabulary` | `PredicateVocabulary` | `field(default_factory=RoboCasaPredicateVocabulary)` | Classifies the predicates RoboCasa's conditions apply. |
| `condition_method_name` | `ClassVar[str]` | `'_check_success'` | RoboCasa states a task's condition in `_check_success`. |
| `outcome` | `ClassVar[StatedOutcome]` | `ReturnedValue()` | `_check_success` returns the outcome itself. |

#### `RoboCasaConditionSurvey.for_installed_robocasa`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py:L107-L114`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py#L107-L114) (8 LOC)

```python
@classmethod
def for_installed_robocasa(cls) -> RoboCasaConditionSurvey
```

**Explanation:** Implementation defined in source.

**Returns:** `RoboCasaConditionSurvey` — A survey reading the task definitions of the installed RoboCasa.

**Implementation Details:**
- Key calls: `cls`, `cls.installed_source_directory`
- Raises: `SuiteSourceNotFound` (When RoboCasa is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:470 (main)`
