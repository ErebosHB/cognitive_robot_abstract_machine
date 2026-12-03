[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.factory_and_kwargs`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py) (156 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines the generic `HasFactoryAndKwargs[T]` dataclass mixin representing deferred recursive object construction via `_factory_` and `_kwargs_` (underscore-wrapped to preserve public attribute namespaces for symbolic delegation in EQL/plan builders). Validates keyword arguments against `CallSignature.from_callable(self._factory_)` (raising `KeywordNamesNoFactoryParameter` for unknown keys unless excluded by `_is_kept_out_of_construction_`), recursively constructs nested `HasFactoryAndKwargs` values inside scalars and `CollectionKind.ELEMENT_SEQUENCE` containers, and supports type inference via `_type_built_by_()`.

## Contents

- **Classes:** [`HasFactoryAndKwargs`](#class-hasfactoryandkwargs) (8 methods)

## Classes

### Class `HasFactoryAndKwargs`

**Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L24-L156`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L24-L156) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 6 test

Mixin containing a hierarchy of factories and their keyword arguments.

The attributes are underscore-wrapped because hosts of this mixin may hand their
public attribute namespace to the constructed type (symbolic attribute delegation).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_factory_` | `Callable[..., T]` | *(required)* | The factory function to construct `T` with the keyword arguments. |
| `_kwargs_` | `dict[str, Any]` | `field(default_factory=dict, kw_only=True)` | The keyword arguments to pass to the factory. |

#### `HasFactoryAndKwargs.construct_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L42-L63`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L42-L63) (22 LOC)

```python
def construct_instance(self) -> T
```

**Explanation:** Construct a python object from the CallableAndKwargs instance.

> **Note:** This method may work with ellipsis, but it's not guaranteed to work with all types.

**Returns:** `T` — The constructed object.

**Implementation Details:**
- Key calls: `self._factory_`, `self._factory_keyword_arguments_.items`, `isinstance`, `type(value)`, `type`, `self._recurse_construct_instance_and_get_value`
- Raises: `KeywordNamesNoFactoryParameter` (If a keyword argument names no parameter of `_factory_` and is not kept out of construction.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 15)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:577 (RelationalGrounding.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:521 (RelationalProbabilisticCircuit.query_shape)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2420 (test_underspecification_of_vector)`, `test/krrood_spatial_math_test/test_spatial_types.py:2429 (test_underspecification_of_transformation)`, `test/krrood_test/test_patterns/test_factory_and_kwargs.py:31 (test_keyword_naming_no_parameter_is_refused)`, `test/krrood_test/test_patterns/test_factory_and_kwargs.py:45 (test_keyword_naming_no_parameter_is_refused_as_a_call_with_an_unexpected_keyword)`, `test/krrood_test/test_patterns/test_factory_and_kwargs.py:52 (test_factory_accepting_arbitrary_keywords_receives_every_keyword)` (+10 more)

#### `HasFactoryAndKwargs._factory_keyword_arguments_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L66-L87`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L66-L87) (22 LOC)

```python
@property
def _factory_keyword_arguments_(self) -> dict[str, Any]
```

**Explanation:** The keyword arguments that are passed to `_factory_`.

A keyword argument that names no parameter of `_factory_` is refused,
unless `_factory_` accepts arbitrary keywords (a `**kwargs` parameter)
or `_is_kept_out_of_construction_` says the keyword means something other
than a constructor argument, in which case it is left out.

**Returns:** `dict[str, Any]` — Returns `factory_keyword_arguments`.

