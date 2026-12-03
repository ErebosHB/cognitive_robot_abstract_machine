[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.call_signature`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py) (125 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides the frozen `CallSignature` dataclass wrapping `inspect.Signature` with memoized construction (`from_callable`), full argument binding with defaults (`bind`), keyword-only name binding (`bind_by_name`, raising `ArgumentsPassableOnlyByPosition` for positional-only/`*args` parameters), and `accepts_keyword()` queries.

> **Module docstring:** The parameters a call passes its arguments to.

## Contents

- **Classes:** [`CallSignature`](#class-callsignature) (6 methods)

## Classes

### Class `CallSignature`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L22-L125`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L22-L125) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 12 prod, 17 test

The parameters a call to one callee passes its arguments to, as its caller writes
them: a class is called without `self`, a method read from its class with it.

>>> CallSignature.from_callable(callee=divmod).accepts_keyword(keyword="x")
False

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameters` | `inspect.Signature` | *(required)* | The parameters of the callee, in the order a call fills them. |

#### `CallSignature.from_callable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L37-L45`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L37-L45) (9 LOC)

```python
@classmethod
def from_callable(cls, *, callee: Callable[..., Any]) -> CallSignature
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `callee`: `Callable[..., Any]` — The function, method or class that is called.

**Returns:** `CallSignature` — The signature of *callee*, read once for each callee that can be hashed.

