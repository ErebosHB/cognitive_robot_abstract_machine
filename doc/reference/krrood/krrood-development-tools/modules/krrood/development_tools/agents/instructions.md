[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.instructions`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py) (163 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 4 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GeneratedFile` renderers `AgentsInstructions` (producing `AGENTS.md` from `shipped_rules` plus repository `agent_rules` and exposing all attached `checkers`), `SkillInstructions` (producing per-skill `SKILL.md` files), and `RepositorySkills` loader via `CodeGenerator` and Jinja2 templates.

> **Module docstring:** Generates a repository's `AGENTS.md` from the rules krrood ships and the rules the
repository declares, and the `SKILL.md` of each skill the repository declares.

## Contents

- **Classes:** [`TemplateFile`](#class-templatefile) (0 methods), [`AgentsInstructions`](#class-agentsinstructions) (4 methods), [`SkillInstructions`](#class-skillinstructions) (2 methods), [`RepositorySkills`](#class-repositoryskills) (1 methods)

## Classes

### Class `TemplateFile`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L27-L41`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L27-L41) | **Bases:** `PathEnumeration` | **Class references:** 4 prod, 0 test

The templates the generated files are rendered from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AgentsInstructions`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L48-L99`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L48-L99) | **Bases:** `GeneratedFile` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 8 test

The `AGENTS.md` of one repository, listing the rules of the given sections.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The directory holding the repository's `AGENTS.md`. |
| `sections` | `list[type[Section]]` | *(required)* | The top-level sections the file lists, each with the sections nested under it. |

#### `AgentsInstructions.from_repository`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L64-L76`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L64-L76) (13 LOC)

```python
@classmethod
def from_repository(cls, *, repository_root: Path) -> AgentsInstructions
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `repository_root`: `Path` — The directory holding the repository's `AGENTS.md`.

**Returns:** `AgentsInstructions` — The file listing the sections krrood ships, then the repository's own.

**Implementation Details:**
- Key calls: `cls`, `RuleModule.import_from`, `RuleModule`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:218 (CommandLine.generate_agents_instructions)`, `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:315 (CommandLine.check_files)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:190 (test_the_repository_instructions_have_the_checkers_of_all_their_rules)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:294 (test_the_file_lists_the_project_sections_after_the_shipped_ones)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:306 (test_the_file_lists_no_section_declared_outside_the_rule_modules)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:395 (test_agents_md_command_writes_a_new_file)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:411 (test_agents_md_command_replaces_a_hand_written_file)`

#### `AgentsInstructions.checkers`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L79-L85`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L79-L85) (7 LOC)

```python
@property
def checkers(self) -> tuple[CodeRuleChecker, ...]
```

**Explanation:** The checker of every rule in `sections` and the sections nested in them.

**Returns:** `tuple[CodeRuleChecker, ...]` — Returns `tuple((checker for section in self.sections for checker in section.checkers))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:330 (CommandLine.check_files)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:147 (test_the_checkers_of_a_section_include_those_of_its_subsections)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:190 (test_the_repository_instructions_have_the_checkers_of_all_their_rules)`

#### `AgentsInstructions.path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L88-L89`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L88-L89) (2 LOC)

```python
@property
def path(self) -> Path
```

**Explanation (Inherited from `krrood.development_tools.generated_file.GeneratedFile.path`):** Where the file lies.

Read-only property returning `self.repository_root / RepositoryInstructionsFile.AGENTS`.

**Returns:** `Path` — Returns `self.repository_root / RepositoryInstructionsFile.AGENTS`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Overrides: `krrood.development_tools.generated_file.GeneratedFile.path`
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:123 (SkillInstructions.path)`, `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:295 (CommandLine.generate_files)`, `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:302 (CommandLine.generate_files)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:334 (test_the_project_rules_can_import_the_modules_of_their_repository)`

#### `AgentsInstructions.text`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L92-L99`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L92-L99) (8 LOC)

```python
@property
def text(self) -> str
```

**Explanation (Inherited from `krrood.development_tools.generated_file.GeneratedFile.text`):** The content the file must have.

Read-only property returning `CodeGenerator(template_directory=str(TemplateFile.SECTIONS.parent)).render(template_name=TemplateFile.SECTIONS.name, sections=self.sections, check_command=Subcommand.CHECK.invocati`.