**Implementation Details:**
- Key calls: `self._kwargs_.items`, `self._is_kept_out_of_construction_`, `type`, `self._is_factory_parameter_`, `KeywordNamesNoFactoryParameter`
- Raises: `KeywordNamesNoFactoryParameter` (If a keyword argument names no parameter of `_factory_` and is not kept out of construction.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:53 (HasFactoryAndKwargs.construct_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:593 (Match._construct_instance_from_bindings_)`

#### `HasFactoryAndKwargs._type_built_by_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L90-L111`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L90-L111) (22 LOC)

```python
@staticmethod
def _type_built_by_(*, factory: Callable[..., Any]) -> type | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `factory`: `Callable[..., Any]` — A class, function or method.

**Returns:** `type | None` — The class itself; otherwise the class its return annotation names, the class a method annotated with `typing.Self` is bound to, the origin of a parameterized generic it names (`list` for `list[int]`), or `object` for `typing.Any`. `None` when it has no return annotation or the annotation names no class.

**Implementation Details:**
- Key calls: `isclass`, `get_origin`, `ismethod`, `type`, `get_type_hints_of_object(factory).get`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:471 (InstantiatedVariable.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:361 (SymbolicFunction._bound_value_type_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:301 (Match.__post_init__)`

#### `HasFactoryAndKwargs._stated_values_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L113-L119`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L113-L119) (7 LOC)

```python
def _stated_values_(self, *, keyword: str) -> Iterator[Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keyword`: `str` — A keyword argument.

**Returns:** `Iterator[Any]` — The value given for that keyword, or nothing when none was given.

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:829 (Attribute._apply_mapping_on_external_value_)`
- Test references: `test/krrood_test/test_eql/test_core/test_instantiated_variable_type_and_factory.py:51 (test_inferred_variable_is_a_factory_with_keyword_arguments)`

#### `HasFactoryAndKwargs._is_factory_parameter_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L121-L129`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L121-L129) (9 LOC)

```python
def _is_factory_parameter_(self, *, keyword: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keyword`: `str` — A keyword argument.

**Returns:** `bool` — Whether `_factory_` takes that keyword, as a parameter of that name or through arbitrary keywords (a `**kwargs` parameter).

**Implementation Details:**
- Key calls: `CallSignature.from_callable(callee=self._factory_).accepts_keyword`, `CallSignature.from_callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:82 (HasFactoryAndKwargs._factory_keyword_arguments_)`

#### `HasFactoryAndKwargs._is_kept_out_of_construction_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L131-L139`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L131-L139) (9 LOC)

```python
def _is_kept_out_of_construction_(self, *, keyword: str, value_type: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keyword`: `str` — A keyword argument.
- `value_type`: `type` — The type of the value given for that keyword.

**Returns:** `bool` — Whether that keyword names no parameter of `_factory_` and means something other than a constructor argument, so it is left out of construction rather than refused.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._is_kept_out_of_construction_`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:80 (HasFactoryAndKwargs._factory_keyword_arguments_)`

#### `HasFactoryAndKwargs._recurse_construct_instance_and_get_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L141-L150`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L141-L150) (10 LOC)

```python
def _recurse_construct_instance_and_get_value(self, *, value: Any)
```

**Explanation:** Recursively construct an instance and return it.

**Parameters:**
- `value`: `Any` — The value to construct.

**Returns:** The constructed instance.

**Implementation Details:**
- Key calls: `isinstance`, `value.construct_instance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:61 (HasFactoryAndKwargs.construct_instance)`, `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:56 (HasFactoryAndKwargs.construct_instance)`

#### `HasFactoryAndKwargs.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:L152-L156`](../../../../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py#L152-L156) (5 LOC)

```python
def __deepcopy__(self, memo)
```

**Explanation:** Creates a deep copy of a `HasFactoryAndKwargs` instance by invoking `self.__class__` with the same `_factory_` callable reference and a new `_kwargs_` dictionary whose values are recursively deep-copied via `deepcopy(value)`. Preserves the factory reference intact while isolating mutable keyword argument structures and nested `HasFactoryAndKwargs` trees.

**Parameters:**
- `memo`

**Implementation Details:**
- Key calls: `self.__class__`, `deepcopy`, `self._kwargs_.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
