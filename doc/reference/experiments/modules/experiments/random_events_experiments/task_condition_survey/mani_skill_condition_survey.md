[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.mani_skill_condition_survey`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py) (115 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Configures static condition extraction for the ManiSkill benchmark (`ManiSkillPredicateVocabulary`, `ManiSkillConditionSurvey`). Targets each task class's `evaluate` method with `ReturnedEntry(key='success')` and classifies PyTorch/ManiSkill predicates (`is_static`, `is_grasping`, `norm`, `dist`, `qpos`, `contact`, etc.) into discrete vs. continuous predicate kinds.

> **Module docstring:** This module reads the success condition every ManiSkill task states.

ManiSkill states a task's condition in `evaluate`, which returns the outcome as the
`success` entry of a mapping that also carries diagnostic measurements. Its conditions
are evaluated over a batch of environments at once, so they combine their parts with the
element-wise operators rather than with the boolean keywords.

The suite is read from source and never imported, so no simulator, no GPU and no
installation of ManiSkill's own dependencies is involved.

## Contents

- **Classes:** [`ManiSkillPredicateVocabulary`](#class-maniskillpredicatevocabulary) (0 methods), [`ManiSkillConditionSurvey`](#class-maniskillconditionsurvey) (1 methods)

## Classes

### Class `ManiSkillPredicateVocabulary`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py:L33-L80`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py#L33-L80) | **Bases:** `PredicateVocabulary` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 4 test

Classifies the predicates ManiSkill's success conditions apply.

A predicate whose threshold the task itself writes bounds a continuous quantity,
while one the task names without a threshold states a relation over a finite domain.
So `is_static(0.2)` bounds a joint velocity and counts as continuous, whereas
`is_grasping(cube)` names a contact relation and counts as discrete.

> **Note:** `is_grasping` is internally a bound on contact force and approach angle.
    Reading it as a relation is the same helper opacity the RoboCasa reading has, and
    is a limitation of classifying predicates at the level a task applies them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exact_kinds` | `dict[str, PredicateKind]` | `field(default_factory=lambda: {'self.agent.is_static': PredicateKind.CONTINUOUS, 'self.agent.is_grasping': PredicateKind.DISCRETE, 'torch.abs': PredicateKind.CONTINUOUS, 'abs': PredicateKind.CONTINUOUS, 'torch.max': PredicateKind.CONTINUOUS, 'torch.min': PredicateKind.CONTINUOUS, 'torch.sum': PredicateKind.CONTINUOUS})` | Kinds of the predicates the suite applies most often, keyed by dotted name. |
| `name_rules` | `tuple[PredicateNameRule, ...]` | `(PredicateNameRule('norm', PredicateKind.CONTINUOUS), PredicateNameRule('dist', PredicateKind.CONTINUOUS), PredicateNameRule('angle', PredicateKind.CONTINUOUS), PredicateNameRule('contact_forces', PredicateKind.CONTINUOUS), PredicateNameRule('_thresh', PredicateKind.CONTINUOUS), PredicateNameRule('pose.p', PredicateKind.CONTINUOUS), PredicateNameRule('qpos', PredicateKind.CONTINUOUS), PredicateNameRule('qvel', PredicateKind.CONTINUOUS), PredicateNameRule('is_grasp', PredicateKind.DISCRETE), PredicateNameRule('is_static', PredicateKind.CONTINUOUS), PredicateNameRule('contact', PredicateKind.DISCRETE), PredicateNameRule('is_', PredicateKind.DISCRETE), PredicateNameRule('has_', PredicateKind.DISCRETE))` | Rules recognising the long tail of per-task predicates by naming convention, consulted in order once no exact name matched. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ManiSkillConditionSurvey`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py:L87-L115`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py#L87-L115) | **Bases:** `ComputedConditionReader` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Reads every ManiSkill task's success condition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vocabulary` | `PredicateVocabulary` | `field(default_factory=ManiSkillPredicateVocabulary)` | Classifies the predicates ManiSkill's conditions apply. |
| `condition_method_name` | `ClassVar[str]` | `'evaluate'` | ManiSkill states a task's condition in `evaluate`. |
| `outcome` | `ClassVar[StatedOutcome]` | `ReturnedEntry(key='success')` | `evaluate` returns the outcome as the `success` entry of a mapping. |

#### `ManiSkillConditionSurvey.for_installed_mani_skill`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py:L110-L115`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py#L110-L115) (6 LOC)

```python
@classmethod
def for_installed_mani_skill(cls) -> ManiSkillConditionSurvey
```

**Explanation:** Implementation defined in source.

**Returns:** `ManiSkillConditionSurvey` — A survey reading the task definitions of the installed ManiSkill.

**Implementation Details:**
- Key calls: `cls`, `cls.installed_source_directory`
- Raises: `SuiteSourceNotFound` (When ManiSkill is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:477 (main)`