**Returns:** `str` — Returns `CodeGenerator(template_directory=str(TemplateFile.SECTIONS.parent)).render(template_name=TemplateFile.SECTIONS.name, sections=self.sections, check_command=Subcommand.CHECK.invocati`.

**Implementation Details:**
- Key calls: `CodeGenerator(template_directory=str(TemplateFile.SECTIONS.parent)).render`, `CodeGenerator`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.generated_file.GeneratedFile.text) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.development_tools.generated_file.GeneratedFile.text`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:77 (test_the_file_lists_the_rules_of_its_sections_under_their_headings)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:121 (test_shipped_rules_name_no_cram_package)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:395 (test_agents_md_command_writes_a_new_file)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:411 (test_agents_md_command_replaces_a_hand_written_file)`

### Class `SkillInstructions`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L106-L133`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L106-L133) | **Bases:** `GeneratedFile` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

The `SKILL.md` of one skill of a repository.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The directory the skill's `Skill.path` is relative to. |
| `skill` | `type[Skill]` | *(required)* | The skill the file instructs. |

#### `SkillInstructions.path`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L122-L123`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L122-L123) (2 LOC)

```python
@property
def path(self) -> Path
```

**Explanation (Inherited from `krrood.development_tools.generated_file.GeneratedFile.path`):** Where the file lies.

Read-only property returning `self.repository_root / self.skill.path`.

**Returns:** `Path` — Returns `self.repository_root / self.skill.path`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.generated_file.GeneratedFile.path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.development_tools.generated_file.GeneratedFile.path`
- Test references: `test/krrood_test/test_development_tools/test_skill_instructions.py:67 (test_the_file_of_a_skill_lies_where_the_skill_says)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:156 (test_skills_command_writes_every_skill_file)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:174 (test_skills_check_fails_on_an_edited_file_without_rewriting_it)`

#### `SkillInstructions.text`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L126-L133`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L126-L133) (8 LOC)

```python
@property
def text(self) -> str
```

**Explanation (Inherited from `krrood.development_tools.generated_file.GeneratedFile.text`):** The content the file must have.

Read-only property returning `CodeGenerator(template_directory=str(TemplateFile.SKILL.parent)).render(template_name=TemplateFile.SKILL.name, skill=self.skill, sections=self.skill.sections, generate_command=Subc`.

**Returns:** `str` — Returns `CodeGenerator(template_directory=str(TemplateFile.SKILL.parent)).render(template_name=TemplateFile.SKILL.name, skill=self.skill, sections=self.skill.sections, generate_command=Subc`.

**Implementation Details:**
- Key calls: `CodeGenerator(template_directory=str(TemplateFile.SKILL.parent)).render`, `CodeGenerator`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.generated_file.GeneratedFile.text) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.development_tools.generated_file.GeneratedFile.text`
- Test references: `test/krrood_test/test_development_tools/test_skill_instructions.py:81 (test_the_file_lists_the_introduction_then_the_sections_in_the_order_given)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:157 (test_skills_command_writes_every_skill_file)`

### Class `RepositorySkills`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L137-L163`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L137-L163) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

The skills a repository declares in its `RepositoryInstructionsFile.PROJECT_SKILLS`
module.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The directory holding the module, which the skills' paths are relative to. |

#### `RepositorySkills.instructions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:L149-L163`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py#L149-L163) (15 LOC)

```python
@property
def instructions(self) -> list[SkillInstructions]
```

**Explanation:** The `SKILL.md` of every declared skill; none if the repository has no such
module.

**Returns:** `list[SkillInstructions]`

**Implementation Details:**
- Key calls: `SkillInstructions`, `RuleModule.import_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:236 (CommandLine.generate_skill_instructions)`
- Test references: `test/krrood_test/test_development_tools/test_skill_instructions.py:121 (test_a_repository_without_a_skills_module_has_no_skill_files)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:129 (test_a_repository_has_a_file_for_every_skill_it_declares)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:152 (test_skills_command_writes_every_skill_file)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:174 (test_skills_check_fails_on_an_edited_file_without_rewriting_it)`
