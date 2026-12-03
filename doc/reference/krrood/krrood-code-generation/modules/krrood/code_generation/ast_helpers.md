[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.ast_helpers`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py) (147 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 0 classes, 9 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Provides concise helper builders (`ast_load_name`, `ast_attribute_access`, `ast_enum_member`, `ast_call`, `ast_compare`, `ast_comparison_operator_class`, `ast_with_block`) and unparsing helpers (`ast_unparse_expression`, `ast_unparse_statements`) over Python's `ast` module. Used by `krrood` source emitters and code generators (such as `source_emission`, `dataclass_source`, and downstream `krrood-rdr` / `krrood-ormatic` generators) to construct readable, location-fixed Python ASTs.

> **Module docstring:** Builders for the `ast` nodes used when generating Python source, so code generators
read as *what* they emit rather than *how* the AST is spelled.

Each name starts with `ast_` to say it builds or renders an AST node.

## Contents

- **Top-Level Functions:** [`ast_load_name`](#ast_load_name), [`ast_attribute_access`](#ast_attribute_access), [`ast_enum_member`](#ast_enum_member), [`ast_call`](#ast_call), [`ast_compare`](#ast_compare), [`ast_comparison_operator_class`](#ast_comparison_operator_class), [`ast_with_block`](#ast_with_block), [`ast_unparse_expression`](#ast_unparse_expression), [`ast_unparse_statements`](#ast_unparse_statements)

## Top-Level Functions

### `ast_load_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L17-L24`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L17-L24) (8 LOC)

```python
def ast_load_name(identifier: str) -> ast.Name
```

**Explanation:** Build a load-context name reference.

**Parameters:**
- `identifier`: `str` — The identifier to reference.

**Returns:** `ast.Name` — An `ast.Name` in load context.

**Implementation Details:**
- Key calls: `ast.Name`, `ast.Load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:45 (ast_enum_member)`, `krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:62 (ast_call)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:216 (RippleDownRulesSerializer.to_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:122 (VariableSourceEmitter.emit)`
- Test references: `test/krrood_test/test_code_generation/test_ast_helpers.py:55 (test_ast_call_passes_positional_then_keyword_arguments)`

### `ast_attribute_access`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L27-L35`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L27-L35) (9 LOC)

```python
def ast_attribute_access(value: ast.expr, attribute_name: str) -> ast.Attribute
```

**Explanation:** Build a load-context attribute access `value.attribute_name`.

**Parameters:**
- `value`: `ast.expr` — The expression the attribute is read from.
- `attribute_name`: `str` — The attribute to read.

**Returns:** `ast.Attribute` — An `ast.Attribute` in load context.

**Implementation Details:**
- Key calls: `ast.Attribute`, `ast.Load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:45 (ast_enum_member)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:215 (RippleDownRulesSerializer.to_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:132 (AttributeSourceEmitter.emit)`

### `ast_enum_member`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L38-L45`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L38-L45) (8 LOC)

```python
def ast_enum_member(member: enum.Enum) -> ast.Attribute
```

**Explanation:** Build the attribute access that reconstructs an enum member (`EnumType.MEMBER`).

**Parameters:**
- `member`: `enum.Enum` — The enum member to reference.

**Returns:** `ast.Attribute` — An `ast.Attribute` accessing the member on its enum class.

**Implementation Details:**
- Key calls: `ast_attribute_access`, `ast_load_name`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:216 (EnumSourceEmitter.emit)`

### `ast_call`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L48-L68`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L48-L68) (21 LOC)

```python
def ast_call(function_name: str, arguments: list[ast.expr], keyword_arguments: dict[str, ast.expr] | None=None) -> ast.Call
```

**Explanation:** Build a call of a named function.

**Parameters:**
- `function_name`: `str` — The name of the function to call.
- `arguments`: `list[ast.expr]` — The positional arguments.
- `keyword_arguments`: `dict[str, ast.expr] | None` = `None` — The keyword arguments, keyed by parameter name.

**Returns:** `ast.Call` — An `ast.Call`.

**Implementation Details:**
- Key calls: `ast.Call`, `ast_load_name`, `list`, `ast.keyword`, `(keyword_arguments or {}).items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:238 (DataclassSourceEmitter.emit)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:101 (RuleTreeSourceEmitter.emit_rule_body)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:188 (FactoryCallSourceEmitter.emit)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:287 (BranchSourceEmitter.emit)`
- Test references: `test/krrood_test/test_code_generation/test_ast_helpers.py:55 (test_ast_call_passes_positional_then_keyword_arguments)`

