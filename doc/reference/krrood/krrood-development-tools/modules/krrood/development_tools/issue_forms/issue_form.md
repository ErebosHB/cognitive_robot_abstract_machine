[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.issue_forms.issue_form`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py) (226 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (10 active, 0 test-only, 1 unreferenced)

## Overview

Provides the declarative GitHub issue-form model: `IssueType`, `CodeLanguage`, `TextArea` (with Markdown heading formatting and fenced code block extraction via `read_answer`), and abstract `IssueForm(ClassNamedDeclaration)` discovering `TextArea` classproperties across the MRO and parsing GitHub issue bodies via `find_text_area()` and `find_answer()`.

> **Module docstring:** GitHub issue forms declared as classes, each written into a YAML file of the repository's
`.github/ISSUE_TEMPLATE` directory.

## Contents

- **Classes:** [`IssueType`](#class-issuetype) (0 methods), [`CodeLanguage`](#class-codelanguage) (0 methods), [`TextArea`](#class-textarea) (3 methods), [`IssueForm`](#class-issueform) (8 methods)

## Classes

### Class `IssueType`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L21-L39`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L21-L39) | **Bases:** `StrEnum` | **Class references:** 4 prod, 3 test

The issue types an issue form can set, by the names GitHub organisations give them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CodeLanguage`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L45-L59`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L45-L59) | **Bases:** `StrEnum` | **Class references:** 4 prod, 2 test

The languages GitHub highlights the text of a text area as code in, by the names
the form file uses.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TextArea`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L63-L126`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L63-L126) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 7 test

A field of an issue form that the reporter fills with text of several lines,
rendered under its label as a section of the issue.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `str` | *(required)* | The identifier of the field, unique within its form, which links to the form can fill it by. |
| `label` | `str` | *(required)* | The heading of the field, in the form and in the issue. |
| `description` | `str \| None` | `None` | The explanation below the label of what the field asks for; none for a field its label explains. |
| `code_language` | `CodeLanguage \| None` | `None` | The language the text is highlighted as code in; none for prose. |
| `required` | `bool` | `False` | Whether the form refuses an issue with the field left empty. |

#### `TextArea.unanswered_placeholder`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L97-L101`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L97-L101) (5 LOC)

```python
@classproperty
def unanswered_placeholder(cls) -> str
```

**Explanation:** What GitHub writes into an issue in place of the answer to a field left empty.

**Returns:** `str` — Returns `'_No response_'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:118 (TextArea.read_answer)`

#### `TextArea.heading`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L104-L108`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L104-L108) (5 LOC)

```python
@property
def heading(self) -> str
```

**Explanation:** The line GitHub writes above the answer to the field in an issue's body.

**Returns:** `str` — Returns `f'### {self.label}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:218 (IssueForm.find_answer)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:220 (IssueForm.find_answer)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:449 (test_agents_md_command_adds_the_project_rules)`

#### `TextArea.read_answer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L110-L126`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L110-L126) (17 LOC)

```python
def read_answer(self, *, section: str) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `section`: `str` — The lines of an issue's body between `heading` and the next field's heading.

**Returns:** `str | None` — The answer the section holds, code without its fence; none for a field left empty.

**Implementation Details:**
- Key calls: `'\n'.join`, `len`, `lines[0].startswith`, `answer.splitlines`, `section.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:226 (IssueForm.find_answer)`

### Class `IssueForm`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L132-L226`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L132-L226) | **Bases:** `ClassNamedDeclaration`, `ABC` | **Class references:** 8 prod, 8 test

An issue form, declared as a class named after it followed by `IssueForm`, whose
fields are its classproperties returning a `TextArea`.

#### `IssueForm.name_suffix`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L139-L143`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L139-L143) (5 LOC)

```python
@classproperty
def name_suffix(cls) -> str
```

**Explanation:** `IssueForm`, as `ClassNamedDeclaration.name_suffix` asks for.

**Returns:** `str` — Returns `'IssueForm'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix`

#### `IssueForm.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L146-L151`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L146-L151) (6 LOC)

```python
@classproperty
def name(cls) -> str
```

**Explanation:** The name the form is looked up by: the words of its topic in lower case, joined
by hyphens.

**Returns:** `str` — Returns `'-'.join((word.lower() for word in cls.topic_words))`.

