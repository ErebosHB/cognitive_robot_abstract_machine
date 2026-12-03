[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../../README.md)

# Module `krrood.development_tools.agents.shipped_rules.testing`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py) (168 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 5 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Declares `TestingRules` and four subsections (`WritingTestsRules`, `AssertionsRules`, `ExternalServicesAndCIRules`, `RunningTestsRules`), attaching a test-scoped Ruff checker banning `unittest.TestCase` and its assertion methods in favor of pytest.

> **Module docstring:** The rules on writing and running tests.

## Contents

- **Classes:** [`TestingRules`](#class-testingrules) (0 methods), [`WritingTestsRules`](#class-writingtestsrules) (1 methods), [`AssertionsRules`](#class-assertionsrules) (1 methods), [`ExternalServicesAndCIRules`](#class-externalservicesandcirules) (1 methods), [`RunningTestsRules`](#class-runningtestsrules) (1 methods)

## Classes

### Class `TestingRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L21-L24`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L21-L24) | **Bases:** `Section` | **Class references:** 4 prod, 0 test

The rules on tests.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WritingTestsRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L27-L76`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L27-L76) | **Bases:** `Section` | **Class references:** 0 prod, 5 test

The rules on writing tests.

#### `WritingTestsRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L33-L34`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L33-L34) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `TestingRules`.

**Returns:** `type[Section]` — Returns `TestingRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:84 (test_a_section_is_nested_in_the_section_its_parent_returns)`

### Class `AssertionsRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L79-L108`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L79-L108) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on what a test asserts.

#### `AssertionsRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L85-L86`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L85-L86) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `TestingRules`.

**Returns:** `type[Section]` — Returns `TestingRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`

### Class `ExternalServicesAndCIRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L111-L139`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L111-L139) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on tests that reach external services, and on tests in CI.

#### `ExternalServicesAndCIRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L117-L118`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L117-L118) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `TestingRules`.

**Returns:** `type[Section]` — Returns `TestingRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`

### Class `RunningTestsRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L142-L168`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L142-L168) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on running tests.

#### `RunningTestsRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py:L148-L149`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py#L148-L149) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `TestingRules`.

**Returns:** `type[Section]` — Returns `TestingRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
