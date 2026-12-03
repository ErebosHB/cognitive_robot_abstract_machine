[Master Index](../../README.md) / [Package Guide (`root`)](../README.md)

# Module `agent_rules`

- **Source:** [`agent_rules.py`](../../../../agent_rules.py) (207 lines)
- **Package / Subpackage:** `root/top_level`
- **Definitions:** 5 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Repository-specific agent rule definitions consumed by `krrood agents-md` (and verified by pre-commit and CI) to generate the repository-specific sections of `AGENTS.md` after krrood's shipped rules. It defines five `krrood.development_tools.agents.rule.Section` subclasses: `GeneratedORMInterfacesRules` (which attaches the AST-based `ModuleLevelOrmInterfaceImportChecker` to ban top-level ORM interface imports outside `generate_orm.py`), `KrroodIsolationRules`, `DomainSpecificConventionsRules`, `CramphIsolationRules`, and `PullRequestLabelsRules` (parameterized with `ChangeKindLabel` and `RepositoryFile` enums to keep PR labeling guidance synchronized with GitHub workflows).

> **Module docstring:** The rules for this repository only, which `krrood agents-md` writes into `AGENTS.md`
after the rules krrood ships.

## Contents

- **Classes:** [`GeneratedORMInterfacesRules`](#class-generatedorminterfacesrules) (0 methods), [`KrroodIsolationRules`](#class-krroodisolationrules) (0 methods), [`DomainSpecificConventionsRules`](#class-domainspecificconventionsrules) (0 methods), [`CramphIsolationRules`](#class-cramphisolationrules) (0 methods), [`PullRequestLabelsRules`](#class-pullrequestlabelsrules) (0 methods)

## Classes

### Class `GeneratedORMInterfacesRules`

**Source:** [`agent_rules.py:L18-L59`](../../../../agent_rules.py#L18-L59) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on the generated ORM interfaces.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KrroodIsolationRules`

**Source:** [`agent_rules.py:L65-L87`](../../../../agent_rules.py#L65-L87) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules keeping krrood independent of the other workspace packages.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DomainSpecificConventionsRules`

**Source:** [`agent_rules.py:L93-L101`](../../../../agent_rules.py#L93-L101) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules pointing to the conventions of one domain.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CramphIsolationRules`

**Source:** [`agent_rules.py:L104-L128`](../../../../agent_rules.py#L104-L128) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules keeping cramph independent of the motion and plan packages built on it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PullRequestLabelsRules`

**Source:** [`agent_rules.py:L134-L207`](../../../../agent_rules.py#L134-L207) | **Bases:** `Section` | **Class references:** 0 prod, 0 test

The rules on labelling pull requests by the kinds of change they make.

*No methods defined directly on this class (pure data/enum/marker class).*