**Implementation Details:**
- Key calls: `'-'.join`, `word.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:159 (IssueForm.path)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:204 (IssueForm.find_text_area)`

#### `IssueForm.path`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L154-L159`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L154-L159) (6 LOC)

```python
@classproperty
def path(cls) -> Path
```

**Explanation:** Where the form's file lies, relative to the repository root, named by
`name`.

**Returns:** `Path` — Returns `Path('.github') / 'ISSUE_TEMPLATE' / f'{cls.name}.yml'`.

**Implementation Details:**
- Key calls: `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:68 (IssueFormFile.path)`
- Test references: `test/krrood_test/test_development_tools/test_issue_form_files.py:44 (test_an_issue_form_lies_in_the_issue_template_directory_in_kebab_case)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:155 (test_issue_forms_command_writes_every_form_file)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:166 (test_issue_forms_check_fails_on_an_edited_file_without_rewriting_it)`

#### `IssueForm.description`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L163-L167`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L163-L167) (5 LOC)

```python
@classproperty
@abstractmethod
def description(cls) -> str
```

**Explanation:** What the form is for, which GitHub shows next to its title when a reporter picks
a form.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.development_tools.issue_forms.bug_report.BugReportIssueForm.description`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:207 (ConversionOrderCycle.error_message)`

#### `IssueForm.issue_type`

- **Kind:** `classproperty` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L170-L175`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L170-L175) (6 LOC)

```python
@classproperty
def issue_type(cls) -> IssueType | None
```

**Explanation:** The issue type GitHub sets on every issue opened with the form, which the
repository's organisation has to define; none to set no type.

**Returns:** `IssueType | None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.development_tools.issue_forms.bug_report.BugReportIssueForm.issue_type`

#### `IssueForm.text_areas`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L178-L191`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L178-L191) (14 LOC)

```python
@classproperty
def text_areas(cls) -> list[TextArea]
```

**Explanation:** The fields of the form: every classproperty of it returning a
`TextArea`, in the order the form and its base forms define them.

**Returns:** `list[TextArea]` — Returns `[value.fget(cls) for value in text_area_properties.values()]`.

**Implementation Details:**
- Key calls: `value.fget`, `text_area_properties.values`, `reversed`, `issubclass`, `vars(form).items`, `vars`, `isinstance`, `get_type_hints_of_object(value.fget).get`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:200 (IssueForm.find_text_area)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:206 (IssueForm.find_text_area)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:221 (IssueForm.find_answer)`
- Test references: `test/krrood_test/test_development_tools/test_issue_form_files.py:51 (test_an_issue_form_has_every_text_area_classproperty_in_definition_order)`

#### `IssueForm.find_text_area`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L194-L207`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L194-L207) (14 LOC)

```python
@classmethod
def find_text_area(cls, *, identifier: str) -> TextArea
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `identifier`: `str` — The identifier of one of the form's text areas.

**Returns:** `TextArea` — The text area with that identifier.

**Implementation Details:**
- Key calls: `UnknownTextArea`
- Raises: `UnknownTextArea` (If no text area of the form has it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:266 (CommandLine.print_issue_answer)`
- Test references: `test/krrood_test/test_development_tools/test_issue_answers.py:66 (test_a_text_area_is_found_by_its_identifier)`, `test/krrood_test/test_development_tools/test_issue_answers.py:78 (test_an_unknown_identifier_names_no_text_area)`

#### `IssueForm.find_answer`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L210-L226`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py#L210-L226) (17 LOC)

```python
@classmethod
def find_answer(cls, *, issue_body: str, text_area: TextArea) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `issue_body`: `str` — The body of an issue opened with the form.
- `text_area`: `TextArea` — One of the form's text areas.

**Returns:** `str | None` — The issue's answer to the text area; none if the field was left empty or its heading is no longer in the body.

**Implementation Details:**
- Key calls: `text_area.read_answer`, `'\n'.join`, `next`, `range`, `len`, `lines.index`, `issue_body.splitlines`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:267 (CommandLine.print_issue_answer)`
- Test references: `test/krrood_test/test_development_tools/test_issue_answers.py:30 (test_a_code_answer_is_the_code_without_its_fence)`, `test/krrood_test/test_development_tools/test_issue_answers.py:42 (test_a_field_left_empty_has_no_answer)`, `test/krrood_test/test_development_tools/test_issue_answers.py:54 (test_a_field_whose_heading_was_removed_has_no_answer)`
