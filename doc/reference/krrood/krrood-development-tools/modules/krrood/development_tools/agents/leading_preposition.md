[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.leading_preposition`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py) (50 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `LeadingPrepositionChecker`, which walks function/method AST nodes and reports violations whenever a callable's first word (stripping leading underscores) matches one of the disallowed `Prepositions` (`as_`, `for_`, `with_`, `of_`) imported from `krrood-eql`'s English vocabulary.

> **Module docstring:** Finds functions and methods whose name begins with a preposition.

## Contents

- **Classes:** [`LeadingPrepositionChecker`](#class-leadingprepositionchecker) (2 methods)

## Classes

### Class `LeadingPrepositionChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py:L21-L50`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py#L21-L50) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 2 test

Finds every function and method whose first word, leading underscores aside, is one
of the `leading_prepositions`.

#### `LeadingPrepositionChecker.leading_prepositions`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py:L28-L33`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py#L28-L33) (6 LOC)

```python
@classproperty
def leading_prepositions(cls) -> tuple[Prepositions, ...]
```

**Explanation:** The prepositions that start a phrase only the class name in front of a method
finishes.

**Returns:** `tuple[Prepositions, ...]` — Returns `(Prepositions.AS, Prepositions.FOR, Prepositions.WITH, Prepositions.OF)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py:37 (LeadingPrepositionChecker.violations)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:147 (NamingRules)`

#### `LeadingPrepositionChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py:L36-L50`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py#L36-L50) (15 LOC)

```python
@override
def violations(self, *, path: Path) -> Iterator[CodeRuleViolation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `Iterator[CodeRuleViolation]` — Every place in it that breaks the rule.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `ast.walk`, `ast.parse`, `path.read_text`, `isinstance`, `node.name.lstrip('_').split`, `node.name.lstrip`, `CodeRuleViolation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/krrood_test/test_development_tools/test_leading_preposition.py:23 (reported_first_lines)`
