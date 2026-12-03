[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language._stack`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py) (311 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 1 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines memory-safe call-stack provenance containers (`StackFrame` and `CallStack`) that eagerly extract filenames, line numbers, owner classes, resolved callables, module names, and optional scope snapshots from live Python frames and immediately drop frame references to prevent memory leaks. Provides the fast `CallStack.capture` path (filtering third-party site-packages inline via `_is_external_filename` and reading source via `linecache`) as well as post-hoc `filter`, `root_frame_in`, and method/class inspection helpers.

> **Module docstring:** Explicit data structures for call stack frames captured during EQL object creation.

Typed, memory-safe dataclasses that eagerly extract all needed data from a live
`inspect.FrameInfo` and immediately drop the live frame reference, avoiding memory
leaks from retained frame objects.

## Contents

- **Top-Level Functions:** [`_is_external_filename`](#_is_external_filename)
- **Classes:** [`StackFrame`](#class-stackframe) (5 methods), [`CallStack`](#class-callstack) (8 methods)

## Top-Level Functions

### `_is_external_filename`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L199-L205`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L199-L205) (7 LOC)

```python
def _is_external_filename(filename: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `filename`: `str` — A source file path.

**Returns:** `bool` — `True` when *filename* lives in an installed third-party package (`site-packages` or `dist-packages`).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:248 (CallStack.capture)`, `krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:263 (CallStack.filter)`

## Classes

### Class `StackFrame`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L20-L196`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L20-L196) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 18 test

A single frame in a captured call stack.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `filename` | `str` | *(required)* | Full path to the source file. |
| `lineno` | `int` | *(required)* | Line number within the source file. |
| `function_name` | `str` | *(required)* | Name of the function or method. |
| `code_snippet` | `str \| None` | *(required)* | One source line, stripped; `None` if unavailable. |
| `class_object` | `type \| None` | *(required)* | The class that owns this method, or `None` for free functions. |
| `function_object` | `Callable \| None` | *(required)* | The callable object for this frame, or `None` if not resolvable. |
| `module_name` | `str \| None` | *(required)* | Dotted module name (string, not `ModuleType`) to avoid reference leaks. |
| `global_namespace` | `dict[str, Any] \| None` | `None` | Shallow snapshot of the frame's `f_globals`, or `None` when scope was not captured. |
| `local_namespace` | `dict[str, Any] \| None` | `None` | Shallow snapshot of the frame's `f_locals`, or `None` when scope was not captured. |

#### `StackFrame.is_method`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L73-L77`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L73-L77) (5 LOC)

```python
@property
def is_method(self) -> bool
```

**Explanation:** True when this frame is inside a class method or classmethod.

**Returns:** `bool` — Returns `self.class_object is not None`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:311 (CallStack.is_from_method)`
- Test references: `test/krrood_test/test_eql/test_stack.py:52 (test_stack_frame_is_method_true)`, `test/krrood_test/test_eql/test_stack.py:65 (test_stack_frame_is_method_false)`, `test/krrood_test/test_eql/test_stack.py:74 (test_stack_frame_from_frame_info_free_function)`, `test/krrood_test/test_eql/test_stack.py:92 (test_stack_frame_from_frame_info_class_method)`, `test/krrood_test/test_eql/test_stack.py:109 (test_stack_frame_from_frame_info_classmethod)`

#### `StackFrame.scope`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L80-L91`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L80-L91) (12 LOC)

```python
@property
def scope(self) -> dict[str, Any]
```

**Explanation:** Merged `{**globals, **locals}` snapshot (locals win).

Empty if scope was not captured.

**Returns:** `dict[str, Any]` — Returns `merged`.

**Implementation Details:**
- Key calls: `merged.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (50 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 50, tests: 8)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:171 (PositionalFieldsChecker.violations)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:255 (PositionalParametersChecker.violations)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:244 (CausalRelationsOfClass.causal_graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:98 (AbstractMultivariateGaussianLayer.variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:109 (AbstractMultivariateGaussianLayer.number_of_scope_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:129 (AbstractMultivariateGaussianLayer.values_of_scope)` (+44 more)
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:571 (test_every_relation_is_learned_in_the_class_scope_or_the_collection_scope)`, `test/krrood_test/test_eql/test_scope.py:41 (test_stack_frame_scope_not_captured_by_default)`, `test/krrood_test/test_eql/test_scope.py:53 (test_stack_frame_scope_captured_when_requested)`, `test/krrood_test/test_eql/test_scope.py:54 (test_stack_frame_scope_captured_when_requested)`, `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:34 (IpythonShellManager.__init__)` (+3 more)

#### `StackFrame.from_frame_info`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L94-L117`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L94-L117) (24 LOC)