### `ast_compare`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L71-L82`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L71-L82) (12 LOC)

```python
def ast_compare(left: ast.expr, operator_class: type[ast.cmpop], right: ast.expr) -> ast.Compare
```

**Explanation:** Build a single binary comparison `left <op> right`.

**Parameters:**
- `left`: `ast.expr` — The left-hand operand.
- `operator_class`: `type[ast.cmpop]` — The comparison-operator class (e.g. `ast.Eq`).
- `right`: `ast.expr` — The right-hand operand.

**Returns:** `ast.Compare` — An `ast.Compare` with one operator and one comparator.

**Implementation Details:**
- Key calls: `ast.Compare`, `operator_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:158 (ComparisonSourceEmitter.emit)`

### `ast_comparison_operator_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L85-L110`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L85-L110) (26 LOC)

```python
def ast_comparison_operator_class(operation: Callable[[Any, Any], Any]) -> type[ast.cmpop] | None
```

**Explanation:** Maps Python standard-library `operator` binary comparison functions (`eq`, `ne`, `lt`, `le`, `gt`, `ge`) via structural pattern matching to their corresponding `ast.cmpop` subclass (`ast.Eq`, `ast.NotEq`, `ast.Lt`, `ast.LtE`, `ast.Gt`, `ast.GtE`). Returns `None` for any non-comparison callable, allowing downstream AST emitters (such as rule/condition generators) to render operator functions as native Python comparison expressions.

**Contract (Docstring):** Return the comparison-operator class that renders a comparison function.

**Parameters:**
- `operation`: `Callable[[Any, Any], Any]` — A comparison function from `operator`, such as `operator.eq`.

**Returns:** `type[ast.cmpop] | None` — The matching class, such as `ast.Eq`, or `None` for any other function.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:154 (ComparisonSourceEmitter.can_emit_source_for_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:160 (ComparisonSourceEmitter.emit)`
- Test references: `test/krrood_test/test_code_generation/test_ast_helpers.py:38 (test_ast_comparison_operator_class_renders_the_operation)`, `test/krrood_test/test_code_generation/test_ast_helpers.py:45 (test_ast_comparison_operator_class_is_none_for_a_function_that_is_no_comparison)`

### `ast_with_block`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L113-L124`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L113-L124) (12 LOC)

```python
def ast_with_block(context: ast.expr, body: list[ast.stmt]) -> ast.With
```

**Explanation:** Build a `with context:` statement wrapping *body*.

**Parameters:**
- `context`: `ast.expr` — The context-manager expression.
- `body`: `list[ast.stmt]` — The statements nested under the `with`.

**Returns:** `ast.With` — An `ast.With` with a single unnamed item.

**Implementation Details:**
- Key calls: `ast.With`, `ast.withitem`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:117 (RuleTreeSourceEmitter.emit_rule_body)`

### `ast_unparse_expression`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L127-L134`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L127-L134) (8 LOC)

```python
def ast_unparse_expression(expression: ast.expr) -> str
```

**Explanation:** Render a single expression to source, filling in required node locations.

**Parameters:**
- `expression`: `ast.expr` — The expression to render.

**Returns:** `str` — The unparsed source string.

**Implementation Details:**
- Key calls: `ast.unparse`, `ast.fix_missing_locations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:92 (DataclassConstructorSerializer.to_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:222 (RippleDownRulesSerializer.to_source)`
- Test references: `test/krrood_test/test_code_generation/test_ast_helpers.py:57 (test_ast_call_passes_positional_then_keyword_arguments)`, `test/krrood_test/test_code_generation/test_source_emission.py:59 (test_emitted_value_evaluates_back_to_the_value)`, `test/krrood_test/test_code_generation/test_source_emission.py:104 (test_emitted_dataclass_rebuilds_an_equal_instance_and_references_its_types)`, `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:45 (test_emitted_condition_reads_as_the_authored_condition)`

### `ast_unparse_statements`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py:L137-L147`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py#L137-L147) (11 LOC)

```python
def ast_unparse_statements(statements: list[ast.stmt]) -> str
```

**Explanation:** Render a list of statements to source, filling in required node locations.

**Parameters:**
- `statements`: `list[ast.stmt]` — The statements to render as a module body.

**Returns:** `str` — The unparsed source string.

**Implementation Details:**
- Key calls: `ast.unparse`, `ast.fix_missing_locations`, `ast.Module`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:228 (RippleDownRulesSerializer.to_source)`
