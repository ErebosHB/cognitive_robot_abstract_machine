[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.explanation.explanation`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py) (739 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 9 top-level functions, 31 total functions/methods (17 active, 14 test-only, 0 unreferenced)

## Overview

Implements inference provenance and human-readable explanations (`InferenceExplanation`, `ConditionAndBindings`, `register_inference`, `explain_inference`). Attaches weak-referenced explanations directly onto inferred `Symbol` objects, extracts full multi-line query statements from creation call stacks via AST span matching (`_get_query_source`), formats satisfied conditions with bindings, builds satisfaction-highlighted `QueryGraph` plots, and supports meta-EQL queries over satisfied conditions.

> **Module docstring:** Explanations of why an inference produced an instance: the conditions that held, the
bindings they held under and where in the source the query was written.

## Contents

- **Top-Level Functions:** [`_build_type_existence_condition`](#_build_type_existence_condition), [`_is_krrood_internal_frame`](#_is_krrood_internal_frame), [`_get_query_source`](#_get_query_source), [`_select_source_frame`](#_select_source_frame), [`_format_source_context`](#_format_source_context), [`_format_indented_source`](#_format_indented_source), [`_format_stack_trace`](#_format_stack_trace), [`register_inference`](#register_inference), [`explain_inference`](#explain_inference)
- **Classes:** [`ConditionAndBindings`](#class-conditionandbindings) (2 methods), [`InferenceExplanation`](#class-inferenceexplanation) (20 methods)

## Top-Level Functions

### `_build_type_existence_condition`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L66-L86`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L66-L86) (21 LOC)

```python
def _build_type_existence_condition(node_variable: SymbolicExpression, type_: type) -> SymbolicExpression
```

**Explanation:** Build an exists-condition that checks whether *node_variable* (or one of its
descendants) has a `_type_` that is a subclass of *type_*.

**Parameters:**
- `node_variable`: `SymbolicExpression` — The EQL variable node to test.
- `type_`: `type` — The type to check for subclass membership.

**Returns:** `SymbolicExpression` — An `krrood.entity_query_language.factories.exists` expression encoding the check.

**Implementation Details:**
- Key calls: `exists`, `and_`, `HasType`, `is_class`, `issubclass_`, `node_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:621 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:620 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:655 (InferenceExplanation.get_conditions_that_relate_variables_of_types)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:654 (InferenceExplanation.get_conditions_that_relate_variables_of_types)`

### `_is_krrood_internal_frame`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L89-L108`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L89-L108) (20 LOC)

```python
def _is_krrood_internal_frame(frame: StackFrame) -> bool
```

**Explanation:** Check whether *frame* belongs to the krrood package internals.

Uses `frame.module_name`, or, where it is absent, such as in a notebook cell, the
frame's file lying in a directory of the `krrood` namespace package.

**Parameters:**
- `frame`: `StackFrame` — The stack frame to test.

**Returns:** `bool` — `True` when the frame originates from within the krrood package.

**Implementation Details:**
- Key calls: `any`, `path.is_relative_to`, `Path(portion).resolve`, `Path`, `Path(frame.filename).resolve`, `frame.module_name.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:169 (_select_source_frame)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:174 (_select_source_frame)`
- Test references: `test/krrood_test/test_eql/test_stack.py:410 (test_a_frame_without_a_module_name_in_any_krrood_distribution_is_internal)`

### `_get_query_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L111-L148`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L111-L148) (38 LOC)

```python
def _get_query_source(frame: StackFrame) -> str | None
```

**Explanation:** Recovers the full multi-line Python statement containing `frame.lineno` for human-readable inference explanations. It loads the file via `linecache.getlines`, parses it with `ast.parse`, collects top-level and function/class-body statements, selects the candidate statement with the smallest `[lineno, end_lineno]` span covering `frame.lineno`, and returns it dedented (falling back to `frame.code_snippet` if the file cannot be read or matched).

**Contract (Docstring):** Extract the full source statement that contains `frame.lineno`.

**Parameters:**
- `frame`: `StackFrame` — The stack frame whose source to extract.

**Returns:** `str | None` — The full source statement at `frame.lineno`, or `frame.code_snippet` as a fallback.

