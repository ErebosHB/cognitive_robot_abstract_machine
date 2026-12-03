[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.datastructures.callable_expression`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py) (367 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 3 classes, 3 top-level functions, 24 total functions/methods (22 active, 0 test-only, 2 unreferenced)

## Overview

Wraps expert-authored Python source snippets or constant conclusions into executable, AST-analyzed `CallableExpression` objects. Encapsulates expressions inside `_get_value(case)` functions, extracts only referenced scope symbols via `get_used_scope`, analyzes AST nodes via `VariableVisitor`, compiles bytecode once, and enforces runtime return-type and `mutually_exclusive` contracts whenever rules evaluate conditions or conclusions on a `Case`.

> **Module docstring:** Expressions written by an expert as source code, compiled and called on a case.

## Contents

- **Top-Level Functions:** [`get_used_scope`](#get_used_scope), [`compile_expression_to_code`](#compile_expression_to_code), [`parse_string_to_expression`](#parse_string_to_expression)
- **Classes:** [`VariableVisitor`](#class-variablevisitor) (8 methods), [`get_used_scope.<locals>.NameCollector`](#class-get_used_scopelocalsnamecollector) (0 methods), [`CallableExpression`](#class-callableexpression) (11 methods)

## Top-Level Functions

### `get_used_scope`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L84-L105`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L84-L105) (22 LOC)

```python
def get_used_scope(code_str, scope)
```

**Explanation:** Prunes an execution `scope` dictionary down to only the symbols actually read by `code_str` so serialized rule definitions emit minimal imports. Parses `code_str` in `'exec'` mode when starting with `'def'` or `'eval'` mode otherwise, walks the AST with the local `NameCollector` visitor to gather every `ast.Name` in `ast.Load` context, and returns `{k: scope[k] for k in collector.names if k in scope}`.

**Parameters:**
- `code_str`
- `scope`

**Implementation Details:**
- Key calls: `collector.visit`, `NameCollector`, `ast.parse`, `code_str.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:164 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:292 (CallableExpression.user_input)`

#### `NameCollector.get_used_scope.<locals>.__init__`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L91-L92`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L91-L92) (2 LOC)

```python
def __init__(self)
```

**Explanation:** Initializes the local `ast.NodeVisitor` inside `get_used_scope` with an empty `self.names` set that accumulates loaded identifier names during AST traversal.

**Implementation Details:**
- Mutates state: `self.names`
- Key calls: `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `get_used_scope` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NameCollector.get_used_scope.<locals>.visit_Name`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L94-L98`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L94-L98) (5 LOC)

```python
def visit_Name(self, node)
```

**Explanation:** AST visitor method inside `get_used_scope`'s local `NameCollector` that records `node.id` into `self.names` exclusively when `isinstance(node.ctx, ast.Load)` so assignment targets are ignored when filtering the rule's scope.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `isinstance`, `self.names.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `get_used_scope` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `compile_expression_to_code`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L339-L348`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L339-L348) (10 LOC)

```python
def compile_expression_to_code(expression_tree: AST) -> Any
```

**Explanation:** Compile an expression tree that was parsed from string into code that can be
executed using 'eval(code)'.

**Parameters:**
- `expression_tree`: `AST` — The parsed expression tree.

**Returns:** `Any` — The code that was compiled from the expression tree.

**Implementation Details:**
- Key calls: `compile`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:170 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:294 (CallableExpression.user_input)`

### `parse_string_to_expression`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L351-L367`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L351-L367) (17 LOC)

```python
def parse_string_to_expression(expression_str: str) -> AST
```

**Explanation:** Parse a string statement into an AST expression.

**Parameters:**
- `expression_str`: `str` — The string which will be parsed.

**Returns:** `AST` — The parsed expression.

**Implementation Details:**
- Key calls: `logging.debug`, `ast.dump`, `ast.parse`, `expression_str.startswith`, `encapsulate_user_input`, `CallableExpression.get_encapsulating_function`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:168 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:293 (CallableExpression.user_input)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:227 (UserPrompt.prompt_user_input_and_parse_to_expression)`

## Classes

### Class `VariableVisitor`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L33-L81`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L33-L81) | **Bases:** `ast.NodeVisitor` | **Class references:** 2 prod, 0 test

