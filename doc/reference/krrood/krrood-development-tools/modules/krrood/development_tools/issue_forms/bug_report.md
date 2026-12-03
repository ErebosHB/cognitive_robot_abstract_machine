[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.issue_forms.bug_report`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py) (79 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (1 active, 0 test-only, 4 unreferenced)

## Overview

Defines the shipped `BugReportIssueForm(IssueForm)` class with `IssueType.BUG` and three structured `TextArea` fields (`describe-the-issue`, `reproduce-the-code-example` with Python highlighting, and `error-message` with Shell highlighting), emitted into `.github/ISSUE_TEMPLATE/bug-report.yml`.

> **Module docstring:** The bug report form, which `krrood issue-forms` writes into every repository's
`.github/ISSUE_TEMPLATE` alongside the repository's own forms.

## Contents

- **Classes:** [`BugReportIssueForm`](#class-bugreportissueform) (5 methods)

## Classes

### Class `BugReportIssueForm`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L19-L79`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py#L19-L79) | **Bases:** `IssueForm` | **Class references:** 0 prod, 0 test

The report of code that behaves differently from its documentation or intent.

#### `BugReportIssueForm.description`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L25-L26`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py#L25-L26) (2 LOC)

```python
@classproperty
def description(cls) -> str
```

**Explanation:** Classproperty returning the one-sentence description shown next to the Bug Report template in GitHub's issue chooser (`"Report code that behaves differently from its documentation or intent."`).

**Inherited Contract (`krrood.development_tools.issue_forms.issue_form.IssueForm.description`):** What the form is for, which GitHub shows next to its title when a reporter picks
a form.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 7)
- Overrides: `krrood.development_tools.issue_forms.issue_form.IssueForm.description`
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:520 (MutagenesisDoQuery.run)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:372 (UnreadCondition.__call__)`, `experiments/src/experiments/sage_10k/demos.py:292 (Sage10kTVStudioDemo.book_to_pick)`, `experiments/src/experiments/sage_10k/demos.py:368 (Sage10kCraftsmanLobbyDemo.book_to_pick)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:164 (PreprocessedObject.from_sage10k_object)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:59 (CodeRuleViolation.render)` (+3 more)
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:437 (test_conversion_carries_the_datasets_free_text_through)`, `test/krrood_test/test_core_boundary/test_core_boundary.py:47 (test_no_core_module_imports_outside_core)`, `test/krrood_test/test_development_tools/test_field_accessor_definition.py:33 (test_a_hand_written_data_descriptor_and_a_dataclass_property_setter_are_reported)`, `test/krrood_test/test_development_tools/test_ruff_rules.py:179 (test_a_violation_names_the_lint_rule_ruff_reports)`, `test/krrood_test/test_ormatic/test_interface.py:195 (test_entity_and_derived)` (+2 more)

#### `BugReportIssueForm.issue_type`

- **Kind:** `classproperty` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L29-L33`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py#L29-L33) (5 LOC)

```python
@classproperty
def issue_type(cls) -> IssueType
```

**Explanation:** Every bug report is a `IssueType.BUG`.

**Returns:** `IssueType` — Returns `IssueType.BUG`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.issue_forms.issue_form.IssueForm.issue_type`

#### `BugReportIssueForm.issue_description`

- **Kind:** `classproperty` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L36-L47`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py#L36-L47) (12 LOC)

```python
@classproperty
def issue_description(cls) -> TextArea
```

**Explanation:** What goes wrong.

**Returns:** `TextArea` — Returns `TextArea(identifier='describe-the-issue', label='Describe the issue', description='What happens, in which situation, and what should happen instead.', required=True)`.

**Implementation Details:**
- Key calls: `TextArea`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BugReportIssueForm.code_example`

- **Kind:** `classproperty` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L50-L64`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py#L50-L64) (15 LOC)

```python
@classproperty
def code_example(cls) -> TextArea
```

**Explanation:** The script that makes the bug happen.

**Returns:** `TextArea` — Returns `TextArea(identifier='reproduce-the-code-example', label='Reproduce the code example', description='A short, self contained script that reproduces the problem and runs as it is with`.

**Implementation Details:**
- Key calls: `TextArea`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BugReportIssueForm.error_message`

- **Kind:** `classproperty` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L67-L79`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py#L67-L79) (13 LOC)

```python
@classproperty
def error_message(cls) -> TextArea
```

**Explanation:** What the script prints when the bug happens.

**Returns:** `TextArea` — Returns `TextArea(identifier='error-message', label='Error message', description='The full error message, if there is one, starting from `Traceback (most recent call last):`.', code_languag`.

**Implementation Details:**
- Key calls: `TextArea`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