```python
@classmethod
def from_frame_info(cls, *, frame_info: inspect.FrameInfo, capture_scope: bool=False) -> StackFrame
```

**Explanation:** Alternative constructor that eagerly converts a live `inspect.FrameInfo` into a memory-safe `StackFrame` without retaining the underlying Python frame reference. It extracts the first stripped line of `frame_info.code_context` (or `None` when unavailable) and delegates owner-class, callable, module, and optional namespace extraction to `cls._from_frame`. Must be invoked while the frame is still live on the stack so `f_locals` can be read; used by stack diagnostics and cross-package monitoring tools.

**Contract (Docstring):** Eagerly extract all data from a live `FrameInfo` and drop the frame reference.

Must be called while the frame is still on the call stack so that
`f_locals` is populated.

**Parameters:**
- `frame_info`: `inspect.FrameInfo` — The live frame info to extract from.
- `capture_scope`: `bool` = `False` — When True, also snapshot shallow copies of the frame's `f_globals` and `f_locals` so the frame's namespace survives the frame.

**Returns:** `StackFrame`

**Implementation Details:**
- Key calls: `cls._from_frame`, `frame_info.code_context[0].strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:358 (monitoring_target_functions)`
- Test references: `test/krrood_test/test_eql/test_scope.py:38 (test_stack_frame_scope_not_captured_by_default)`, `test/krrood_test/test_eql/test_scope.py:47 (test_stack_frame_scope_captured_when_requested)`, `test/krrood_test/test_eql/test_scope.py:59 (test_stack_frame_scope_is_a_copy_not_live_reference)`, `test/krrood_test/test_eql/test_stack.py:70 (test_stack_frame_from_frame_info_free_function)`, `test/krrood_test/test_eql/test_stack.py:86 (test_stack_frame_from_frame_info_class_method.Inner.capture)` (+2 more)

#### `StackFrame.from_raw_frame`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L120-L146`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L120-L146) (27 LOC)

```python
@classmethod
def from_raw_frame(cls, *, frame: FrameType, capture_scope: bool=False) -> StackFrame
```

**Explanation:** Fast-path alternative constructor that converts a raw Python `FrameType` object directly into a `StackFrame` without invoking `inspect.stack()`. It reads `frame.f_code.co_filename`, `frame.f_lineno`, and `frame.f_code.co_name`, fetches the single source line cheaply via `linecache.getline`, and delegates to `cls._from_frame` (optionally snapshotting shallow copies of `f_globals`/`f_locals` when `capture_scope=True`). Used on the hot path by `CallStack.capture` to minimize allocation and I/O overhead during EQL node construction.

**Contract (Docstring):** Eagerly extract all data from a live frame object and drop the frame reference.

Unlike `from_frame_info` this reads nothing about the surrounding stack:
the source line is fetched cheaply from `linecache` (the file is cached
after the first access). Must be called while *frame* is still live so that
`f_locals` is populated.

**Parameters:**
- `frame`: `FrameType` — The live frame to extract data from.
- `capture_scope`: `bool` = `False` — When True, also snapshot shallow copies of the frame's `f_globals`

**Returns:** `StackFrame` — A self-contained `StackFrame`.

**Implementation Details:**
- Key calls: `cls._from_frame`, `linecache.getline(filename, lineno).strip`, `linecache.getline`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:359 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:249 (CallStack.capture)`
- Test references: `test/krrood_test/test_eql/test_stack.py:387 (test_a_local_named_cls_that_is_no_class_is_no_owner_class)`

#### `StackFrame._from_frame`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L149-L196`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L149-L196) (48 LOC)

