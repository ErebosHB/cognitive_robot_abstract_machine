[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.rule`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py) (203 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 4 classes, 0 top-level functions, 13 total functions/methods (12 active, 1 test-only, 0 unreferenced)

## Overview

Defines the declarative rule-as-code model: `CodeReference` (rename-safe Markdown symbol links), frozen `AgentRule` (statement, details, optional `CodeRuleChecker`), `ClassNamedDeclaration` (converting PascalCase class names to sentence-case titles and module source paths), and `Section` (`Enum` base for nested rule sections exposing `subsections`, `descendants`, `checkers`, `depth`, and `heading`).

> **Module docstring:** The rules agents follow and the sections of `AGENTS.md` that list them.

## Contents

- **Classes:** [`CodeReference`](#class-codereference) (2 methods), [`AgentRule`](#class-agentrule) (0 methods), [`ClassNamedDeclaration`](#class-classnameddeclaration) (4 methods), [`Section`](#class-section) (7 methods)

## Classes

### Class `CodeReference`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L22-L56`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L22-L56) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 50 prod, 5 test

A module, class or function a rule names, rendered as inline Markdown code, so the
rule follows a rename of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target` | `ModuleType \| type \| Callable[..., Any]` | *(required)* | The object the rule names. |
| `public_module` | `ModuleType \| None` | `None` | The module the object is imported from, where that is not the module defining it. |

#### `CodeReference.path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L39-L49`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L39-L49) (11 LOC)

```python
@property
def path(self) -> str
```

**Explanation:** The import path of the object, as inline code.

**Returns:** `str`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:89 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:85 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:96 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:215 (NamingRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:189 (ExceptionModellingRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:289 (StructuredDataRules)` (+5 more)
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:204 (test_a_class_is_named_by_its_import_path)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:214 (test_a_module_is_named_by_its_import_path)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:223 (test_an_object_is_named_by_the_module_it_is_imported_from)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:334 (test_the_project_rules_can_import_the_modules_of_their_repository)`

#### `CodeReference.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L52-L56`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L52-L56) (5 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** The object's own name, as inline code.

**Returns:** `str` — Returns `f'`{self.target.__name__}`'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (34 sites) (cross-pkg: 0, intra-pkg: 34, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:56 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:74 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:99 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:98 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:97 (CodeStyleRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:105 (CodeStyleRules)` (+28 more)
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:232 (test_a_method_is_named_by_its_own_name)`

### Class `AgentRule`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L63-L82`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L63-L82) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 3 test

One rule agents follow, rendered as a Markdown list item.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statement` | `str` | *(required)* | The rule itself. |
| `details` | `tuple[str, ...]` | `()` | The points that spell the rule out, rendered as a nested list below it. |
| `checker` | `CodeRuleChecker \| None` | `None` | The checker finding the code that breaks the rule; none for a rule no checker enforces. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClassNamedDeclaration`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L88-L131`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L88-L131) | **Class references:** 5 prod, 0 test

Agent instructions declared as a class whose name is its topic followed by
`name_suffix`.

#### `ClassNamedDeclaration.name_suffix`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L95-L99`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L95-L99) (5 LOC)

```python
@classproperty
def name_suffix(cls) -> str
```

**Explanation:** The word every such class name ends in, which is not part of the topic.

**Returns:** `str` — Returns `''`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.development_tools.agents.rule.Section.name_suffix`, `krrood.development_tools.agents.skill.Skill.name_suffix`, `krrood.development_tools.issue_forms.issue_form.IssueForm.name_suffix`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:109 (ClassNamedDeclaration.topic_words)`

#### `ClassNamedDeclaration.topic_words`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L102-L110`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L102-L110) (9 LOC)

```python
@classproperty
def topic_words(cls) -> list[str]
```

**Explanation:** The words of the topic as the class name spells them, an acronym such as `CI`
counting as one word.

**Returns:** `list[str]` — Returns `re.findall('[A-Z]+(?![a-z])|[A-Z][a-z0-9]*', cls.__name__.removesuffix(cls.name_suffix))`.

**Implementation Details:**
- Key calls: `re.findall`, `cls.__name__.removesuffix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:117 (ClassNamedDeclaration.title)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:73 (Skill.name)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:151 (IssueForm.name)`

#### `ClassNamedDeclaration.title`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L113-L123`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L113-L123) (11 LOC)

```python
@classproperty
def title(cls) -> str
```

**Explanation:** The words of the topic in sentence case, keeping acronyms in capitals.

**Returns:** `str` — Returns `' '.join([first_word, *(word if word.isupper() else word.lower() for word in other_words)])`.

**Implementation Details:**
- Key calls: `' '.join`, `word.isupper`, `word.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 6)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:203 (Section.heading)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:98 (test_a_title_names_the_topic_keeping_acronyms_in_capitals)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:104 (test_no_two_shipped_sibling_sections_share_a_title)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:108 (test_no_two_shipped_sibling_sections_share_a_title)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:37 (test_an_issue_form_is_titled_by_the_words_of_its_class_name_in_sentence_case)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:138 (test_a_repository_has_a_file_for_every_shipped_and_declared_form_alphabetically)` (+1 more)

#### `ClassNamedDeclaration.source_path`

- **Kind:** `classproperty` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L126-L131`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L126-L131) (6 LOC)

```python
@classproperty
def source_path(cls) -> Path
```

**Explanation:** The path of the module declaring the class, relative to the directory its top-
level package or module lies in.

**Returns:** `Path` — Returns `Path(*cls.__module__.split('.')).with_suffix('.py')`.

**Implementation Details:**
- Key calls: `Path(*cls.__module__.split('.')).with_suffix`, `Path`, `cls.__module__.split`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:78 (test_the_file_lists_the_rules_of_its_sections_under_their_headings)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:91 (test_the_file_lists_the_text_areas_in_the_order_given)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:105 (test_the_file_of_a_form_without_an_issue_type_sets_no_type)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:83 (test_the_file_lists_the_introduction_then_the_sections_in_the_order_given)`

### Class `Section`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L137-L203`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L137-L203) | **Bases:** `AgentRule`, `ClassNamedDeclaration`, `Enum` | **Class references:** 50 prod, 29 test

A section of `AGENTS.md` on one topic, whose members are the rules it lists.

Its name is the topic followed by `Rules`. A section nested under another
overrides `parent` to return it.

#### `Section.name_suffix`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L146-L147`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L146-L147) (2 LOC)

```python
@classproperty
def name_suffix(cls) -> str
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix`):** The word every such class name ends in, which is not part of the topic.

