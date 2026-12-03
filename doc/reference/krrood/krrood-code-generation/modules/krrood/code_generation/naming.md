[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.naming`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/naming.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/naming.py) (37 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Thin wrapper around `inflection` exposing `to_snake_case`, `to_camel_case`, and `camel_case_to_lower_camel_case` (with empty-string guards) for normalizing generated Python class, field, and variable identifiers.

> **Module docstring:** Naming-convention helpers for generated Python identifiers.

## Contents

- **Top-Level Functions:** [`to_snake_case`](#to_snake_case), [`to_camel_case`](#to_camel_case), [`camel_case_to_lower_camel_case`](#camel_case_to_lower_camel_case)

## Top-Level Functions

### `to_snake_case`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/naming.py:L12-L20`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/naming.py#L12-L20) (9 LOC)

```python
def to_snake_case(name: str) -> str
```

**Explanation:** Convert any string to snake_case.

**Parameters:**
- `name`: `str` — The string to convert.

**Returns:** `str` — The snake_case string.

**Implementation Details:**
- Key calls: `inflection.underscore`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:265 (RDFPropertyExtractor.extract)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:659 (get_func_rdr_model_name)`
- Test references: `test/coraplex_test/test_designator/test_parameter_mixins.py:145 (parameter_name)`, `test/krrood_test/test_code_generation/test_naming.py:69 (TestToSnakeCase.test_converts_camel_to_snake)`

### `to_camel_case`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/naming.py:L23-L27`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/naming.py#L23-L27) (5 LOC)

```python
def to_camel_case(name: str) -> str
```

**Explanation:** Convert snake_case to CamelCase. E.g. `'my_func'` → `'MyFunc'`.

**Parameters:**
- `name`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `inflection.camelize`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:159 (FunctionCaseGenerator.generate)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:266 (RDFPropertyExtractor.extract)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:370 (OntologyInfo.base_class_name)`
- Test references: `test/krrood_test/test_code_generation/test_naming.py:39 (TestToCamelCase.test_converts_snake_to_camel)`, `test/krrood_test/test_code_generation/test_naming.py:45 (TestToCamelCase.test_returns_str)`, `test/krrood_test/test_code_generation/test_naming.py:51 (TestToCamelCase.test_result_is_nonempty_for_nonempty_input)`

### `camel_case_to_lower_camel_case`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/naming.py:L30-L37`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/naming.py#L30-L37) (8 LOC)

```python
def camel_case_to_lower_camel_case(name: str) -> str
```

**Explanation:** Convert a CamelCase name to a lowerCamelCase name.

E.g. `"Distance"` → `"distance"`, `"MyDistance"` → `"myDistance"`.

**Parameters:**
- `name`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `inflection.camelize`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:181 (RippleDownRulesSerializer.case_variable_name)`
- Test references: `test/krrood_test/test_code_generation/test_naming.py:89 (TestCamelCaseToLowerCamelCase.test_lowercases_first_character)`