```python
@classmethod
def _from_frame(cls, *, frame: FrameType, filename: str, lineno: int, function_name: str, code_snippet: str | None, capture_scope: bool=False) -> StackFrame
```

**Explanation:** Internal factory shared by `from_frame_info` and `from_raw_frame` that extracts metadata from a live `FrameType` and immediately drops the frame reference to avoid reference-cycle memory leaks. It determines `owner_class` from `f_locals['cls']` (if a `type`) or `type(f_locals['self'])`, resolves `function_object` from `f_globals` or `owner_class.__dict__`, and reads `module_name` directly from `f_globals.get('__name__')` rather than expensive `inspect.getmodule`. When `capture_scope` is `True`, it also stores shallow `dict` snapshots of `f_globals` and `f_locals`.

**Contract (Docstring):** Build a `StackFrame` from a live frame and its already-extracted location
data.

Resolves the owning class, the callable object and the dotted module name. The
module name is read directly from `frame.f_globals["__name__"]` rather than
via `inspect.getmodule`, which is orders of magnitude cheaper and
equivalent for normal frames.

**Parameters:**
- `frame`: `FrameType` — The live frame, used only to read `f_locals`/`f_globals`.
- `filename`: `str` — Source file path for the frame.
- `lineno`: `int` — Line number within the source file.
- `function_name`: `str` — Name of the function or method.
- `code_snippet`: `str | None` — One stripped source line, or `None` if unavailable.
- `capture_scope`: `bool` = `False` — When True, also snapshot shallow copies of the frame's `f_globals`

**Returns:** `StackFrame` — The constructed `StackFrame`.

**Implementation Details:**
- Key calls: `cls`, `frame.f_globals.get`, `dict`, `owner_class.__dict__.get`, `type`, `isinstance`, `frame.f_locals.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:360 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:110 (StackFrame.from_frame_info)`, `krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:139 (StackFrame.from_raw_frame)`

### Class `CallStack`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L209-L311`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L209-L311) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 17 test

An ordered sequence of `StackFrame` objects, innermost frame first.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frames` | `list[StackFrame]` | *(required)* | The captured stack frames. |

#### `CallStack.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L219-L220`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L219-L220) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of captured `StackFrame` entries stored in `self.frames`. Enables standard Python length checks and truthiness tests on `CallStack` provenance objects attached to monitored EQL expressions.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallStack.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L222-L223`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L222-L223) (2 LOC)

```python
def __iter__(self)
```

**Explanation:** Returns an iterator over `self.frames` in innermost-first order. Allows explanation, debugging, and monitoring consumers to traverse a `CallStack` directly in `for` loops and comprehensions.

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallStack.capture`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L226-L251`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L226-L251) (26 LOC)

```python
@classmethod
def capture(cls, *, skip: int=0) -> CallStack
```

**Explanation:** Hot-path classmethod used during monitored EQL object creation to capture the current call stack while skipping third-party library frames during the walk. Starting at `sys._getframe(1 + skip)` (returning an empty `CallStack` if `ValueError` indicates the stack is shallower than `1 + skip`), it walks `frame.f_back`, skips any filename classified as external by `_is_external_filename`, and converts retained frames via `StackFrame.from_raw_frame`. Filtering inline avoids reading source lines or resolving metadata for site-packages frames.

**Contract (Docstring):** Capture the current call stack, building `StackFrame` objects only for
frames that are not in installed third-party packages.

This is the fast path used during monitored object creation. Filtering happens
during the walk, so external frames are skipped without reading their source or
resolving their modules; only the retained frames are converted. The result is
therefore already filtered and equivalent to `CallStack(...).filter()` over
the full stack.

**Parameters:**
- `skip`: `int` = `0` — Number of frames to skip starting from the caller of `capture`. Use `skip=0` to start at the immediate caller, `skip=1` to also drop the caller, and so on.

**Returns:** `CallStack` — A new `CallStack` of the retained frames, innermost first.