A visitor to extract all variables and comparisons from a python expression
represented as an AST tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `set[str]` | *(required)* |  |
| `all` | `list[ast.BoolOp]` | *(required)* |  |

#### `VariableVisitor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L42-L48`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L42-L48) (7 LOC)

```python
def __init__(self)
```

**Explanation:** Initializes the `ast.NodeVisitor` state buckets used to analyze a parsed `CallableExpression` AST: sets for free `variables`, literal `types`, and `callables`, a mapping `attributes` from base expressions to `ast.Attribute` nodes, and ordered lists `binary_ops` and `all` recording visited nodes.

**Implementation Details:**
- Mutates state: `self.all`, `self.attributes`, `self.binary_ops`, `self.callables`, `self.types`, `self.variables`
- Key calls: `list`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VariableVisitor.visit_Constant`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L50-L53`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L50-L53) (4 LOC)

```python
def visit_Constant(self, node)
```

**Explanation:** AST visitor hook for `ast.Constant` nodes that appends the node to `self.all`, records it in `self.types`, and continues traversal via `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `self.types.add`, `self.all.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_Constant) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Constant`

#### `VariableVisitor.visit_Call`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L55-L58`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L55-L58) (4 LOC)

```python
def visit_Call(self, node)
```

**Explanation:** AST visitor hook for `ast.Call` nodes that records the call expression in `self.all` and `self.callables` before recursively visiting its function target and arguments via `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `self.callables.add`, `self.all.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_Call) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Call`

#### `VariableVisitor.visit_Attribute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L60-L63`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L60-L63) (4 LOC)

```python
def visit_Attribute(self, node)
```

**Explanation:** AST visitor hook for `ast.Attribute` nodes that appends the node to `self.all`, indexes `self.attributes[node.value] = node` so `visit_Name` can distinguish attribute bases from standalone variables, and recurses with `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `self.all.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_Attribute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Attribute`

#### `VariableVisitor.visit_BinOp`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L65-L68`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L65-L68) (4 LOC)

```python
def visit_BinOp(self, node)
```

**Explanation:** AST visitor hook for `ast.BinOp` arithmetic/bitwise operations that logs the node in both `self.binary_ops` and `self.all` before visiting its left and right operands via `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `self.all.append`, `self.binary_ops.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_BinOp) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_BinOp`

#### `VariableVisitor.visit_BoolOp`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L70-L72`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L70-L72) (3 LOC)

```python
def visit_BoolOp(self, node)
```

**Explanation:** AST visitor hook for `ast.BoolOp` (`and`/`or`) expressions that records the node in `self.all` and recurses into its sub-expressions via `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `self.all.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_BoolOp) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_BoolOp`

#### `VariableVisitor.visit_Compare`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L74-L76`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L74-L76) (3 LOC)

```python
def visit_Compare(self, node)
```

**Explanation:** AST visitor hook for `ast.Compare` nodes that appends the comparison to `self.all` and delegates child traversal to `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `self.all.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_Compare) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Compare`

#### `VariableVisitor.visit_Name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L78-L81`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L78-L81) (4 LOC)

```python
def visit_Name(self, node)
```

**Explanation:** AST visitor hook for `ast.Name` identifiers that collects non-builtin standalone variable names into `self.variables` whenever `f'__{node.id}__'` is absent from `__builtins__` and `node` is not already tracked as an attribute target in `self.attributes`, then calls `self.generic_visit(node)`.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.generic_visit`, `dir`, `self.variables.add`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_Name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Name`

### Class `get_used_scope.<locals>.NameCollector`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L90-L98`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L90-L98) | **Bases:** `ast.NodeVisitor` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CallableExpression`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L108-L336`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L108-L336) | **Class references:** 50 prod, 5 test

A callable that is constructed from a string statement written by an expert.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `encapsulating_function_name` | `str` | `'_get_value'` |  |

#### `CallableExpression.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L115-L173`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L115-L173) (59 LOC)

