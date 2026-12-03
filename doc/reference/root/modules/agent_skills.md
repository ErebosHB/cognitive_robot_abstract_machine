[Master Index](../../README.md) / [Package Guide (`root`)](../README.md)

# Module `agent_skills`

- **Source:** [`agent_skills.py`](../../../../agent_skills.py) (170 lines)
- **Package / Subpackage:** `root/top_level`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Repository-specific Claude skill specifications consumed by `krrood skills` (and enforced by pre-commit and CI) to generate `.claude/skills/<name>/SKILL.md` files. It defines `CRAMLiveSessionSkill` (subclassing `krrood.development_tools.agents.skill.Skill`) together with its three instructional `Section` classes (`WorkingLoopRules`, `SettingUpRules`, and `PerformingStepsRules`), codifying the single-step interactive workflow, remote `live_kernel.py` environment setup, snapshot/revert discipline, and raw-vs-session execution conventions for driving simulated CRAM robots.

> **Module docstring:** The skills of this repository, which `krrood skills` writes into
`.claude/skills/<name>/SKILL.md`.

## Contents

- **Classes:** [`WorkingLoopRules`](#class-workinglooprules) (0 methods), [`SettingUpRules`](#class-settinguprules) (0 methods), [`PerformingStepsRules`](#class-performingstepsrules) (0 methods), [`CRAMLiveSessionSkill`](#class-cramlivesessionskill) (5 methods)

## Classes

### Class `WorkingLoopRules`

**Source:** [`agent_skills.py:L17-L61`](../../../../agent_skills.py#L17-L61) | **Bases:** `Section` | **Class references:** 1 prod, 0 test

How each step of a live session goes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SettingUpRules`

**Source:** [`agent_skills.py:L64-L97`](../../../../agent_skills.py#L64-L97) | **Bases:** `Section` | **Class references:** 1 prod, 0 test

How a live session is started.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PerformingStepsRules`

**Source:** [`agent_skills.py:L100-L121`](../../../../agent_skills.py#L100-L121) | **Bases:** `Section` | **Class references:** 1 prod, 0 test

How a cell is written and performed.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CRAMLiveSessionSkill`

**Source:** [`agent_skills.py:L124-L170`](../../../../agent_skills.py#L124-L170) | **Bases:** `Skill` | **Class references:** 0 prod, 0 test

Driving a simulated CRAM robot cell by cell from a persistent IPython kernel.

#### `CRAMLiveSessionSkill.path`

- **Kind:** `classproperty` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`agent_skills.py:L130-L131`](../../../../agent_skills.py#L130-L131) (2 LOC)

```python
@classproperty
def path(cls) -> Path
```

**Explanation:** Classproperty returning `Path(".claude/skills/cram-live-session/SKILL.md")`, the target output path where `krrood skills` writes the generated Markdown specification for `CRAMLiveSessionSkill`. Discovered reflectively by `krrood`'s skill generator rather than called directly from static Python call sites.

**Inherited Contract (`krrood.development_tools.agents.skill.Skill.path`):** Where the skill's `SKILL.md` lies, relative to the repository root.

**Returns:** `Path`

**Implementation Details:**
- Key calls: `Path`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.skill.Skill.path`

#### `CRAMLiveSessionSkill.description`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`agent_skills.py:L134-L141`](../../../../agent_skills.py#L134-L141) (8 LOC)

```python
@classproperty
def description(cls) -> str
```

**Explanation (Inherited from `krrood.development_tools.agents.skill.Skill.description`):** When to use the skill, which the agent reads to decide whether to load it.

Class-level property returning `'Drive a simulated CRAM robot step by step from a persistent IPython kernel while the developer says what the next step is. Use when the developer wants to "work in the IPython wor`.

**Returns:** `str` — Returns `'Drive a simulated CRAM robot step by step from a persistent IPython kernel while the developer says what the next step is. Use when the developer wants to "work in the IPython wor`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.skill.Skill.description) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.skill.Skill.description`

#### `CRAMLiveSessionSkill.allowed_tools`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`agent_skills.py:L144-L145`](../../../../agent_skills.py#L144-L145) (2 LOC)

```python
@classproperty
def allowed_tools(cls) -> list[AgentTool]
```

**Explanation (Inherited from `krrood.development_tools.agents.skill.Skill.allowed_tools`):** The tools the agent may use without asking while it follows the skill.

Class-level property returning `[AgentTool.BASH, AgentTool.READ, AgentTool.WRITE, AgentTool.EDIT]`.

**Returns:** `list[AgentTool]` — Returns `[AgentTool.BASH, AgentTool.READ, AgentTool.WRITE, AgentTool.EDIT]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.skill.Skill.allowed_tools`

#### `CRAMLiveSessionSkill.introduction`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`agent_skills.py:L148-L162`](../../../../agent_skills.py#L148-L162) (15 LOC)

```python
@classproperty
def introduction(cls) -> str
```

**Explanation:** Classproperty returning the introductory prose written near the top of `.claude/skills/cram-live-session/SKILL.md` by `krrood skills`. Explains the interactive cell-by-cell persistent kernel workflow, points agents to `experiments.live_session` and `semantic_digital_twin.adapters.multi_sim` for session and MuJoCo snapshot APIs, and clarifies that throwaway exploration cells only loosely follow `@AGENTS.md` until promoted into the codebase.

**Inherited Contract (`krrood.development_tools.agents.skill.Skill.introduction`):** The paragraphs between the skill's title and its first section.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.skill.Skill.introduction`

#### `CRAMLiveSessionSkill.sections`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`agent_skills.py:L165-L170`](../../../../agent_skills.py#L165-L170) (6 LOC)

```python
@classproperty
def sections(cls) -> list[type[Section]]
```

**Explanation (Inherited from `krrood.development_tools.agents.skill.Skill.sections`):** The top-level sections of the skill, each with the sections nested under it.

Class-level property returning `[WorkingLoopRules, SettingUpRules, PerformingStepsRules]`.

**Returns:** `list[type[Section]]` — Returns `[WorkingLoopRules, SettingUpRules, PerformingStepsRules]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.skill.Skill.sections`