**Implementation Details:**
- Key calls: `textwrap.dedent(''.join(stmt_lines)).rstrip`, `textwrap.dedent`, `''.join`, `getattr`, `ast.walk`, `isinstance`, `candidates.extend`, `list`, `ast.parse`, `linecache.getlines`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:200 (_format_indented_source)`

### `_select_source_frame`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L151-L178`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L151-L178) (28 LOC)

```python
def _select_source_frame(filtered_frames: list[StackFrame]) -> StackFrame | None
```

**Explanation:** Picks the most informative user-code `StackFrame` from a filtered list of creation-stack frames for explanation rendering. It prefers the innermost real source file (filename not starting with `<`) outside KRROOD internals (`not _is_krrood_internal_frame`), falls back to any non-internal frame (including synthetic frames like `<string>`), and finally defaults to `filtered_frames[0]` or `None` if empty.

**Contract (Docstring):** Select the best user-facing frame from *filtered_frames*.

Prefers frames from real source files over synthetic ones (`<string>`, `<frozen …>`),
and excludes krrood-internal frames.  Falls back to the innermost non-krrood frame when
all real-file frames are internal, and finally to the very first frame if nothing else
qualifies.

**Parameters:**
- `filtered_frames`: `list[StackFrame]` — Frames already filtered by `krrood.entity_query_language._stack.CallStack.filter`.

**Returns:** `StackFrame | None` — The selected `krrood.entity_query_language._stack.StackFrame`, or `None` if *filtered_frames* is empty.

**Implementation Details:**
- Key calls: `_is_krrood_internal_frame`, `frame.filename.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:419 (InferenceExplanation.as_string)`

### `_format_source_context`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L181-L189`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L181-L189) (9 LOC)

```python
def _format_source_context(source_frame: StackFrame) -> str
```

**Explanation:** Render the `(function, file:line)` context string for *source_frame*.

**Parameters:**
- `source_frame`: `StackFrame` — The frame to describe.

**Returns:** `str` — A parenthesised string of the form `(func_name, basename:lineno)`.

**Implementation Details:**
- Key calls: `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:420 (InferenceExplanation.as_string)`

### `_format_indented_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L192-L203`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L192-L203) (12 LOC)

```python
def _format_indented_source(source_frame: StackFrame | None) -> str
```

**Explanation:** Return the source statement at *source_frame*, indented by two spaces per line.

**Parameters:**
- `source_frame`: `StackFrame | None` — The frame whose source to render, or `None`.

**Returns:** `str` — The indented source string, or `" (unavailable)"` when no source is found.

**Implementation Details:**
- Key calls: `'\n'.join`, `query_source.splitlines`, `_get_query_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:421 (InferenceExplanation.as_string)`

### `_format_stack_trace`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L206-L222`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L206-L222) (17 LOC)

```python
def _format_stack_trace(stack: CallStack, focus_package: str | None) -> str
```

**Explanation:** Render up to ten frames of *stack* as a formatted call-stack string.

**Parameters:**
- `stack`: `CallStack` — The call stack to render.
- `focus_package`: `str | None` — When given, only frames whose module name contains this string are included; `None` includes all frames.

**Returns:** `str` — A multi-line string with one frame per entry.

**Implementation Details:**
- Key calls: `''.join`, `formatted.append`, `stack.filter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:438 (InferenceExplanation.as_string)`

### `register_inference`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L685-L724`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L685-L724) (40 LOC)

```python
def register_inference(instance: Any, variable_node: SymbolicExpression, result: OperationResult | None=None) -> None
```

**Explanation:** Attaches an `InferenceExplanation` directly to a newly inferred `Symbol` instance via `instance._inference_explanation_`, tying explanation lifetime to the object without a global registry. It ignores non-`Symbol` values and unmonitored `variable_node` types, constructs the explanation from `monitored.get_stack`, `variable_node._evaluation_root_query_`, and `result.satisfied_condition_ids`, and stores a weak reference to `instance` (falling back to a closure if weakref fails).

**Contract (Docstring):** Register an instance created via inference by attaching an
`InferenceExplanation` directly to the instance.

