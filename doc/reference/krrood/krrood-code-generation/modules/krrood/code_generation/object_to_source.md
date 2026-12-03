[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.object_to_source`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py) (159 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 0 classes, 6 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Canonical conversion helpers turning live Python type hints, values, and dictionary items into Python source-code strings (`extract_types`, `stringify_type_hint`, `value_to_source`, `render_dict_literal`, `get_types_to_import_from_type_hints`, `get_types_to_import_from_function_type_hints`). Handles `ForwardRef`, generic aliases, enums, builtins, and function signature hint extraction.

> **Module docstring:** Create Python source-code strings from live objects (type hints, values, dict literals).

## Contents

- **Top-Level Functions:** [`extract_types`](#extract_types), [`stringify_type_hint`](#stringify_type_hint), [`value_to_source`](#value_to_source), [`render_dict_literal`](#render_dict_literal), [`get_types_to_import_from_type_hints`](#get_types_to_import_from_type_hints), [`get_types_to_import_from_function_type_hints`](#get_types_to_import_from_function_type_hints)

## Top-Level Functions

### `extract_types`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:L25-L53`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py#L25-L53) (29 LOC)

```python
def extract_types(type_hint: Any, seen: set[type] | None=None) -> set[type]
```

**Explanation:** Recursively traverses a Python `type_hint` and populates a `seen` set with every concrete class referenced by it. It ignores strings, `ForwardRef` objects, and already-seen entries; for parameterized generic hints (`get_origin(type_hint)` is truthy), it adds the origin and recurses over `get_args(type_hint)`, while for plain classes (`isinstance(type_hint, type)`) it adds the class directly.

**Contract (Docstring):** Collect every class a type hint names: the hint itself if it is a class, otherwise
its origin and the classes its arguments name.

**Parameters:**
- `type_hint`: `Any` — The type hint to collect the classes of.
- `seen`: `set[type] | None` = `None` — The classes collected so far, extended in place.

**Returns:** `set[type]` — The collected classes.

**Implementation Details:**
- Recursive implementation.
- Key calls: `seen.add`, `extract_types`, `isinstance`, `get_args`, `get_origin`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:127 (get_types_to_import_from_type_hints)`, `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:129 (get_types_to_import_from_type_hints)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:171 (ORMatic.__post_init__)`

### `stringify_type_hint`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:L56-L87`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py#L56-L87) (32 LOC)

```python
def stringify_type_hint(type_hint: Any) -> str
```

**Explanation:** Canonical recursive serializer converting a Python `type_hint` into a source-code annotation string. It passes raw strings through, unwraps `ForwardRef.__forward_arg__`, formats generic aliases as `Origin[Arg1, Arg2]` (capitalizing the origin name), emits `__name__` for `builtins` types and `__qualname__` for user/library classes, and falls back to `str(type_hint)` for other typing objects.

**Contract (Docstring):** Recursively convert a type hint to its string representation.

Handles `typing.ForwardRef`, generic aliases (e.g. `List[int]`), builtins,
and qualified names.  This is the **single canonical** function for converting type
hints to source-code strings — use it everywhere instead of manual `t.__name__`
concatenation.

**Parameters:**
- `type_hint`: `Any` — The type hint to convert.

**Returns:** `str` — A Python source-code string for the type.

**Implementation Details:**
- Recursive implementation.
- Key calls: `str`, `isinstance`, `getattr(origin, '__name__', str(origin)).capitalize`, `getattr`, `', '.join`, `stringify_type_hint`, `get_args`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (14 sites) (cross-pkg: 0, intra-pkg: 14, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:63 (FunctionParameter.string_type_hint)`, `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:110 (FunctionMetaData.string_return_type_hint)`, `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:105 (value_to_source)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1199 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1441 (SingleClassRDR.conclusion_type_hint)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1444 (SingleClassRDR.conclusion_type_hint)` (+8 more)
- Test references: `test/krrood_test/test_code_generation/test_object_to_source.py:15 (TestStringifyTypeHint.test_builtin_types)`, `test/krrood_test/test_code_generation/test_object_to_source.py:16 (TestStringifyTypeHint.test_builtin_types)`, `test/krrood_test/test_code_generation/test_object_to_source.py:17 (TestStringifyTypeHint.test_builtin_types)`, `test/krrood_test/test_code_generation/test_object_to_source.py:18 (TestStringifyTypeHint.test_builtin_types)`, `test/krrood_test/test_code_generation/test_object_to_source.py:21 (TestStringifyTypeHint.test_string_input)` (+5 more)

### `value_to_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:L90-L106`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py#L90-L106) (17 LOC)

```python
def value_to_source(value: object) -> str
```

**Explanation:** Convert a Python value to its source-code representation.

Handles: `None`, booleans, integers, floats, strings, enum members,
and type objects.  Falls back to `repr(value)` for unrecognized types.

**Parameters:**
- `value`: `object` — The Python value to convert.

**Returns:** `str` — A source-code string.

**Implementation Details:**
- Key calls: `repr`, `isinstance`, `is_typing_type`, `stringify_type_hint`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:129 (VerbalizationResultGenerator._entry)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:344 (build_user_input_from_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:341 (build_user_input_from_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:337 (build_user_input_from_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:333 (build_user_input_from_conclusion)`
- Test references: `test/krrood_test/test_code_generation/test_object_to_source.py:49 (TestValueToSource.test_none)`, `test/krrood_test/test_code_generation/test_object_to_source.py:52 (TestValueToSource.test_bool)`, `test/krrood_test/test_code_generation/test_object_to_source.py:53 (TestValueToSource.test_bool)`, `test/krrood_test/test_code_generation/test_object_to_source.py:56 (TestValueToSource.test_int_float)`, `test/krrood_test/test_code_generation/test_object_to_source.py:57 (TestValueToSource.test_int_float)` (+5 more)

### `render_dict_literal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:L109-L117`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py#L109-L117) (9 LOC)

```python
def render_dict_literal(items: Iterable[Tuple[str, str]]) -> str
```

**Explanation:** Render a dict-display literal `{key: value, ...}` from source fragments.

**Parameters:**
- `items`: `Iterable[Tuple[str, str]]` — The `(key_source, value_source)` pairs, already rendered to source and in the order they should appear.

**Returns:** `str` — The dict literal source (`"{}"` when there are no items).

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:274 (RippleDownRulesSerializer._render_corner_cases)`

### `get_types_to_import_from_type_hints`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:L120-L138`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py#L120-L138) (19 LOC)

```python
def get_types_to_import_from_type_hints(hints: list[type]) -> list[type]
```

**Explanation:** Extract importable types from a list of type hints.

**Parameters:**
- `hints`: `list[type]` — A list of type hints to extract types from.

**Returns:** `list[type]` — A set of types that need to be imported.

**Implementation Details:**
- Key calls: `isinstance`, `is_builtin_type`, `to_import.append`, `extract_types`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:159 (get_types_to_import_from_function_type_hints)`

### `get_types_to_import_from_function_type_hints`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:L141-L159`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py#L141-L159) (19 LOC)

```python
def get_types_to_import_from_function_type_hints(function: Callable) -> list[type]
```

**Explanation:** Extract importable types from a function's annotations.

**Parameters:**
- `function`: `Callable` — The function to extract type hints from.

**Returns:** `list[type]` — A list of types that need to be imported.

**Implementation Details:**
- Key calls: `get_types_to_import_from_type_hints`, `sig.parameters.values`, `all_hints.append`, `list`, `hints.values`, `inspect.signature`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:163 (FunctionCaseGenerator.generate)`