Class-level property returning `'Rules'`.

**Returns:** `str` — Returns `'Rules'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix`

#### `Section.parent`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L150-L154`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L150-L154) (5 LOC)

```python
@classproperty
def parent(cls) -> type[Section] | None
```

**Explanation:** The section this one is nested under; none for a top-level section.

**Returns:** `type[Section] | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 1)
- Overridden by: `krrood.development_tools.agents.shipped_rules.code_style.NamingRules.parent`, `krrood.development_tools.agents.shipped_rules.design_principles.MethodsRules.parent`, `krrood.development_tools.agents.shipped_rules.design_principles.ExceptionModellingRules.parent`, `krrood.development_tools.agents.shipped_rules.design_principles.ConstantsAndClassLevelValuesRules.parent`, `krrood.development_tools.agents.shipped_rules.design_principles.StructuredDataRules.parent`, `krrood.development_tools.agents.shipped_rules.design_principles.SerializationRules.parent`, `krrood.development_tools.agents.shipped_rules.testing.WritingTestsRules.parent`, `krrood.development_tools.agents.shipped_rules.testing.AssertionsRules.parent` (+2 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:196 (Section.depth)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:84 (test_a_section_is_nested_in_the_section_its_parent_returns)`

#### `Section.subsections`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L157-L163`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L157-L163) (7 LOC)

```python
@classproperty
def subsections(cls) -> list[type[Section]]
```

**Explanation:** The sections nested directly under this one, in definition order.

**Returns:** `list[type[Section]]` — Returns `[section for section in Section.__subclasses__() if section.parent is cls]`.

**Implementation Details:**
- Key calls: `Section.__subclasses__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:174 (Section.descendants)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:88 (test_the_subsections_of_a_section_are_the_sections_nested_in_it)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:109 (test_no_two_shipped_sibling_sections_share_a_title)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:108 (test_no_two_shipped_sibling_sections_share_a_title)`

#### `Section.descendants`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L166-L177`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L166-L177) (12 LOC)

```python
@classproperty
def descendants(cls) -> list[type[Section]]
```

**Explanation:** This section and every section nested under it, at any depth.

**Returns:** `list[type[Section]]` — Returns `[cls, *(descendant for subsection in cls.subsections for descendant in subsection.descendants)]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:186 (Section.checkers)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:94 (test_the_descendants_of_a_section_are_it_and_every_section_nested_under_it)`

#### `Section.checkers`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L180-L189`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L180-L189) (10 LOC)

```python
@classproperty
def checkers(cls) -> tuple[CodeRuleChecker, ...]
```

**Explanation:** The checker of every rule in this section and the sections nested under it.

**Returns:** `tuple[CodeRuleChecker, ...]` — Returns `tuple((rule.checker for section in cls.descendants for rule in section if rule.checker is not None))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:84 (AgentsInstructions.checkers)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:98 (RuleModule.checkers)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:147 (test_the_checkers_of_a_section_include_those_of_its_subsections)`

#### `Section.depth`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L192-L196`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L192-L196) (5 LOC)

```python
@classproperty
def depth(cls) -> int
```

**Explanation:** How deeply the section is nested, counting a top-level section as depth 1.

**Returns:** `int` — Returns `1 if cls.parent is None else cls.parent.depth + 1`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:203 (Section.heading)`

#### `Section.heading`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L199-L203`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py#L199-L203) (5 LOC)

```python
@classproperty
def heading(cls) -> str
```

**Explanation:** The section's heading as a line of Markdown.

**Returns:** `str` — Returns `f"{'#' * cls.depth} {cls.title}"`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:221 (IssueForm.find_answer)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:449 (test_agents_md_command_adds_the_project_rules)`