Only `krrood.symbol_graph.symbol_graph.Symbol` instances are supported.
Non-Symbol values (plain ints, strings, frozen third-party objects) are silently
ignored so that callers need no special-casing.

The explanation is stored directly as the `_inference_explanation_` field on
the instance (declared in `krrood.symbol_graph.symbol_graph.Symbol`),
keeping the explanation's lifecycle identical to the instance's lifecycle — no
separate global registry is needed.

**Parameters:**
- `instance`: `Any` — The instance to record.
- `variable_node`: `SymbolicExpression` — The variable node that produced the instance.
- `result`: `OperationResult | None` = `None` — The OperationResult from the evaluation, carrying satisfied condition IDs.

**Returns:** `None`

**Implementation Details:**
- Key calls: `weakref.ref`, `InferenceExplanation`, `monitored.get_stack`, `CallStack`, `monitored.is_monitored`, `type`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:212 (InferenceRecorder.on_result_yielded)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:308 (test_robust_monitoring_check)`

### `explain_inference`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L727-L739`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L727-L739) (13 LOC)

```python
def explain_inference(instance: Any) -> InferenceExplanation | None
```

**Explanation:** Retrieve the explanation of how the given instance was created through inference.

Returns `None` for non-`krrood.symbol_graph.symbol_graph.Symbol` values
or for Symbol instances that were not produced by an inference variable.

**Parameters:**
- `instance`: `Any` — The instance to explain.

**Returns:** `InferenceExplanation | None` — An `InferenceExplanation` if the instance was inferred, otherwise `None`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (39 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 39)
- Test references: `test/krrood_test/test_eql/test_explanation.py:85 (test_explain_inference_basic)`, `test/krrood_test/test_eql/test_explanation.py:116 (test_explain_inference_nested)`, `test/krrood_test/test_eql/test_explanation.py:147 (test_explain_inference_multiple_instances)`, `test/krrood_test/test_eql/test_explanation.py:148 (test_explain_inference_multiple_instances)`, `test/krrood_test/test_eql/test_explanation.py:188 (test_explain_inference_deeply_nested)` (+34 more)

## Classes

### Class `ConditionAndBindings`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L226-L275`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L226-L275) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Represents a condition and its associated bindings in the inference process.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `SymbolicExpression` | *(required)* | The condition expression. |
| `bindings` | `Bindings` | *(required)* | A dictionary mapping UUIDs of condition children to their corresponding bindings. |

#### `ConditionAndBindings.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L241-L263`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L241-L263) (23 LOC)

```python
def __repr__(self)
```

**Explanation:** A comparison shows each operand with the value it held, and a negation reads as
the sentence it states.

**Implementation Details:**
- Key calls: `','.join`, `str`, `isinstance`, `flatten_fragment_to_plain_text`, `EQLVerbalizer().build`, `EQLVerbalizer`, `self._operand_with_its_value_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ConditionAndBindings._operand_with_its_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L265-L275`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L265-L275) (11 LOC)

```python
def _operand_with_its_value_(self, *, operand: SymbolicExpression) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand`: `SymbolicExpression` — An operand of the condition.

**Returns:** `str` — The operand followed by the value the bindings give it, or the value alone for a literal.

**Implementation Details:**
- Key calls: `str`, `isinstance`, `repr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:248 (ConditionAndBindings.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:247 (ConditionAndBindings.__repr__)`

### Class `InferenceExplanation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L279-L682`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L279-L682) | **Bases:** `Symbol` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Explanation of how an instance was created through inference.

Inherits from `krrood.symbol_graph.symbol_graph.Symbol` so that every
explanation is a first-class entity in the SymbolGraph and therefore queryable
via EQL like any other domain object.