**Implementation Details:**
- Key calls: `cls`, `_is_external_filename`, `kept.append`, `StackFrame.from_raw_frame`, `sys._getframe`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 8)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:361 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:53 (MonitoredRegistry.__call__.new_post_init)`
- Test references: `test/coraplex_test/conftest.py:125 (pr2_apartment_context)`, `test/coraplex_test/conftest.py:138 (simple_pr2_context)`, `test/coraplex_test/conftest.py:149 (stretch_apartment_context)`, `test/coraplex_test/conftest.py:162 (hsr_apartment_context)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:347 (multiple_robot_apartment_context)` (+3 more)

#### `CallStack.filter`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L253-L268`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L253-L268) (16 LOC)

```python
def filter(self, *, package: str | None=None) -> CallStack
```

**Explanation:** Returns a new `CallStack` retaining only frames that are not external library files according to `_is_external_filename` and, when `package` is specified, whose `filename` contains the `package` substring. Preserves frame ordering without mutating the receiver, supporting post-hoc provenance narrowing in explanations and cross-package profiling.

**Contract (Docstring):** Build a new `CallStack` with external-library frames removed.

**Parameters:**
- `package`: `str | None` = `None` — When provided, keep only frames whose filename contains this string.

**Returns:** `CallStack` — A new `CallStack` containing only the retained frames.

**Implementation Details:**
- Key calls: `CallStack`, `_is_external_filename`, `kept.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 4)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:362 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:215 (_format_stack_trace)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:419 (InferenceExplanation.as_string)`
- Test references: `test/krrood_test/test_eql/test_stack.py:155 (test_call_stack_filter_removes_site_packages)`, `test/krrood_test/test_eql/test_stack.py:165 (test_call_stack_filter_removes_dist_packages)`, `test/krrood_test/test_eql/test_stack.py:174 (test_call_stack_filter_by_package)`, `test/krrood_test/test_eql/test_stack.py:181 (test_call_stack_filter_returns_new_instance)`

#### `CallStack.root_frame_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L270-L285`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L270-L285) (16 LOC)

```python
def root_frame_in(self, *, package: str) -> StackFrame | None
```

**Explanation:** Find the outermost frame (highest in the call hierarchy) whose `module_name`
contains *package*.  This is the entry point into the library from the caller's
perspective.

**Parameters:**
- `package`: `str` — Substring to match against `module_name`.

**Returns:** `StackFrame | None` — The outermost matching `StackFrame`, or `None` if no frame matches.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:500 (InferenceExplanation.root_frame_in)`
- Test references: `test/krrood_test/test_eql/test_stack.py:191 (test_call_stack_root_frame_in_returns_outermost)`, `test/krrood_test/test_eql/test_stack.py:198 (test_call_stack_root_frame_in_no_match)`, `test/krrood_test/test_eql/test_stack.py:206 (test_call_stack_root_frame_in_none_module_name_skipped)`

#### `CallStack.classes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L287-L295`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L287-L295) (9 LOC)

```python
def classes(self) -> list[type]
```

**Explanation:** Distinct class objects appearing in the stack, in order of first occurrence.

**Returns:** `list[type]` — Returns `seen`.

**Implementation Details:**
- Key calls: `seen.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:473 (InferenceExplanation.triggering_classes)`
- Test references: `test/krrood_test/test_eql/test_stack.py:224 (test_call_stack_classes_distinct_ordered)`

#### `CallStack.functions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L297-L305`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L297-L305) (9 LOC)

```python
def functions(self) -> list[Callable]
```

**Explanation:** Distinct function objects appearing in the stack, in order of first occurrence.

**Returns:** `list[Callable]` — Returns `seen`.

**Implementation Details:**
- Key calls: `seen.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:486 (InferenceExplanation.triggering_functions)`
- Test references: `test/krrood_test/test_eql/test_stack.py:240 (test_call_stack_functions_distinct_ordered)`

#### `CallStack.is_from_method`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_stack.py:L307-L311`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_stack.py#L307-L311) (5 LOC)

```python
def is_from_method(self) -> bool
```

**Explanation:** True if any frame in this stack is inside a class method.

**Returns:** `bool` — Returns `any((frame.is_method for frame in self.frames))`.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:461 (InferenceExplanation.is_triggered_from_method)`
- Test references: `test/krrood_test/test_eql/test_stack.py:246 (test_call_stack_is_from_method_true)`, `test/krrood_test/test_eql/test_stack.py:251 (test_call_stack_is_from_method_false)`
