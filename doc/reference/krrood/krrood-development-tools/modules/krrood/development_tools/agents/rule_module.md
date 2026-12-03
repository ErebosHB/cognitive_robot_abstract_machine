[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.rule_module`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py) (123 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RuleModule`, which dynamically imports a repository's local module or package (`import_from`), walks subpackages via `pkgutil.walk_packages`, and discovers `Section` classes, `Skill` classes, `CodeRuleChecker` tuples, or arbitrary `defined_subclasses` declared directly in those modules.

> **Module docstring:** The modules that declare sections of `AGENTS.md`, skills or other generated files.

## Contents

- **Classes:** [`RuleModule`](#class-rulemodule) (6 methods)

## Classes

### Class `RuleModule`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L22-L123`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L22-L123) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 21 test

A module, or a package with all of its modules, declaring sections of `AGENTS.md`
or skills.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `module` | `ModuleType` | *(required)* | The module or package. |

#### `RuleModule.import_from`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L34-L57`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L34-L57) (24 LOC)

```python
@classmethod
def import_from(cls, *, directory: Path, module_name: str) -> RuleModule | None
```

**Explanation:** Import a module or package from a directory, once per process.

The directory joins the import path, so the module can import the rest of its
repository without the repository being installed.

**Parameters:**
- `directory`: `Path` — The directory holding the module or package.
- `module_name`: `str` — The name of the module or package.

**Returns:** `RuleModule | None` — The imported module; none if the directory holds neither.

**Implementation Details:**
- Key calls: `cls`, `specification.loader.exec_module`, `importlib.util.module_from_spec`, `str`, `sys.path.insert`, `importlib.machinery.PathFinder.find_spec`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:70 (AgentsInstructions.from_repository)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:154 (RepositorySkills.instructions)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:99 (RepositoryIssueForms.forms)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:289 (test_the_file_lists_the_project_sections_after_the_shipped_ones)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:316 (test_a_package_lists_the_sections_its_modules_define_alphabetically)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:343 (test_the_project_rules_can_import_the_modules_of_their_repository)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:361 (test_the_project_rules_module_is_imported_once)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:357 (test_the_project_rules_module_is_imported_once)` (+2 more)

#### `RuleModule.modules`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L60-L71`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L60-L71) (12 LOC)

```python
@property
def modules(self) -> list[ModuleType]
```

**Explanation:** The module itself and, for a package, every module in it, imported.

**Returns:** `list[ModuleType]`

**Implementation Details:**
- Key calls: `importlib.import_module`, `pkgutil.walk_packages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 23, tests: 73)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:83 (RuleModule.sections)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:111 (RuleModule.defined_subclasses)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:282 (test_ros_node_access_importable_without_rclpy)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:289 (test_ros_node_access_importable_without_rclpy)`, `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:72 (substituted_modules)`, `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:89 (substituted_modules)`, `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:88 (substituted_modules)` (+68 more)

#### `RuleModule.sections`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L74-L90`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L74-L90) (17 LOC)

```python
@property
def sections(self) -> list[type[Section]]
```

**Explanation:** The top-level sections defined in `modules`, in alphabetical order of
their titles.

Sections a module only imports are not among them.

**Returns:** `list[type[Section]]` — Returns `sorted(sections, key=lambda section: section.title)`.

**Implementation Details:**
- Key calls: `sorted`, `vars(module).values`, `vars`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 3, tests: 5)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:69 (AgentsInstructions.from_repository)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:75 (AgentsInstructions.from_repository)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:98 (RuleModule.checkers)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:63 (shipped_sections)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:294 (test_the_file_lists_the_project_sections_after_the_shipped_ones)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:306 (test_the_file_lists_no_section_declared_outside_the_rule_modules)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:321 (test_a_package_lists_the_sections_its_modules_define_alphabetically)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:347 (test_the_project_rules_can_import_the_modules_of_their_repository)`

#### `RuleModule.checkers`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L93-L99`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L93-L99) (7 LOC)

```python
@property
def checkers(self) -> tuple[CodeRuleChecker, ...]
```

**Explanation:** The checker of every rule in `sections` and the sections nested in them.

**Returns:** `tuple[CodeRuleChecker, ...]` — Returns `tuple((checker for section in self.sections for checker in section.checkers))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:84 (AgentsInstructions.checkers)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:137 (test_the_checkers_of_a_module_are_those_of_the_checked_rules_in_its_sections)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:147 (test_the_checkers_of_a_section_include_those_of_its_subsections)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:156 (test_every_checker_krrood_ships_is_that_of_a_shipped_rule)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:193 (test_the_repository_instructions_have_the_checkers_of_all_their_rules)`

#### `RuleModule.defined_subclasses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L101-L116`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L101-L116) (16 LOC)

```python
def defined_subclasses(self, *, base: type[Declaration]) -> list[type[Declaration]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `base`: `type[Declaration]` — The class whose subclasses are looked for.

**Returns:** `list[type[Declaration]]` — The subclasses of the base defined in `modules`, in definition order; subclasses a module only imports are not among them.

**Implementation Details:**
- Key calls: `vars(module).values`, `vars`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:123 (RuleModule.skills)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:98 (RepositoryIssueForms.forms)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:104 (RepositoryIssueForms.forms)`
- Test references: `test/krrood_test/test_development_tools/test_issue_form_files.py:62 (test_a_module_lists_the_issue_forms_it_defines_in_definition_order)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:72 (test_a_module_lists_no_issue_form_it_only_imports)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:120 (test_a_repository_without_an_issue_forms_module_has_the_shipped_forms)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:133 (test_a_repository_has_a_file_for_every_shipped_and_declared_form_alphabetically)`

#### `RuleModule.skills`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:L119-L123`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py#L119-L123) (5 LOC)

```python
@property
def skills(self) -> list[type[Skill]]
```

**Explanation:** The skills defined in `modules`, in alphabetical order of their names.

**Returns:** `list[type[Skill]]` — Returns `sorted(self.defined_subclasses(base=Skill), key=lambda skill: skill.name)`.

**Implementation Details:**
- Key calls: `sorted`, `self.defined_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:162 (RepositorySkills.instructions)`
- Test references: `test/krrood_test/test_development_tools/test_skill_instructions.py:44 (test_a_module_lists_the_skills_it_defines_alphabetically)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:54 (test_a_module_lists_no_skill_it_only_imports)`