Lifecycle is tied to the inferred instance: the instance stores a strong reference
to this object via its `_inference_explanation_` attribute (see
`register_inference`), while this object stores only a *weak* reference back
to the instance.  This means the explanation is part of the same reference cluster
as the instance and is collected together with it — no global registry required.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query_node` | `SymbolicExpression` | *(required)* | The query node that was used to create the instance. |
| `stack` | `CallStack` | *(required)* | The call stack at the point of creation, as a `krrood.entity_query_language._stack.CallStack`. |
| `query_root` | `Query \| InstantiatedVariable` | *(required)* | The root of the query that was used to create the instance. |
| `satisfied_condition_ids` | `OrderedSet[UUID] \| None` | `None` | An ordered set of UUIDs of condition expressions that were satisfied (truth value = True) during the evaluation that produced this instance. None if no condition information is available. |
| `operation_result` | `OperationResult \| None` | `None` | The full `OperationResult` from the evaluation iteration that produced this instance.  Contains bindings, all_bindings, is_false, operand, previous_operation_result, and satisfied_condition_ids. None if no result information is available. |
| `_instance_ref` | `weakref.ref \| None` | `field(default=None, init=False, repr=False, compare=False)` |  |

#### `InferenceExplanation.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L330-L335`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L330-L335) (6 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any]) -> Self
```

**Explanation:** Creates a deep copy of this object.

**Parameters:**
- `memo`: `dict[int, Any]`

**Returns:** `Self` — This explanation itself, so a copy of an inferred instance shares the record of the query that inferred the original.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InferenceExplanation.instance`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L338-L344`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L338-L344) (7 LOC)

```python
@property
def instance(self) -> Any
```

**Explanation:** The inferred instance, or `None` if it has been garbage-collected.

**Returns:** `Any`

**Implementation Details:**
- Key calls: `self._instance_ref`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 19, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:429 (InferenceExplanation.as_string)`
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:76 (test_unfamiliar_instance_raises_unfamiliar_instance_error)`, `test/krrood_test/test_eql/test_meta_queries.py:179 (test_cabinet_drawer_values_are_in_cabinet)`

#### `InferenceExplanation.get_satisfied_conditions_as_string`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L346-L356`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L346-L356) (11 LOC)

```python
def get_satisfied_conditions_as_string(self) -> str
```

**Explanation:** Render all satisfied conditions as a single string, with each condition
separated by ' AND '.

**Returns:** `str` — A string containing all satisfied conditions joined by `\nAND `, or an empty string when no conditions were satisfied.

**Implementation Details:**
- Key calls: `'\nAND '.join`, `str`, `self.get_satisfied_conditions_and_their_bindings`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_explanation.py:1021 (test_nested_rule_explanation)`, `test/krrood_test/test_eql/test_explanation.py:1128 (test_a_satisfied_comparison_is_shown_with_the_values_it_held_for)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:306 (test_explain_inferred_semantic_annotations)`

#### `InferenceExplanation.get_satisfied_conditions_and_their_bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L358-L387`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L358-L387) (30 LOC)

```python
def get_satisfied_conditions_and_their_bindings(self) -> list[ConditionAndBindings]
```

**Explanation:** Extracts the list of atomic satisfied conditions (`ConditionAndBindings`) that justified an inferred instance. Returns `[]` if `operation_result` or `satisfied_condition_ids` is missing; otherwise resolves each ID via `self.query_root._get_expression_by_id_`, skips composite `LogicalOperator` wrappers except `Not`, and pairs each remaining condition with `self.operation_result.all_bindings`.

**Contract (Docstring):** Retrieve the list of satisfied non-logical condition expressions and negations
along with their bindings.

**Returns:** `list[ConditionAndBindings]` — A list of `ConditionAndBindings` objects, each pairing a satisfied condition expression (excluding `krrood.entity_query_language.operators.core_logical_operators.LogicalOperator` wrappers other than a negation) with the full variable bindings from the evaluation. An empty list is returned when no satisfaction data is available.

**Implementation Details:**
- Key calls: `self.query_root._get_expression_by_id_`, `isinstance`, `satisfied_conditions.append`, `ConditionAndBindings`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:355 (InferenceExplanation.get_satisfied_conditions_as_string)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:423 (InferenceExplanation.as_string)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:1000 (test_nested_rule_explanation)`, `test/krrood_test/test_eql/test_explanation.py:1145 (test_a_satisfied_negated_exists_is_part_of_the_satisfied_conditions)`

#### `InferenceExplanation.condition_graph`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L389-L405`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L389-L405) (17 LOC)

