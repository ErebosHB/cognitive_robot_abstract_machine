[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../../README.md)

# Module `krrood.development_tools.agents.shipped_rules.design_principles`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py) (317 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 6 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Declares `DesignPrinciplesRules` and five subsections (`MethodsRules`, `ExceptionModellingRules`, `ConstantsAndClassLevelValuesRules`, `StructuredDataRules`, `SerializationRules`), wiring Ruff checkers banning `Protocol`, superfluous `else`/nesting, vanilla `Exception`/`assert` outside tests, and `global` statements.

> **Module docstring:** The rules on the design of classes, methods and modules.

## Contents

- **Classes:** [`DesignPrinciplesRules`](#class-designprinciplesrules) (0 methods), [`MethodsRules`](#class-methodsrules) (1 methods), [`ExceptionModellingRules`](#class-exceptionmodellingrules) (1 methods), [`ConstantsAndClassLevelValuesRules`](#class-constantsandclasslevelvaluesrules) (1 methods), [`StructuredDataRules`](#class-structureddatarules) (1 methods), [`SerializationRules`](#class-serializationrules) (1 methods)

## Classes

### Class `DesignPrinciplesRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L30-L70`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L30-L70) | **Bases:** `Section` | **Class references:** 5 prod, 3 test

The rules on the design of classes and modules.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MethodsRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L73-L134`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L73-L134) | **Bases:** `Section` | **Class references:** 0 prod, 4 test

The rules on methods.

#### `MethodsRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L79-L80`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L79-L80) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `DesignPrinciplesRules`.

**Returns:** `type[Section]` — Returns `DesignPrinciplesRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:84 (test_a_section_is_nested_in_the_section_its_parent_returns)`

### Class `ExceptionModellingRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L137-L192`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L137-L192) | **Bases:** `Section` | **Class references:** 0 prod, 8 test

The rules on raising and declaring exceptions.

#### `ExceptionModellingRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L143-L144`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L143-L144) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `DesignPrinciplesRules`.

**Returns:** `type[Section]` — Returns `DesignPrinciplesRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:84 (test_a_section_is_nested_in_the_section_its_parent_returns)`

### Class `ConstantsAndClassLevelValuesRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L195-L234`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L195-L234) | **Bases:** `Section` | **Class references:** 0 prod, 4 test

The rules on constants and values shared by a class.

#### `ConstantsAndClassLevelValuesRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L201-L202`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L201-L202) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `DesignPrinciplesRules`.

**Returns:** `type[Section]` — Returns `DesignPrinciplesRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:84 (test_a_section_is_nested_in_the_section_its_parent_returns)`

### Class `StructuredDataRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L237-L293`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L237-L293) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on representing data with structure instead of bare literals.

#### `StructuredDataRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L243-L244`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L243-L244) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `DesignPrinciplesRules`.

**Returns:** `type[Section]` — Returns `DesignPrinciplesRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`

### Class `SerializationRules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L296-L317`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L296-L317) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on converting our own classes to and from a stored form.

#### `SerializationRules.parent`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:L302-L303`](../../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py#L302-L303) (2 LOC)

```python
@classproperty
def parent(cls) -> type[Section]
```

**Explanation (Inherited from `krrood.development_tools.agents.rule.Section.parent`):** The section this one is nested under; none for a top-level section.

Class-level property returning `DesignPrinciplesRules`.

**Returns:** `type[Section]` — Returns `DesignPrinciplesRules`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.rule.Section.parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.rule.Section.parent`