**Implementation Details:**
- Key calls: `cls._from_hashable_callable_`, `is_hashable`, `cls`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 16)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:127 (HasFactoryAndKwargs._is_factory_parameter_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:472 (CanBehaveLikeAVariable._get_mapped_variable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:365 (CallTerm.normalized_arguments)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:410 (BoundValueTerm.live_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:77 (symbolic_function)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:241 (SymbolicCallable.__new__)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_call_signature.py:53 (test_a_callee_has_one_signature)`, `test/krrood_test/test_class_diagram/test_call_signature.py:59 (test_a_callee_that_cannot_be_hashed_has_a_signature)`, `test/krrood_test/test_class_diagram/test_call_signature.py:70 (test_a_call_binds_the_same_however_its_arguments_are_passed)`, `test/krrood_test/test_class_diagram/test_call_signature.py:78 (test_a_default_that_was_left_out_binds_as_if_it_was_passed)`, `test/krrood_test/test_class_diagram/test_call_signature.py:87 (test_arguments_that_fit_no_parameter_are_refused)` (+11 more)

#### `CallSignature._from_hashable_callable_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L49-L54`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L49-L54) (6 LOC)

```python
@classmethod
@memoize
def _from_hashable_callable_(cls, *, callee: Callable[..., Any]) -> CallSignature
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `callee`: `Callable[..., Any]` — A callee that can be hashed.

**Returns:** `CallSignature` — The signature of *callee*.

**Implementation Details:**
- Key calls: `cls`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:45 (CallSignature.from_callable)`

#### `CallSignature.kinds_passed_by_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L57-L63`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L57-L63) (7 LOC)

```python
@classproperty
def kinds_passed_by_name(cls) -> frozenset[inspect._ParameterKind]
```

**Explanation:** Class-level property returning `frozenset({inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY})`.

**Returns:** `frozenset[inspect._ParameterKind]` — The kinds of parameter that take one argument, by its name.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:97 (CallSignature.bind_by_name)`, `krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:122 (CallSignature.accepts_keyword)`

#### `CallSignature.bind`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L65-L78`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L65-L78) (14 LOC)

```python
def bind(self, *, arguments: CallArguments) -> CallArguments
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `CallArguments` — The arguments a caller passes to the callee.

**Returns:** `CallArguments` — The arguments the callee receives, the same however they were passed and including the defaults that were left out.

**Implementation Details:**
- Key calls: `CallArguments`, `bound_arguments.apply_defaults`, `self.parameters.bind`
- Raises: `TypeError` (If the arguments do not fit the parameters.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:472 (CanBehaveLikeAVariable._get_mapped_variable_)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:365 (CallTerm.normalized_arguments)`
- Test references: `test/krrood_test/test_class_diagram/test_call_signature.py:74 (test_a_call_binds_the_same_however_its_arguments_are_passed)`, `test/krrood_test/test_class_diagram/test_call_signature.py:72 (test_a_call_binds_the_same_however_its_arguments_are_passed)`, `test/krrood_test/test_class_diagram/test_call_signature.py:80 (test_a_default_that_was_left_out_binds_as_if_it_was_passed)`, `test/krrood_test/test_class_diagram/test_call_signature.py:87 (test_arguments_that_fit_no_parameter_are_refused)`, `test/krrood_test/test_class_diagram/test_call_signature.py:132 (test_a_method_read_from_its_class_can_take_self_by_name)`

#### `CallSignature.bind_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L80-L110`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L80-L110) (31 LOC)

```python
def bind_by_name(self, *, arguments: CallArguments) -> dict[str, Any]
```

**Explanation:** Binds `arguments` against `self.parameters` without injecting unset defaults and returns a flat `{param_name: value}` dict (unpacking `**kwargs` parameters into top-level keys) so the callee can be re-invoked purely with keyword arguments. Raises `ArgumentsPassableOnlyByPosition` if any bound argument targets a positional-only (`/`), or `*args` parameter.

**Parameters:**
- `arguments`: `CallArguments` — The arguments a caller passes to the callee.

**Returns:** `dict[str, Any]` — Each argument that was passed, by the name it is passed by, so calling the callee with these alone makes the same call. Defaults that were left out are not included.

**Implementation Details:**
- Key calls: `passed.items`, `keyword_arguments.update`, `ArgumentsPassableOnlyByPosition`, `tuple`, `kinds.items`, `passed.keys`, `self.parameters.bind`
- Raises: `ArgumentsPassableOnlyByPosition` (If an argument goes to a parameter that takes it only by position.); `TypeError` (If the arguments do not fit the parameters.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:410 (BoundValueTerm.live_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:81 (symbolic_function.wrapper)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:241 (SymbolicCallable.__new__)`
- Test references: `test/krrood_test/test_class_diagram/test_call_signature.py:61 (test_a_callee_that_cannot_be_hashed_has_a_signature)`, `test/krrood_test/test_class_diagram/test_call_signature.py:96 (test_each_passed_argument_is_named_by_the_parameter_that_receives_it)`, `test/krrood_test/test_class_diagram/test_call_signature.py:104 (test_the_arguments_passed_by_name_make_the_same_call)`, `test/krrood_test/test_class_diagram/test_call_signature.py:112 (test_a_class_is_called_without_self)`, `test/krrood_test/test_class_diagram/test_call_signature.py:122 (test_a_method_read_from_its_class_is_called_with_self)` (+2 more)

#### `CallSignature.accepts_keyword`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:L112-L125`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py#L112-L125) (14 LOC)

```python
def accepts_keyword(self, *, keyword: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keyword`: `str` — The name of a keyword argument.

**Returns:** `bool` — Whether the callee takes *keyword*, as a parameter of that name or through arbitrary keywords (a `**kwargs` parameter).

**Implementation Details:**
- Key calls: `any`, `self.parameters.parameters.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:127 (HasFactoryAndKwargs._is_factory_parameter_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:713 (Match._is_pattern_keyword_kept_out_of_construction_)`
- Test references: `test/krrood_test/test_class_diagram/test_call_signature.py:161 (test_a_parameter_accepts_its_name_as_a_keyword)`, `test/krrood_test/test_class_diagram/test_call_signature.py:165 (test_a_name_no_parameter_has_is_not_accepted)`, `test/krrood_test/test_class_diagram/test_call_signature.py:171 (test_arbitrary_keywords_accept_any_name)`, `test/krrood_test/test_class_diagram/test_call_signature.py:177 (test_a_parameter_passable_only_by_position_does_not_accept_its_name)`