```python
def condition_graph(self) -> QueryGraph | None
```

**Explanation:** Build a QueryGraph of the full query tree with satisfaction data overlaid.

Each `QueryNode` carries an `is_satisfied` flag grounded directly on the
satisfied condition IDs.  Unsatisfied condition subtrees are also marked as
*faded* for visualization purposes.

**Returns:** `QueryGraph | None` — A `QueryGraph` instance, or None if no conditions exist or no satisfaction data is available.

**Implementation Details:**
- Key calls: `QueryGraph`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (11 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Test references: `test/krrood_test/test_eql/test_explanation.py:598 (test_condition_graph_pipeline_simple)`, `test/krrood_test/test_eql/test_explanation.py:621 (test_condition_graph_pipeline_nested_and_or)`, `test/krrood_test/test_eql/test_explanation.py:646 (test_condition_graph_pipeline_not)`, `test/krrood_test/test_eql/test_explanation.py:667 (test_condition_graph_pipeline_no_conditions)`, `test/krrood_test/test_eql/test_explanation.py:682 (test_condition_graph_pipeline_or_short_circuit)` (+6 more)

#### `InferenceExplanation.as_string`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L407-L440`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L407-L440) (34 LOC)

```python
def as_string(self, *, focus_package: str | ModuleType | None=None, show_trace: bool=False) -> str
```

**Explanation:** Formats an `InferenceExplanation` into a multi-line diagnostic report showing the inferred `instance`, producing `query_node`, extracted query source statement and file location (via `_select_source_frame` and `_format_indented_source`), and all satisfied conditions joined by `AND`. When `show_trace=True`, appends the formatted definition-time call stack optionally filtered to `focus_package` (accepting either a package name string or `ModuleType`).

**Contract (Docstring):** Convert an InferenceExplanation into a human-readable string.

**Parameters:**
- `focus_package`: `str | ModuleType | None` = `None` — Optional package name; only applies when `show_trace=True`.
- `show_trace`: `bool` = `False` — When `True`, append the call stack recorded at query- definition time.

**Returns:** `str` — A formatted string explaining the inference.

**Implementation Details:**
- Key calls: `isinstance`, `_format_stack_trace`, `'\n  AND '.join`, `str`, `self.get_satisfied_conditions_and_their_bindings`, `_format_indented_source`, `_format_source_context`, `_select_source_frame`, `self.stack.filter`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_eql/test_explanation.py:87 (test_explain_inference_basic)`, `test/krrood_test/test_eql/test_explanation.py:118 (test_explain_inference_nested)`, `test/krrood_test/test_eql/test_explanation.py:125 (test_explain_inference_nested)`, `test/krrood_test/test_eql/test_explanation.py:151 (test_explain_inference_multiple_instances)`, `test/krrood_test/test_eql/test_explanation.py:152 (test_explain_inference_multiple_instances)` (+4 more)

#### `InferenceExplanation.frame_count`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L447-L451`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L447-L451) (5 LOC)

```python
@property
def frame_count(self) -> int
```

**Explanation:** Number of frames in the captured call stack.

**Returns:** `int` — Returns `len(self.stack)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_stack.py:269 (test_frame_count_positive)`, `test/krrood_test/test_eql/test_stack.py:270 (test_frame_count_positive)`, `test/robokudo_test/test_camera_interface_observation.py:168 (SeekableImageSequence.get)`

#### `InferenceExplanation.is_triggered_from_method`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L453-L461`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L453-L461) (9 LOC)

```python
def is_triggered_from_method(self) -> bool
```

**Explanation:** Check whether any frame in the call stack is inside a class method or
classmethod.

**Returns:** `bool` — `True` if at least one frame has a non-`None` `class_object`, `False` otherwise.

**Implementation Details:**
- Key calls: `self.stack.is_from_method`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql/test_stack.py:283 (test_is_triggered_from_method_true_when_called_from_class)`

#### `InferenceExplanation.triggering_classes`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L463-L473`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L463-L473) (11 LOC)

```python
def triggering_classes(self) -> list[type]
```

**Explanation:** Retrieve the distinct class objects that appear in the call stack, in order of
first occurrence (innermost first).

