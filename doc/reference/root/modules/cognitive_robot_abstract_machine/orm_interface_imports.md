[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `cognitive_robot_abstract_machine.orm_interface_imports`

- **Source:** [`cognitive_robot_abstract_machine/orm_interface_imports.py`](../../../../../cognitive_robot_abstract_machine/orm_interface_imports.py) (51 lines)
- **Package / Subpackage:** `root/cognitive_robot_abstract_machine`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Custom AST-based `CodeRuleChecker` (`ModuleLevelOrmInterfaceImportChecker`) registered in `agent_rules.py` and executed by `krrood check` in pre-commit and CI. It parses each Python file (exempting `generate_orm.py` scripts, whose module-level imports declare ORM dependency edges), delegates to `krrood.source_analysis.import_graph.ModuleLevelImportFinder` to locate imports executed at module load time, and yields a `CodeRuleViolation` whenever any imported module or alias path contains `ormatic_interface`, ensuring packages remain importable on fresh checkouts before ORM generation.

> **Module docstring:** Finds the imports of a generated ORM interface that run when a module is loaded.

## Contents

- **Classes:** [`ModuleLevelOrmInterfaceImportChecker`](#class-modulelevelorminterfaceimportchecker) (1 methods)

## Classes

### Class `ModuleLevelOrmInterfaceImportChecker`

**Source:** [`cognitive_robot_abstract_machine/orm_interface_imports.py:L24-L51`](../../../../../cognitive_robot_abstract_machine/orm_interface_imports.py#L24-L51) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 3 test

Finds every import of a generated ORM interface that runs when its module is loaded,
in every module but an interface's generator.

#### `ModuleLevelOrmInterfaceImportChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/orm_interface_imports.py:L31-L51`](../../../../../cognitive_robot_abstract_machine/orm_interface_imports.py#L31-L51) (21 LOC)

```python
@override
def violations(self, *, path: Path) -> Iterator[CodeRuleViolation]
```

**Explanation:** AST-based rule checker method invoked by `krrood check` across Python source files (registered via `GeneratedORMInterfacesRules` in `agent_rules.py`). Immediately exempts `generate_orm.py` scripts (whose module-level imports declare ORM dependency order), parses all other files with `ast.parse`, finds load-time imports using `ModuleLevelImportFinder`, and yields a `CodeRuleViolation` with line span for every import statement referencing a module segment named `ormatic_interface`.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `Iterator[CodeRuleViolation]` — Every place in it that breaks the rule.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `isinstance`, `imported_modules.append`, `any`, `module.split`, `CodeRuleViolation`, `Path`, `finder.visit`, `ast.parse`, `path.read_text`, `str` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interface_imports.py:63 (test_the_imports_run_when_the_module_is_loaded_are_reported)`, `test/cognitive_robot_abstract_machine_test/test_orm_interface_imports.py:75 (test_a_generator_may_import_interfaces_when_it_is_loaded)`
