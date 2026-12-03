[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../../README.md)

# Module `krrood.development_tools.agents.shipped_rules.code_style`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py) (263 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Declares `CodeStyleRules` and its nested `NamingRules` section, combining prose guidelines with automated checkers (`PositionalFieldsChecker`, `PositionalParametersChecker`, `HandWrittenFieldAccessorChecker`, `LeadingPrepositionChecker`, and Ruff rules for mutable defaults, builtin shadowing, and name rebinding).

> **Module docstring:** The rules on code style and naming.

## Contents

- **Classes:** [`CodeStyleRules`](#class-codestylerules) (0 methods), [`NamingRules`](#class-namingrules) (1 methods)

## Classes

### Class `CodeStyleRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:L32-L115`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py#L32-L115) | **Bases:** `Section` | **Class references:** 1 prod, 8 test

The rules on the shape of code.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NamingRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:L118-L263`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py#L118-L263) | **Bases:** `Section` | **Class references:** 0 prod, 9 test

The rules on naming.

#### `NamingRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:L124-L125`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py#L124-L125) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `CodeStyleRules`.

**Returns:** `type[Section]` — Returns `CodeStyleRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:84 (test_a_section_is_nested_in_the_section_its_parent_returns)`