Useful for answering "from which class was this inference triggered?"

**Returns:** `list[type]` — A list of class objects appearing in the stack, deduplicated and in innermost-first order.

**Implementation Details:**
- Key calls: `self.stack.classes`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_stack.py:296 (test_triggering_classes_contains_calling_class)`, `test/krrood_test/test_eql/test_stack.py:310 (test_triggering_classes_returns_list_of_types)`

#### `InferenceExplanation.triggering_functions`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L475-L486`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L475-L486) (12 LOC)

```python
def triggering_functions(self) -> list[Callable]
```

**Explanation:** Retrieve the distinct function objects that appear in the call stack, in order
of first occurrence (innermost first).

Nested functions defined inside other functions may not be resolvable and will
be absent from this list.

**Returns:** `list[Callable]` — A list of callable objects appearing in the stack, deduplicated and in innermost-first order.

**Implementation Details:**
- Key calls: `self.stack.functions`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_stack.py:320 (test_triggering_functions_returns_list_of_callables)`, `test/krrood_test/test_eql/test_stack.py:332 (test_triggering_functions_contains_module_level_helper)`

#### `InferenceExplanation.root_frame_in`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L488-L500`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L488-L500) (13 LOC)

```python
def root_frame_in(self, *, package: str) -> StackFrame | None
```

**Explanation:** Find the outermost `krrood.entity_query_language._stack.StackFrame`
whose `module_name` contains *package*.

This identifies the highest-level entry point into *package* that triggered the
inference, which is useful for understanding where inside your own library the
query was constructed.

**Parameters:**
- `package`: `str` — Substring matched against `StackFrame.module_name`.

**Returns:** `StackFrame | None` — The outermost matching frame, or `None` if no frame matches.

**Implementation Details:**
- Key calls: `self.stack.root_frame_in`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_stack.py:342 (test_root_frame_in_finds_frame_in_test_module)`, `test/krrood_test/test_eql/test_stack.py:352 (test_root_frame_in_returns_none_for_unknown_package)`, `test/krrood_test/test_eql/test_stack.py:371 (test_root_frame_in_outermost_wins)`

#### `InferenceExplanation.get_satisfied_condition_expressions_for_the_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L502-L517`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L502-L517) (16 LOC)

```python
def get_satisfied_condition_expressions_for_the_instance(self) -> Entity[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Returns:** `Entity[SymbolicExpression]` — An entity containing condition expressions that were satisfied during the inference of the instance.

**Implementation Details:**
- Key calls: `entity(node).where(explanation.satisfied_condition_ids != None, contains(explanation.satisfied_condition_ids, node_id(no`, `entity(node).where`, `entity`, `contains`, `node_id`, `self.create_query_node_variable`, `self.create_explanation_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:567 (InferenceExplanation.get_satisfied_comparator_conditions)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:581 (InferenceExplanation.get_satisfied_comparator_conditions_between_attributes)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:598 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:643 (InferenceExplanation.get_conditions_that_relate_variables_of_types)`
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:103 (test_drawer_satisfied_conditions_returns_comparators)`, `test/krrood_test/test_eql/test_meta_queries.py:110 (test_cabinet_satisfied_conditions_returns_comparator)`

#### `InferenceExplanation.get_values_of_variable_nodes_of_given_type`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L519-L539`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L519-L539) (21 LOC)

```python
def get_values_of_variable_nodes_of_given_type(self, *, type_: type) -> Entity[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type` — The type of the variable nodes to retrieve.

**Returns:** `Entity[SymbolicExpression]` — An entity containing variable nodes of the specified type that participated in the inference of the instance.

**Implementation Details:**
- Key calls: `entity(operation_result.all_bindings[node_identifier]).where(contains(operation_result.all_bindings, node_identifier)).d`, `entity(operation_result.all_bindings[node_identifier]).where`, `entity`, `contains`, `node_id`, `self.get_variable_nodes_of_given_type`, `self.create_query_node_variable`, `self.create_explanation_variable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:168 (test_drawer_handle_value_matches_instance)`, `test/krrood_test/test_eql/test_meta_queries.py:175 (test_cabinet_drawer_values_are_in_cabinet)`