```python
def __init__(self, user_input: str | None=None, conclusion_type: tuple[type, ...] | None=None, expression_tree: AST | None=None, scope: dict[str, Any] | None=None, conclusion: Any | None=None, mutually_exclusive: bool=True)
```

**Explanation:** Constructs and compiles a rule condition or conclusion expression from either expert source `user_input` or a concrete `conclusion` (raising `NoUserInputOrConclusionForCallableExpression` if both are `None`). Synthesizes source via `build_user_input_from_conclusion` when needed, extracts `user_defined_name`, wraps bare snippets in the `_get_value(case)` function signature via `encapsulate_user_input`, normalizes `conclusion_type`/`expected_types`, trims `scope` via `get_used_scope`, parses and compiles the AST (`self.expression_tree`, `self.code`), and runs `VariableVisitor` over the tree.

**Contract (Docstring):** Create a callable expression.

**Parameters:**
- `user_input`: `str | None` = `None` — The input given by the expert.
- `conclusion_type`: `tuple[type, ...] | None` = `None` — The type of the output of the callable.
- `expression_tree`: `AST | None` = `None` — The AST tree parsed from the user input.
- `scope`: `dict[str, Any] | None` = `None` — The scope to use for the callable expression.
- `conclusion`: `Any | None` = `None` — The conclusion to use for the callable expression.
- `mutually_exclusive`: `bool` = `True` — If True, the conclusion is mutually exclusive, i.e. the callable expression can only return one conclusion. If False, the callable expression can return multiple conclusions.

**Implementation Details:**
- Mutates state: `self._user_input`, `self.code`, `self.conclusion`, `self.conclusion_type`, `self.expected_types`, `self.expression_tree`, `self.mutually_exclusive`, `self.scope`, `self.user_defined_name`, `self.visitor`
- Key calls: `self.visitor.visit`, `VariableVisitor`, `compile_expression_to_code`, `parse_string_to_expression`, `get_used_scope`, `self.expected_types.add`, `self.expected_types.remove`, `set`, `is_iterable`, `tuple` (+6 more)
- Raises: `NoUserInputOrConclusionForCallableExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:54 (Case.__init__)`

#### `CallableExpression.get_encapsulating_function`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L176-L180`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L176-L180) (5 LOC)

```python
@classmethod
def get_encapsulating_function(cls, *, postfix: str='') -> str
```

**Explanation:** Get the encapsulating function that is used to wrap the user input.

**Parameters:**
- `postfix`: `str` = `''`

**Returns:** `str` — Returns `f'def {cls.encapsulating_function_name}{postfix}(case):'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:147 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:222 (CallableExpression.combine_with)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:225 (CallableExpression.combine_with)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:251 (CallableExpression.update_user_input_from_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:290 (CallableExpression.user_input)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:362 (parse_string_to_expression)`

#### `CallableExpression.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L182-L214`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L182-L214) (33 LOC)

```python
def __call__(self, case: Any, **kwargs) -> Any
```

**Explanation:** Evaluates the compiled expression against `case`, wrapping non-`Case` inputs via `create_case(case, max_recursion_idx=3)` and executing `eval(self.code, {'case': case, **self.scope})` (falling back to calling `scope['_get_value'](case)` when `eval` defines a function and returns `None`). When `conclusion_type` is configured, rejects `list`/`set` returns on `mutually_exclusive` rules and verifies every returned element's type against `self.expected_types` via `are_results_subclass_of_types`, wrapping any runtime failure in a contextual `ValueError`.

**Parameters:**
- `case`: `Any`
- `**kwargs`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `isinstance`, `create_case`, `eval`, `scope['_get_value']`, `issubclass`, `type`, `ValueError`, `make_list`, `are_results_subclass_of_types`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallableExpression.combine_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L216-L236`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L216-L236) (21 LOC)

```python
def combine_with(self, *, other: CallableExpression) -> CallableExpression
```

**Explanation:** Combine this callable expression with another callable expression using the
'and' operator.

**Parameters:**
- `other`: `CallableExpression`

**Returns:** `CallableExpression` — Returns `CallableExpression(new_user_input, conclusion_type=self.conclusion_type, mutually_exclusive=self.mutually_exclusive)`.

**Implementation Details:**
- Key calls: `CallableExpression`, `other.user_input.replace`, `self.get_encapsulating_function`, `self.user_input.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1750 (MultiClassRDR.stop_or_filter_conclusion)`

#### `CallableExpression.update_user_input_from_file`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L238-L251`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L238-L251) (14 LOC)

