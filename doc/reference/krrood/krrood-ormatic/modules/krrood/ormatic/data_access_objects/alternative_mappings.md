[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.alternative_mappings`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py) (197 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 3 classes, 1 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AlternativeMapping[T]`, the base class for surrogate persistence adapters that serialize domain types whose native structure cannot be directly table-mapped (e.g., third-party classes, functions, exceptions, `SymbolGraph`). Includes built-in mappings `FunctionMapping` (resolving module/class functions by import path and guarding anonymous lambdas with `raise_uncallable_function`) and `ExceptionMapping` (preserving exception type, message, `__cause__`, and `__context__` chains without invoking custom constructors), plus `__init_subclass__` cache invalidation.

> **Module docstring:** Alternative mappings, which store a class through another class.

## Contents

- **Top-Level Functions:** [`raise_uncallable_function`](#raise_uncallable_function)
- **Classes:** [`AlternativeMapping`](#class-alternativemapping) (6 methods), [`FunctionMapping`](#class-functionmapping) (2 methods), [`ExceptionMapping`](#class-exceptionmapping) (2 methods)

## Top-Level Functions

### `raise_uncallable_function`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L97-L98`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L97-L98) (2 LOC)

```python
def raise_uncallable_function(function_mapping: FunctionMapping)
```

**Explanation:** Helper invoked by the placeholder lambda returned from `FunctionMapping.to_domain_object` when deserializing an anonymous `<lambda>` function. Immediately raises `UncallableFunction(function_mapping=function_mapping)` so callers get a clear error instead of silent corruption if they attempt to execute a persisted lambda.

**Parameters:**
- `function_mapping`: `FunctionMapping`

**Implementation Details:**
- Key calls: `UncallableFunction`
- Raises: `UncallableFunction`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:139 (FunctionMapping.to_domain_object)`

## Classes

### Class `AlternativeMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L26-L94`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L26-L94) | **Bases:** `HasGeneric[T]`, `abc.ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 23 test

Base class for alternative mapping implementations.

> **Important:**
    The hash function has to be the object's identity.
    Make sure to decorate subclasses with @dataclass(eq=False).

#### `AlternativeMapping.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L35-L40`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L35-L40) (6 LOC)

```python
def __init_subclass__(cls, **kwargs)
```

**Explanation:** Subclass registration hook invoked whenever a new `AlternativeMapping` subclass is declared. Locally imports and calls `clear_dao_lookup_caches()` (avoiding a circular import with `helper.py`) so previously cached `None` lookups for the newly mapped domain class are immediately invalidated.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `clear_dao_lookup_caches`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:56 (DataAccessObject.__init_subclass__)`

#### `AlternativeMapping.to_dao`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L43-L59`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L43-L59) (17 LOC)

```python
@classmethod
def to_dao(cls, *, source_object: T, state: ToDataAccessObjectState | None=None) -> T
```

**Explanation:** Resolve a source object to a DAO.

**Parameters:**
- `source_object`: `T` — The object to convert.
- `state`: `ToDataAccessObjectState | None` = `None` — The conversion state.

**Returns:** `T` — The converted DAO instance.

**Implementation Details:**
- Key calls: `state.has`, `state.get`, `isinstance`, `cls.from_domain_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:285 (to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:95 (ToDataAccessObjectState.apply_alternative_mapping_if_needed)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:194 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:74 (DatabaseTrialStore.add)`
- Test references: `test/krrood_test/dataset/throwing_trials.py:157 (CourtsInADatabase.add)`

#### `AlternativeMapping.from_domain_object`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L63-L72`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L63-L72) (10 LOC)

```python
@classmethod
@abc.abstractmethod
def from_domain_object(cls, *, obj: T) -> Self
```

**Explanation:** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

**Parameters:**
- `obj`: `T` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.orm.model.StatechartMapping.from_domain_object`, `krrood.ormatic.data_access_objects.alternative_mappings.FunctionMapping.from_domain_object`, `krrood.ormatic.data_access_objects.alternative_mappings.ExceptionMapping.from_domain_object`, `krrood.ormatic.data_access_objects.symbol_graph_mappings.SymbolGraphMapping.from_domain_object`, `krrood.ormatic.data_access_objects.symbol_graph_mappings.WrappedInstanceMapping.from_domain_object`, `semantic_digital_twin.orm.model.WorldMapping.from_domain_object`, `semantic_digital_twin.orm.model.WorldStateMapping.from_domain_object`, `semantic_digital_twin.orm.model.Vector3Mapping.from_domain_object` (+11 more)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:58 (AlternativeMapping.to_dao)`

#### `AlternativeMapping.to_domain_object`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L75-L80`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L75-L80) (6 LOC)

```python
@abc.abstractmethod
def to_domain_object(self) -> T
```

**Explanation:** Create a domain object from this instance.

**Returns:** `T` — The constructed domain object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.orm.model.StatechartMapping.to_domain_object`, `krrood.ormatic.data_access_objects.alternative_mappings.FunctionMapping.to_domain_object`, `krrood.ormatic.data_access_objects.alternative_mappings.ExceptionMapping.to_domain_object`, `krrood.ormatic.data_access_objects.symbol_graph_mappings.SymbolGraphMapping.to_domain_object`, `krrood.ormatic.data_access_objects.symbol_graph_mappings.WrappedInstanceMapping.to_domain_object`, `semantic_digital_twin.orm.model.WorldMapping.to_domain_object`, `semantic_digital_twin.orm.model.WorldStateMapping.to_domain_object`, `semantic_digital_twin.orm.model.Vector3Mapping.to_domain_object` (+11 more)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:279 (FromDataAccessObjectState.resolve_alternative_mapping)`

#### `AlternativeMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L83-L91`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L83-L91) (9 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation:** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

**Returns:** `list[type]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `cramph.orm.model.StatechartMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.WorldMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.AxisAngleMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.DisplacementMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.TwistMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.ScrewAxisMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.RotationMatrixMapping.required_pre_build_classes`, `semantic_digital_twin.orm.model.HomogeneousTransformationMatrixMapping.required_pre_build_classes` (+2 more)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:59 (DeclaredOrder.description)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:65 (DeclaredOrder.suggest_correction)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:85 (HoldingOrder.suggest_correction)`

#### `AlternativeMapping.__hash__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L93-L94`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L93-L94) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Returns `id(self)` so every `AlternativeMapping` instance is hashed strictly by object identity rather than field values. Required by `FromDataAccessObjectState` dictionaries (`_alternative_mappings_being_referenced`, `_converted_alternative_mappings`) while mapping fields are still partially populated; also referenced cross-package.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:94 (WorldMapping)`

### Class `FunctionMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L102-L146`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L102-L146) | **Bases:** `AlternativeMapping[FunctionType]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 6 test

Alternative mapping for functions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `module_name` | `str` | *(required)* | The module name where the function is defined. |
| `function_name` | `str` | *(required)* | The name of the function. |
| `class_name` | `str \| None` | `None` | The name of the class if the function is defined by a class. |

#### `FunctionMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L123-L134`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L123-L134) (12 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Callable) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Callable` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `obj.__qualname__.split`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/krrood_test/test_ormatic/test_interface.py:753 (test_callable_alternative_mapping)`, `test/krrood_test/test_ormatic/test_interface.py:759 (test_callable_alternative_mapping_instance_method)`, `test/krrood_test/test_ormatic/test_interface.py:767 (test_callable_alternative_mapping_class_method)`, `test/krrood_test/test_ormatic/test_interface.py:775 (test_callable_alternative_mapping_static_method)`, `test/krrood_test/test_ormatic/test_interface.py:785 (test_anonymous_function_mapping)`

#### `FunctionMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L136-L146`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L136-L146) (11 LOC)

```python
def to_domain_object(self) -> T
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `T` — The constructed domain object.

**Implementation Details:**
- Key calls: `getattr`, `importlib.import_module`, `raise_uncallable_function`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/krrood_test/test_ormatic/test_interface.py:754 (test_callable_alternative_mapping)`, `test/krrood_test/test_ormatic/test_interface.py:762 (test_callable_alternative_mapping_instance_method)`, `test/krrood_test/test_ormatic/test_interface.py:770 (test_callable_alternative_mapping_class_method)`, `test/krrood_test/test_ormatic/test_interface.py:778 (test_callable_alternative_mapping_static_method)`, `test/krrood_test/test_ormatic/test_interface.py:786 (test_anonymous_function_mapping)`

### Class `ExceptionMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L150-L197`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L150-L197) | **Bases:** `AlternativeMapping[Exception]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 0 test

Alternative mapping for exceptions, which keeps the exceptions they are chained to
as rows of their own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exception_type` | `type[Exception]` | *(required)* | The class of the exception. |
| `message` | `str` | *(required)* | What the exception says: its only argument as text, or its text form if it has any other number of arguments.  A plain exception is rebuilt with it. |
| `raised_from` | `Exception \| None` | `None` | The exception this one was raised from with ``raise ...  from``, if any. |
| `raised_while_handling` | `Exception \| None` | `None` | The exception that was being handled when this one was raised, if any. |

#### `ExceptionMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L182-L188`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L182-L188) (7 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Exception) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Exception` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `type`, `len`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`

#### `ExceptionMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:L190-L197`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py#L190-L197) (8 LOC)

```python
def to_domain_object(self) -> Exception
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Exception` — The constructed domain object.

**Implementation Details:**
- Key calls: `self.exception_type.__new__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