#### `InferenceExplanation.get_variable_nodes_of_given_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L541-L560`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L541-L560) (20 LOC)

```python
def get_variable_nodes_of_given_type(self, *, type_: type, node_variable: SymbolicExpression | None=None) -> Entity[SymbolicExpression] | SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type`
- `node_variable`: `SymbolicExpression | None` = `None`

**Returns:** `Entity[SymbolicExpression] | SymbolicExpression` — An entity containing instances that participated in the inference of this instance.

**Implementation Details:**
- Key calls: `entity(node_variable).where(HasType(variable=node_variable, types_=Selectable), (node_type_ := node_type(node=node_varia`, `entity(node_variable).where`, `entity`, `HasType`, `node_type`, `is_class`, `issubclass_`, `self.create_query_node_variable`, `self.create_explanation_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:527 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:133 (test_drawer_connection_variable_nodes_count)`, `test/krrood_test/test_eql/test_meta_queries.py:143 (test_drawer_handle_variable_nodes_count)`, `test/krrood_test/test_eql/test_meta_queries.py:149 (test_cabinet_connection_variable_nodes_count)`, `test/krrood_test/test_eql/test_meta_queries.py:157 (test_cabinet_drawer_variable_nodes_count)`

#### `InferenceExplanation.get_satisfied_comparator_conditions`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L562-L572`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L562-L572) (11 LOC)

```python
def get_satisfied_comparator_conditions(self) -> Entity[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Returns:** `Entity[SymbolicExpression]` — An entity containing condition expressions that are comparators and were satisfied during the inference of the instance.

**Implementation Details:**
- Key calls: `entity(condition_node).where(HasType(variable=condition_node, types_=Comparator)).distinct`, `entity(condition_node).where`, `entity`, `HasType`, `self.get_satisfied_condition_expressions_for_the_instance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:116 (test_get_comparator_type_conditions)`

#### `InferenceExplanation.get_satisfied_comparator_conditions_between_attributes`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L574-L590`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L574-L590) (17 LOC)

