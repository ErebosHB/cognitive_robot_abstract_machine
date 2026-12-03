[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.framework.registry`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py) (56 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 1 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PhraseRuleRegistry.loaded_rules()`, lazily importing all grammar rule modules (`_load_rule_modules`) and discovering every concrete `PhraseRule` subclass with `joins_grammar=True` to build the active dispatch table.

> **Module docstring:** The grammar a verbalization dispatches over.

## Contents

- **Top-Level Functions:** [`_load_rule_modules`](#_load_rule_modules)
- **Classes:** [`PhraseRuleRegistry`](#class-phraseruleregistry) (1 methods)

## Top-Level Functions

### `_load_rule_modules`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py:L20-L30`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py#L20-L30) (11 LOC)

```python
def _load_rule_modules() -> None
```

**Explanation:** Import every `rules` module of the grammar package, so a construct's
`PhraseRule` subclasses are loaded once its `grammar/<construct>/rules.py`
exists.

**Returns:** `None`

**Implementation Details:**
- Key calls: `pkgutil.walk_packages`, `module_info.name.endswith`, `importlib.import_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py:33 (<module>)`

## Classes

### Class `PhraseRuleRegistry`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py:L39-L56`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py#L39-L56) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 12 test

The grammar rules a verbalization dispatches over.

#### `PhraseRuleRegistry.loaded_rules`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py:L45-L56`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py#L45-L56) (12 LOC)

```python
@classmethod
def loaded_rules(cls) -> list[PhraseRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[PhraseRule]` — One instance of every concrete `PhraseRule` subclass loaded when this is called whose `PhraseRule.joins_grammar` is `True`: those of the grammar package, and those of any other module, such as a krrood part's own constructs.

**Implementation Details:**
- Key calls: `rule_class`, `concrete_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 9)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:98 (fold)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:86 (EQLVerbalizer.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:106 (EQLVerbalizer._match_context)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_grammar_queryable.py:23 (test_registry_is_a_list_of_phrase_rules)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_queryable.py:32 (test_grammar_is_queryable_with_eql_by_construct)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:66 (test_rules_registry_is_exactly_one_instance_per_concrete_rule)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:80 (test_registry_includes_a_module_level_rule_defined_outside_the_grammar_package)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:101 (test_registry_excludes_a_rule_that_opts_out_of_the_grammar)` (+4 more)
