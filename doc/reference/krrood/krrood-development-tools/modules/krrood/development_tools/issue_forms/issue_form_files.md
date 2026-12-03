[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.issue_forms.issue_form_files`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py) (128 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `IssueFormTemplateFile`, `RepositoryIssueFormsModule`, `IssueFormFile(GeneratedFile)` (rendering `.github/ISSUE_TEMPLATE/<name>.yml` from `issue_form.yml.jinja`), and `RepositoryIssueForms` combining shipped `BugReportIssueForm` with repository-local `issue_forms` declarations.

> **Module docstring:** Generates the file of each issue form krrood ships and a repository declares.

## Contents

- **Classes:** [`IssueFormTemplateFile`](#class-issueformtemplatefile) (0 methods), [`RepositoryIssueFormsModule`](#class-repositoryissueformsmodule) (0 methods), [`IssueFormFile`](#class-issueformfile) (2 methods), [`RepositoryIssueForms`](#class-repositoryissueforms) (3 methods)

## Classes

### Class `IssueFormTemplateFile`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L23-L31`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L23-L31) | **Bases:** `PathEnumeration` | **Class references:** 2 prod, 0 test

The templates the issue form files are rendered from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RepositoryIssueFormsModule`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L34-L44`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L34-L44) | **Bases:** `StrEnum` | **Class references:** 1 prod, 3 test

The module `krrood issue-forms` imports from the repository root to find the
repository's issue forms: the forms defined in it, or in the modules of a package of
that name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IssueFormFile`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L51-L78`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L51-L78) | **Bases:** `GeneratedFile` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

The file of one issue form of a repository.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The directory the form's `IssueForm.path` is relative to. |
| `form` | `type[IssueForm]` | *(required)* | The form the file declares. |

#### `IssueFormFile.path`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L67-L68`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L67-L68) (2 LOC)

```python
@property
def path(self) -> Path
```

**Explanation (Inherited from `krrood.development_tools.generated_file.GeneratedFile.path`):** Where the file lies.

Read-only property returning `self.repository_root / self.form.path`.

**Returns:** `Path` — Returns `self.repository_root / self.form.path`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.generated_file.GeneratedFile.path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.development_tools.generated_file.GeneratedFile.path`
- Test references: `test/krrood_test/test_development_tools/test_issue_form_files.py:44 (test_an_issue_form_lies_in_the_issue_template_directory_in_kebab_case)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:155 (test_issue_forms_command_writes_every_form_file)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:166 (test_issue_forms_check_fails_on_an_edited_file_without_rewriting_it)`

#### `IssueFormFile.text`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L71-L78`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L71-L78) (8 LOC)

```python
@property
def text(self) -> str
```

**Explanation (Inherited from `krrood.development_tools.generated_file.GeneratedFile.text`):** The content the file must have.

Read-only property returning `CodeGenerator(template_directory=str(IssueFormTemplateFile.ISSUE_FORM.parent)).render(template_name=IssueFormTemplateFile.ISSUE_FORM.name, form=self.form, generate_command=Subcomma`.

**Returns:** `str` — Returns `CodeGenerator(template_directory=str(IssueFormTemplateFile.ISSUE_FORM.parent)).render(template_name=IssueFormTemplateFile.ISSUE_FORM.name, form=self.form, generate_command=Subcomma`.

**Implementation Details:**
- Key calls: `CodeGenerator(template_directory=str(IssueFormTemplateFile.ISSUE_FORM.parent)).render`, `CodeGenerator`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.generated_file.GeneratedFile.text) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.development_tools.generated_file.GeneratedFile.text`
- Test references: `test/krrood_test/test_development_tools/test_issue_form_files.py:89 (test_the_file_lists_the_text_areas_in_the_order_given)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:103 (test_the_file_of_a_form_without_an_issue_type_sets_no_type)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:155 (test_issue_forms_command_writes_every_form_file)`

### Class `RepositoryIssueForms`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L82-L128`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L82-L128) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

The issue forms of a repository: those krrood ships and those the repository
declares in its `RepositoryIssueFormsModule.ISSUE_FORMS` module.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The directory holding the module, which the forms' paths are relative to. |

#### `RepositoryIssueForms.forms`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L94-L105`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L94-L105) (12 LOC)

```python
@property
def forms(self) -> list[type[IssueForm]]
```

**Explanation:** Every shipped and declared form, in alphabetical order of their titles.

**Returns:** `list[type[IssueForm]]` — Returns `sorted(forms, key=lambda form: form.title)`.

**Implementation Details:**
- Key calls: `sorted`, `project_forms.defined_subclasses`, `RuleModule.import_from`, `RuleModule(module=bug_report).defined_subclasses`, `RuleModule`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:114 (RepositoryIssueForms.files)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:123 (RepositoryIssueForms.find_form)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:127 (RepositoryIssueForms.find_form)`

#### `RepositoryIssueForms.files`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L108-L115`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L108-L115) (8 LOC)

```python
@property
def files(self) -> list[IssueFormFile]
```

**Explanation:** The file of every form of `forms`, in the same order.

**Returns:** `list[IssueFormFile]` — Returns `[IssueFormFile(repository_root=self.repository_root, form=form) for form in self.forms]`.

**Implementation Details:**
- Key calls: `IssueFormFile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 4)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:250 (CommandLine.generate_issue_forms)`
- Test references: `test/krrood_test/test_development_tools/test_issue_form_files.py:118 (test_a_repository_without_an_issue_forms_module_has_the_shipped_forms)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:131 (test_a_repository_has_a_file_for_every_shipped_and_declared_form_alphabetically)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:153 (test_issue_forms_command_writes_every_form_file)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:166 (test_issue_forms_check_fails_on_an_edited_file_without_rewriting_it)`

#### `RepositoryIssueForms.find_form`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:L117-L128`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py#L117-L128) (12 LOC)

```python
def find_form(self, *, name: str) -> type[IssueForm]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The `IssueForm.name` of a shipped or declared form.

**Returns:** `type[IssueForm]` — The form with that name.

**Implementation Details:**
- Key calls: `UnknownIssueForm`
- Raises: `UnknownIssueForm` (If no form has it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:263 (CommandLine.print_issue_answer)`