```python
def get_satisfied_comparator_conditions_between_attributes(self) -> Entity[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Returns:** `Entity[SymbolicExpression]` — An entity containing condition expressions that are comparators and were satisfied during the inference of the instance and have Attribute nodes as both their left and right children.

**Implementation Details:**
- Key calls: `entity(condition_node).where(HasType(variable=condition_node, types_=Comparator), HasType(variable=condition_node.left, `, `entity(condition_node).where`, `entity`, `HasType`, `self.get_satisfied_condition_expressions_for_the_instance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:122 (test_get_comparators_between_attributes)`

#### `InferenceExplanation.get_conditions_that_relate_the_variables_of_type`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L592-L624`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L592-L624) (33 LOC)

```python
def get_conditions_that_relate_the_variables_of_type(self, *, type_: type) -> Entity[SymbolicExpression]
```

**Explanation:** Builds a meta-EQL `Entity[SymbolicExpression]` query over this explanation's satisfied condition AST nodes to find all distinct `Comparator` or `InstantiatedVariable` conditions relating two distinct child subtrees that each contain a variable of subtype `type_`. Uses `concatenation(child, variable_from(node_descendants(node=child)))` rather than nested built entities so `Exists` evaluates against the outer `sources` bindings properly.

**Parameters:**
- `type_`: `type`

**Returns:** `Entity[SymbolicExpression]` — An entity containing condition expressions that relate the participating instances in the inference of this instance.

**Implementation Details:**
- Key calls: `entity(condition_node).where(HasType(variable=condition_node, types_=(Comparator, InstantiatedVariable)), node_id(node=c`, `entity(condition_node).where`, `entity`, `HasType`, `node_id`, `_build_type_existence_condition`, `concatenation`, `variable_from`, `node_descendants`, `node_children` (+1 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:195 (test_drawer_conditions_relating_connections)`, `test/krrood_test/test_eql/test_meta_queries.py:210 (test_drawer_conditions_relating_bodies)`, `test/krrood_test/test_eql/test_meta_queries.py:218 (test_cabinet_conditions_relating_bodies)`, `test/krrood_test/test_eql/test_meta_queries.py:228 (test_cabinet_no_conditions_relating_connections)`

#### `InferenceExplanation.get_conditions_that_relate_variables_of_types`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L626-L658`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L626-L658) (33 LOC)

```python
def get_conditions_that_relate_variables_of_types(self, *, type_a: type, type_b: type) -> Entity[SymbolicExpression]
```

**Explanation:** Generalizes `get_conditions_that_relate_the_variables_of_type` to two potentially distinct types `type_a` and `type_b`. Constructs an EQL `Entity[SymbolicExpression]` query selecting distinct `Comparator` or `InstantiatedVariable` satisfied conditions that possess two distinct descendant nodes (`node_id(desc_a) != node_id(desc_b)`) satisfying `_build_type_existence_condition` for `type_a` and `type_b`, deduplicated by `node_id(condition_node)`.

**Contract (Docstring):** Generalisation of `get_conditions_that_relate_the_variables_of_type` for
two potentially different types.  Returns satisfied condition expressions that
have at least one descendant variable node whose `_type_` is a subclass of
*type_a* and at least one (different) descendant variable node whose `_type_`
is a subclass of *type_b*.

When `type_a == type_b` the semantics reduce to
`get_conditions_that_relate_the_variables_of_type`.

**Parameters:**
- `type_a`: `type` — First participant type.
- `type_b`: `type` — Second participant type.

**Returns:** `Entity[SymbolicExpression]` — An entity containing the matching condition expressions.

**Implementation Details:**
- Key calls: `entity(condition_node).where(HasType(variable=condition_node, types_=(Comparator, InstantiatedVariable)), node_id(node=d`, `entity(condition_node).where`, `entity`, `HasType`, `node_id`, `_build_type_existence_condition`, `variable_from`, `node_descendants`, `self.get_satisfied_condition_expressions_for_the_instance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_eql/test_meta_queries.py:241 (test_drawer_relates_fixed_connection_to_prismatic)`, `test/krrood_test/test_eql/test_meta_queries.py:249 (test_drawer_relates_fixed_connection_to_handle)`, `test/krrood_test/test_eql/test_meta_queries.py:256 (test_cabinet_relates_prismatic_connection_to_drawer)`, `test/krrood_test/test_eql/test_meta_queries.py:264 (test_get_conditions_that_relate_variables_of_types_is_symmetric)`, `test/krrood_test/test_eql/test_meta_queries.py:267 (test_get_conditions_that_relate_variables_of_types_is_symmetric)`

#### `InferenceExplanation.create_query_node_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L661-L674`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L661-L674) (14 LOC)

```python
@staticmethod
def create_query_node_variable(*, explanation_variable: Selectable[InferenceExplanation] | InferenceExplanation) -> Variable[SymbolicExpression] | SymbolicExpression
```

**Explanation:** Build a variable ranging over all descendant nodes of the explanation's query
root.

**Parameters:**
- `explanation_variable`: `Selectable[InferenceExplanation] | InferenceExplanation` — A `krrood.entity_query_language.core.base_expressions.Selectable` wrapping an `InferenceExplanation`, or an explanation instance used as a domain source.

**Returns:** `Variable[SymbolicExpression] | SymbolicExpression` — A `krrood.entity_query_language.core.variable.Variable` ranging over all descendant symbolic expressions of the query root.

**Implementation Details:**
- Key calls: `variable_from`, `node_descendants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:509 (InferenceExplanation.get_satisfied_condition_expressions_for_the_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:529 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:548 (InferenceExplanation.get_variable_nodes_of_given_type)`

#### `InferenceExplanation.create_explanation_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L676-L682`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py#L676-L682) (7 LOC)

```python
def create_explanation_variable(self) -> Selectable[InferenceExplanation] | InferenceExplanation
```

**Explanation:** Implementation defined in source.

**Returns:** `Selectable[InferenceExplanation] | InferenceExplanation` — A variable representing the explanation in the inference process.

**Implementation Details:**
- Key calls: `variable_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:508 (InferenceExplanation.get_satisfied_condition_expressions_for_the_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:526 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:549 (InferenceExplanation.get_variable_nodes_of_given_type)`