```python
def update_user_input_from_file(self, *, file_path: str, function_name: str)
```

**Explanation:** Update the user input from a file.

**Parameters:**
- `file_path`: `str`
- `function_name`: `str`

**Implementation Details:**
- Mutates state: `self.user_input`
- Key calls: `self.get_encapsulating_function`, `extracted_functions.get`, `extract_function_source`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallableExpression.write_to_python_file`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L253-L270`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L253-L270) (18 LOC)

```python
def write_to_python_file(self, *, file_path: str, append: bool=False)
```

**Explanation:** Write the callable expression to a python file.

**Parameters:**
- `file_path`: `str` — The path to the file where the callable expression will be written.
- `append`: `bool` = `False` — If True, the callable expression will be appended to the file. If False, the file will be overwritten.

**Implementation Details:**
- Key calls: `os.path.exists`, `open`, `f.write`, `'\n'.join`, `get_imports_from_scope`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallableExpression.user_input`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L273-L277`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L273-L277) (5 LOC)

```python
@property
def user_input(self)
```

**Explanation:** Get the user input.

**Returns:** Returns `self._user_input`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (26 sites) (cross-pkg: 0, intra-pkg: 26, dynamic: 7, tests: 3)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:164 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:168 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:213 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:184 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:221 (CallableExpression.combine_with)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:224 (CallableExpression.combine_with)` (+20 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:83 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_picks_the_first_differing_attribute_in_declaration_order)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:99 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_never_builds_a_condition_on_the_attribute_being_predicted)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:100 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_never_builds_a_condition_on_the_attribute_being_predicted)`

#### `CallableExpression.user_input[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L280-L296`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L280-L296) (17 LOC)

```python
@user_input.setter
def user_input(self, value: str)
```

**Explanation:** Set the user input.

**Parameters:**
- `value`: `str`

**Implementation Details:**
- Mutates state: `self._user_input`, `self.code`, `self.expression_tree`, `self.scope`, `self.user_defined_name`, `self.visitor`
- Key calls: `value.split('(')[0].replace`, `value.split`, `encapsulate_user_input`, `self.get_encapsulating_function`, `get_used_scope`, `parse_string_to_expression`, `compile_expression_to_code`, `VariableVisitor`, `self.visitor.visit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (24 sites) (cross-pkg: 0, intra-pkg: 24, dynamic: 7, tests: 3)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:164 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:168 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:213 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:184 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:221 (CallableExpression.combine_with)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:224 (CallableExpression.combine_with)` (+18 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:83 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_picks_the_first_differing_attribute_in_declaration_order)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:99 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_never_builds_a_condition_on_the_attribute_being_predicted)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:100 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_never_builds_a_condition_on_the_attribute_being_predicted)`

#### `CallableExpression.__eq__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L298-L306`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L298-L306) (9 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Check if two callable expressions are equal.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:201 (CaseAttribute.__eq__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:202 (CaseAttribute.__eq__)`

#### `CallableExpression.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L308-L317`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L308-L317) (10 LOC)

```python
def __hash__(self)
```

**Explanation:** Hash the callable expression.

**Returns:** Returns `hash((self.user_input, conclusion_hash))`.

**Implementation Details:**
- Key calls: `hash`, `isinstance`, `frozenset`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallableExpression.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L319-L336`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py#L319-L336) (18 LOC)

```python
def __str__(self)
```

**Explanation:** Return the user string where each compare is written in a line using compare
column offset start and end.

**Implementation Details:**
- Key calls: `len`, `'\n'.join`, `enumerate`, `all_binary_ops.append`, `sorted`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
