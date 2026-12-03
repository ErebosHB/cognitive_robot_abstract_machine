[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.skill`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py) (108 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 2 classes, 0 top-level functions, 7 total functions/methods (6 active, 0 test-only, 1 unreferenced)

## Overview

Defines `AgentTool` (`Bash`, `Read`, `Write`, `Edit`, `Grep`, `Glob`) and the abstract `Skill` declaration base (`ClassNamedDeclaration`), letting repositories declare structured agent skills rendered into `SKILL.md` files by `krrood skills`.

> **Module docstring:** Skills: instructions a coding agent loads for one kind of task, each written into a
`SKILL.md` of its own.

## Contents

- **Classes:** [`AgentTool`](#class-agenttool) (0 methods), [`Skill`](#class-skill) (7 methods)

## Classes

### Class `AgentTool`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L18-L51`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L18-L51) | **Bases:** `StrEnum` | **Class references:** 4 prod, 5 test

The tools of Claude Code a skill may allow, by the names its `SKILL.md` lists.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Skill`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L57-L108`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L57-L108) | **Bases:** `ClassNamedDeclaration`, `ABC` | **Class references:** 7 prod, 3 test

A skill, declared as a class named after it followed by `Skill`, whose sections
are written below its introduction in the order `sections` lists them.

#### `Skill.name_suffix`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L64-L65`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L64-L65) (2 LOC)

```python
@classproperty
def name_suffix(cls) -> str
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix`):** The word every such class name ends in, which is not part of the topic.

Class-level property returning `'Skill'`.

**Returns:** `str` — Returns `'Skill'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.ClassNamedDeclaration.name_suffix`

#### `Skill.name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L68-L73`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L68-L73) (6 LOC)

```python
@classproperty
def name(cls) -> str
```

**Explanation:** The name the agent invokes the skill by: the words of its topic in lower case,
joined by hyphens.

**Returns:** `str` — Returns `'-'.join((word.lower() for word in cls.topic_words))`.

**Implementation Details:**
- Key calls: `'-'.join`, `word.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:96 (AgentsInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:128 (SkillInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:67 (RuleModule.modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py:123 (RuleModule.skills)`

#### `Skill.path`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L77-L80`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L77-L80) (4 LOC)

```python
@classproperty
@abstractmethod
def path(cls) -> Path
```

**Explanation:** Where the skill's `SKILL.md` lies, relative to the repository root.

**Returns:** `Path`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `agent_skills.CRAMLiveSessionSkill.path`

#### `Skill.description`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L84-L87`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L84-L87) (4 LOC)

```python
@classproperty
@abstractmethod
def description(cls) -> str
```

**Explanation:** When to use the skill, which the agent reads to decide whether to load it.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `agent_skills.CRAMLiveSessionSkill.description`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:207 (ConversionOrderCycle.error_message)`

#### `Skill.allowed_tools`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L91-L94`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L91-L94) (4 LOC)

```python
@classproperty
@abstractmethod
def allowed_tools(cls) -> list[AgentTool]
```

**Explanation:** The tools the agent may use without asking while it follows the skill.

**Returns:** `list[AgentTool]`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `agent_skills.CRAMLiveSessionSkill.allowed_tools`

#### `Skill.introduction`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L98-L101`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L98-L101) (4 LOC)

```python
@classproperty
@abstractmethod
def introduction(cls) -> str
```

**Explanation:** The paragraphs between the skill's title and its first section.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `agent_skills.CRAMLiveSessionSkill.introduction`

#### `Skill.sections`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L105-L108`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py#L105-L108) (4 LOC)

```python
@classproperty
@abstractmethod
def sections(cls) -> list[type[Section]]
```

**Explanation:** The top-level sections of the skill, each with the sections nested under it.

**Returns:** `list[type[Section]]`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `agent_skills.CRAMLiveSessionSkill.sections`
