[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.utils`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py) (595 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 3 classes, 19 top-level functions, 20 total functions/methods (19 active, 0 test-only, 1 unreferenced)

## Overview

Type-hint and module inspection toolkit backing `ClassDiagram` and downstream tools (`classes_of_module`, `classes_of_package`, `get_type_hints_of_object`, `resolve_name_in_hierarchy`, `get_object_by_name_from_another_object_in_same_module`, `resolve_type`, `common_base_class`, `behaves_like_a_built_in_type`, `ModulesThatFinishedInitializing`). Resolves `TYPE_CHECKING` forward references using mtime-cached and import-generation-aware `DeferredImportScope`s.

> **Module docstring:** Resolution of the type hints of a class from the source files it is defined in.

## Contents

- **Top-Level Functions:** [`classes_of_module`](#classes_of_module), [`classes_of_package`](#classes_of_package), [`class_implements_own_method`](#class_implements_own_method), [`_underlying_function`](#_underlying_function), [`behaves_like_a_built_in_type`](#behaves_like_a_built_in_type), [`common_base_class`](#common_base_class), [`is_builtin_class`](#is_builtin_class), [`is_union_annotation`](#is_union_annotation), [`is_external_module`](#is_external_module), [`resolve_name_in_hierarchy`](#resolve_name_in_hierarchy), [`loaded_package_modules`](#loaded_package_modules), [`get_and_resolve_generic_type_hints_of_object_using_substitutions`](#get_and_resolve_generic_type_hints_of_object_using_substitutions), [`resolve_type`](#resolve_type), [`get_type_hints_of_object`](#get_type_hints_of_object), [`_scope_from_imports_by_mtime`](#_scope_from_imports_by_mtime), [`_cached_scope_from_imports`](#_cached_scope_from_imports), [`_fallback_scope_for_import_generation`](#_fallback_scope_for_import_generation), [`get_object_by_name_from_another_object_in_same_module`](#get_object_by_name_from_another_object_in_same_module), [`get_class_unique_name`](#get_class_unique_name)
- **Classes:** [`GeneratedModuleName`](#class-generatedmodulename) (0 methods), [`TypeHintResolutionResult`](#class-typehintresolutionresult) (0 methods), [`ModulesThatFinishedInitializing`](#class-modulesthatfinishedinitializing) (1 methods)

## Top-Level Functions

### `classes_of_module`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L49-L60`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L49-L60) (12 LOC)

```python
def classes_of_module(module) -> list[type]
```

**Explanation:** Get all classes of a given module.

**Parameters:**
- `module` — The module to inspect.

**Returns:** `list[type]` — All classes of the given module.

**Implementation Details:**
- Key calls: `inspect.getmembers`, `inspect.isclass`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:86 (classes_of_package)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:104 (classes_of_package)`
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:21 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:76 (test_underspecified_classes)`, `test/krrood_test/test_patterns/test_role.py:289 (test_role_taker_associations)`, `test/krrood_test/test_patterns/test_role.py:394 (test_wrapped_class_exposes_factory_methods)`, `test/krrood_test/test_utils/test_package_iteration.py:38 (test_classes_of_package_with_plain_module)`

### `classes_of_package`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L75-L112`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L75-L112) (38 LOC)

```python
def classes_of_package(package: types.ModuleType, recursive: bool=True) -> list[type]
```

**Explanation:** Walks `package` (and subpackages via `pkgutil.walk_packages` when `recursive=True`), skipping generated modules named in `GeneratedModuleName` (such as `ormatic_interface`) and logging warnings on unimportable modules, and collects all classes defined natively inside each module via `classes_of_module`. Used cross-package by ORM and documentation generators.

**Contract (Docstring):** Get all classes that are defined in a given python package.

This does not include classes that are imported from other packages, nor those of
the modules a `GeneratedModuleName` names, which are left unimported.

**Parameters:**
- `package`: `types.ModuleType` — The package to inspect.
- `recursive`: `bool` = `True` — Whether to include classes from sub-packages.

**Returns:** `list[type]` — All classes of the given package.

**Implementation Details:**
- Key calls: `pkgutil.walk_packages`, `modname.count`, `package.__name__.count`, `modname.rpartition`, `tuple`, `importlib.import_module`, `logging.warning`, `result.extend`, `classes_of_module`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/scripts/generate_orm.py:24 (<module>)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:117 (VerbalizationResultsOfPackage.discovered_callables)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:608 (ORMatic.from_package)`
- Test references: `test/coraplex_test/test_framework_node_owners.py:37 (test_every_node_class_of_a_framework_names_it)`, `test/krrood_test/test_utils/test_package_iteration.py:26 (test_classes_of_package)`, `test/krrood_test/test_utils/test_package_iteration.py:37 (test_classes_of_package_with_plain_module)`, `test/krrood_test/test_utils/test_package_iteration.py:63 (test_classes_of_package_leaves_a_generated_orm_interface_unimported)`

### `class_implements_own_method`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L115-L137`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L115-L137) (23 LOC)

```python
def class_implements_own_method(candidate: Callable, inherited: Callable) -> bool
```

**Explanation:** Whether a resolved method belongs to a different implementation than the one it
would otherwise inherit.

Both arguments are ordinary attribute lookups on a class (e.g.
`Subclass.method_name` and `BaseClass.method_name`), so a plain method, a
`classmethod`, or a `staticmethod` all compare correctly. Accessing a
`classmethod` produces a new bound-method object on every lookup, bound to
whichever class did the accessing, so comparing those directly would report every
class as overriding, even one that never touched the method; unwrapping to
`__func__` first compares the underlying function instead, which is the same
object for every class that inherits it unchanged. A plain method or
`staticmethod` access is already the bare function, so no unwrapping is needed
there.

**Parameters:**
- `candidate`: `Callable` — The method as resolved via attribute access on the candidate class.
- `inherited`: `Callable` — The same-named method as resolved via attribute access on the base class whose implementation counts as not overridden.

**Returns:** `bool` — True when *candidate* is a different underlying function than *inherited*.

**Implementation Details:**
- Key calls: `_underlying_function`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:130 (VerbalizationResultsOfPackage.has_fragment)`
- Test references: `test/krrood_test/test_class_diagram/test_class_implements_own_method.py:47 (test_reports_overridden_plain_method)`, `test/krrood_test/test_class_diagram/test_class_implements_own_method.py:53 (test_reports_overridden_classmethod)`, `test/krrood_test/test_class_diagram/test_class_implements_own_method.py:59 (test_reports_overridden_staticmethod)`, `test/krrood_test/test_class_diagram/test_class_implements_own_method.py:65 (test_reports_inherited_plain_method_as_not_overridden)`, `test/krrood_test/test_class_diagram/test_class_implements_own_method.py:71 (test_reports_inherited_classmethod_as_not_overridden)` (+2 more)

### `_underlying_function`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L140-L149`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L140-L149) (10 LOC)

```python
def _underlying_function(method: Callable) -> Callable
```

**Explanation:** The plain function a resolved method wraps.

**Parameters:**
- `method`: `Callable` — A method as resolved via attribute access on a class.

**Returns:** `Callable` — `method.__func__` when *method* is a bound method (a `classmethod` accessed via its class), otherwise *method* itself (a plain function or `staticmethod` access is already bare).

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:137 (class_implements_own_method)`

### `behaves_like_a_built_in_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L152-L165`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L152-L165) (14 LOC)

```python
def behaves_like_a_built_in_type(clazz: type) -> bool
```

**Explanation:** Return whether *clazz* should be treated as a built-in for class-diagram purposes.

**Parameters:**
- `clazz`: `type` — The class to check.

**Returns:** `bool` — True for built-in types, `uuid.UUID`, and enums.

**Implementation Details:**
- Key calls: `is_builtin_type`, `inspect.isclass`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:334 (WrappedField.is_collection_of_builtins)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:349 (JSONValueRule.applies)`

### `common_base_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L168-L187`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L168-L187) (20 LOC)

```python
def common_base_class(types: list[type]) -> type | None
```

**Explanation:** Return the lowest common ancestor of *types*, or `None` if the only common
ancestor is `object`.

Non-class entries (e.g. unresolved forward references) are silently skipped.  If no
classes remain after filtering, `None` is returned.

**Parameters:**
- `types`: `list[type]`

**Returns:** `type | None`

**Implementation Details:**
- Key calls: `set`, `len`, `inspect.isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:63 (CollectionKind.declared_element_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:383 (WrappedField.contained_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:376 (WrappedField.contained_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:460 (WrappedField._unresolved_type_endpoint)`, `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:386 (CollectionShape._common_type)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:449 (RelationalProbabilisticCircuit._class_of)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:216 (test_common_base_class)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:217 (test_common_base_class)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:218 (test_common_base_class)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:219 (test_common_base_class)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:221 (test_common_base_class)` (+2 more)

### `is_builtin_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L190-L195`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L190-L195) (6 LOC)

```python
def is_builtin_class(clazz: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type` — The class to check.

**Returns:** `bool` — Whether *clazz* is defined in the `builtins` module.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:261 (resolve_name_in_hierarchy)`

### `is_union_annotation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L198-L204`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L198-L204) (7 LOC)

```python
def is_union_annotation(annotation: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — A type annotation to inspect.

**Returns:** `bool` — Whether `annotation` is a `typing.Union[...]` or a `X | Y` union.

**Implementation Details:**
- Key calls: `getattr`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:249 (WrappedField._union_members_)`

### `is_external_module`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L207-L238`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L207-L238) (32 LOC)

```python
def is_external_module(module) -> bool
```

**Explanation:** Determines whether `module` should be skipped when scanning source files for forward-reference imports: treats `None`, `builtins`/`typing`/`typing_extensions`, extension modules lacking `__file__`, and `/usr/lib/python*` stdlib modules as external, while deliberately allowing installed `site-packages` project modules to be searched.

**Contract (Docstring):** Check if a module is external to the project, i.e. one whose source is not searched
when resolving a project class's forward references.

Only the standard library and builtins are treated as external. A module installed
under `site-packages`/`dist-packages` is *not* external: a pip-installed project
package lives there, and excluding it would leave every installed project class
unable to resolve its own `TYPE_CHECKING` forward references
(`resolve_name_in_hierarchy` searches each base's module source). A genuinely
third-party `site-packages` module simply will not contain the project name being
resolved, so searching it is harmless.

**Parameters:**
- `module` — The module to check.

**Returns:** `bool` — True if the module is external, False otherwise.

**Implementation Details:**
- Key calls: `file_path.startswith`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:261 (resolve_name_in_hierarchy)`
- Test references: `test/krrood_test/test_utils/test_type_resolution_hierarchy.py:191 (test_hierarchy_resolution_stops_at_external_modules)`, `test/krrood_test/test_utils/test_type_resolution_hierarchy.py:192 (test_hierarchy_resolution_stops_at_external_modules)`, `test/krrood_test/test_utils/test_type_resolution_hierarchy.py:193 (test_hierarchy_resolution_stops_at_external_modules)`, `test/krrood_test/test_utils/test_type_resolution_hierarchy.py:198 (test_hierarchy_resolution_stops_at_external_modules)`, `test/krrood_test/test_utils/test_type_resolution_hierarchy.py:203 (test_hierarchy_resolution_stops_at_external_modules)`

### `resolve_name_in_hierarchy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L241-L283`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L241-L283) (43 LOC)

```python
def resolve_name_in_hierarchy(name: str, start_object: Any, *, wrapped_class: WrappedClass | None=None) -> Any
```

**Explanation:** Resolves a string type `name` starting from `start_object`: for non-classes delegates directly to `get_object_by_name_from_another_object_in_same_module`; for classes walks `start_object.__mro__` skipping builtins and external modules, falls back to `wrapped_class.resolve_name_in_annotated_modules(name=name)` for module-qualified recursive aliases, and raises `CouldNotResolveType` if every lookup fails.

**Contract (Docstring):** Resolve a name by searching through the hierarchy of the start_object.

**Parameters:**
- `name`: `str` — The name to resolve.
- `start_object`: `Any` — The object to start searching from.
- `wrapped_class`: `WrappedClass | None` = `None` — The class diagram node of the object, whose `krrood.class_diagrams.class_diagram.WrappedClass.resolve_name_in_annotated_modules` is asked once the hierarchy does not bind the name.

**Returns:** `Any` — The resolved object.

**Implementation Details:**
- Key calls: `CouldNotResolveType`, `inspect.getsourcefile`, `wrapped_class.resolve_name_in_annotated_modules`, `inspect.getmodule`, `is_builtin_class`, `is_external_module`, `get_object_by_name_from_another_object_in_same_module`, `inspect.isclass`
- Raises: `CouldNotResolveType` (If the name cannot be resolved.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:429 (get_type_hints_of_object)`

### `loaded_package_modules`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L286-L297`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L286-L297) (12 LOC)

```python
def loaded_package_modules(*, package: types.ModuleType) -> list[types.ModuleType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `package`: `types.ModuleType` — The module to start from.

**Returns:** `list[types.ModuleType]` — The module and every module inside it that is loaded.

**Implementation Details:**
- Key calls: `list`, `sys.modules.items`, `module_name.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:474 (WrappedClass.resolve_name_in_annotated_modules)`

### `get_and_resolve_generic_type_hints_of_object_using_substitutions`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L326-L339`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L326-L339) (14 LOC)

```python
def get_and_resolve_generic_type_hints_of_object_using_substitutions(object_: Any, substitution: dict[TypeVar, type]) -> dict[str, TypeHintResolutionResult]
```

**Explanation:** Resolve generic type hints of an object using a substitution dictionary.

**Parameters:**
- `object_`: `Any` — The object to resolve generic type hints of.
- `substitution`: `dict[TypeVar, type]` — The substitution dictionary to use for resolving generic type hints.

**Returns:** `dict[str, TypeHintResolutionResult]` — A dictionary mapping type variable names to TypeHintResolutionResult objects.

**Implementation Details:**
- Key calls: `resolve_type`, `type_hints.items`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:116 (SubClassSafeGeneric._narrow_fields_to_bound_types)`

### `resolve_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L342-L395`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L342-L395) (54 LOC)

```python
def resolve_type(type_to_resolve: Any, substitution: dict[TypeVar, Any]) -> TypeHintResolutionResult
```

**Explanation:** Substitutes `TypeVar` and `TypeVarTuple` parameters within `type_to_resolve` using `substitution`, returning a `TypeHintResolutionResult(resolved_type, resolved, type_hint)`. Handles direct type variables as well as subscriptable generic aliases with `__parameters__`, unpacking tuple values for `TypeVarTuple` before re-indexing `type_to_resolve[subscript_parameter]`.

**Contract (Docstring):** Resolve type variables in a type.

**Parameters:**
- `type_to_resolve`: `Any` — The type to resolve.
- `substitution`: `dict[TypeVar, Any]` — Mapping of TypeVars to other types that will substitute the TypeVars.

**Returns:** `TypeHintResolutionResult` — A TypeHintResolutionResult object containing the resolved type and a boolean indicating whether any substitutions were made.

**Implementation Details:**
- Key calls: `TypeHintResolutionResult`, `len`, `tuple`, `new_parameters.append`, `isinstance`, `new_parameters.extend`, `hasattr`, `getattr`, `ensure_hashable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1437 (make_specialized_dataclass)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:339 (get_and_resolve_generic_type_hints_of_object_using_substitutions)`
- Test references: `test/krrood_test/test_class_diagram/test_generic_type.py:17 (test_generic_type_resolution_simple)`, `test/krrood_test/test_class_diagram/test_generic_type.py:25 (test_generic_type_resolution_nested_single)`, `test/krrood_test/test_class_diagram/test_generic_type.py:34 (test_generic_type_resolution_nested_double)`, `test/krrood_test/test_class_diagram/test_generic_type.py:43 (test_multiple_generic_type_resolution_nested)`, `test/krrood_test/test_class_diagram/test_generic_type.py:52 (test_generic_type_resolution_with_optional_generic_type)` (+5 more)

### `get_type_hints_of_object`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L399-L443`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L399-L443) (45 LOC)

```python
@lru_cache
def get_type_hints_of_object(object_: Any, namespace: tuple[tuple[str, Any], ...]=(), *, wrapped_class: WrappedClass | None=None) -> dict[str, Any]
```

**Explanation:** Memoized (`@lru_cache`) drop-in enhancement over `typing_extensions.get_type_hints(..., include_extras=True)` that iteratively catches `NameError`, resolves missing `TYPE_CHECKING` or cross-module forward references via `resolve_name_in_hierarchy`, populates `local_namespace`, and retries until all annotations resolve (wrapping `TypeError` into `CouldNotResolveType`). Widely used across `krrood` and `experiments`.

**Contract (Docstring):** Get the type hints of an object.

This is a workaround for the fact that get_type_hints() does not work with objects
that are not defined in the same module or are imported through TYPE_CHECKING.

**Parameters:**
- `object_`: `Any` — The object to get the type hints of.
- `namespace`: `tuple[tuple[str, Any], ...]` = `()` — A starting namespace to use for resolving type hints.
- `wrapped_class`: `WrappedClass | None` = `None` — The class diagram node of the object, passed on to `resolve_name_in_hierarchy`.

**Returns:** `dict[str, Any]` — The type hints of the object as a dictionary.

**Implementation Details:**
- Key calls: `typing_extensions.get_type_hints`, `resolve_name_in_hierarchy`, `logger.warning`, `CouldNotResolveType`, `repr`, `dict`
- Raises: `CouldNotResolveType` (If a type hint cannot be resolved.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 12, dynamic: 0, tests: 16)
- Cross-package callers: `experiments/src/experiments/experiment_definitions.py:201 (ExperimentResult.recursive_fields)`, `experiments/src/experiments/experiment_definitions.py:226 (ExperimentResult.get_column_values)`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:88 (FunctionMetaData.from_function)`, `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:148 (get_types_to_import_from_function_type_hints)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1430 (make_specialized_dataclass)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:338 (get_and_resolve_generic_type_hints_of_object_using_substitutions)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:140 (WrappedField.resolved_type)`, `krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py:101 (HasFactoryAndKwargs._type_built_by_)` (+6 more)
- Test references: `test/coraplex_test/test_designator/test_parameter_mixins.py:341 (test_parameters_inherited_from_node_mixins_resolve_to_their_types)`, `test/coraplex_test/test_designator/test_parameter_mixins.py:344 (test_parameters_inherited_from_node_mixins_resolve_to_their_types)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:50 (test_type_resolution_recovers_when_scope_cache_poisoned_during_partial_init)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:51 (test_type_resolution_recovers_when_scope_cache_poisoned_during_partial_init)`, `test/krrood_test/test_class_diagram/test_type_resolution_with_unimportable_import.py:35 (test_annotation_resolves_from_a_base_when_the_subclass_module_import_is_missing)` (+11 more)

### `_scope_from_imports_by_mtime`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L447-L461`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L447-L461) (15 LOC)

```python
@lru_cache(maxsize=None)
def _scope_from_imports_by_mtime(source_path: str, mtime: float) -> DeferredImportScope
```

**Explanation:** Import scope for *source_path*, cached per `(source_path, mtime)`.

See `_cached_scope_from_imports`; the *mtime* component of the key is what
makes the cache self-invalidate when the file changes on disk.

**Parameters:**
- `source_path`: `str` — Path to the source file whose import scope is built.
- `mtime`: `float` — Last-modification time of *source_path*, used only as part of the cache key.

**Returns:** `DeferredImportScope` — The import scope dictionary for *source_path*.

**Implementation Details:**
- Key calls: `get_scope_from_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:481 (_cached_scope_from_imports)`
- Test references: `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:35 (test_type_resolution_recovers_when_scope_cache_poisoned_during_partial_init)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:75 (test_recovered_scope_is_healed_and_not_rebuilt_on_every_lookup)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:126 (test_recovering_one_poisoned_name_heals_other_poisoned_names_in_same_scope)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:179 (test_fallback_recompute_is_shared_across_lookups_within_the_same_import_generation)`

### `_cached_scope_from_imports`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L464-L481`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L464-L481) (18 LOC)

```python
def _cached_scope_from_imports(source_path: str) -> DeferredImportScope
```

**Explanation:** Return the import scope of *source_path*, cached per `(path, mtime)`.

The returned scope is shared between callers and must be treated as read-only. The
cache is not applied to `krrood.source_analysis.import_scope.get_scope_from_imports`
itself, because ripple-down-rules code generation re-reads regenerated files.

**Parameters:**
- `source_path`: `str` — Path to the source file whose import scope is needed.

**Returns:** `DeferredImportScope` — The import scope dictionary for *source_path*.

**Implementation Details:**
- Key calls: `_scope_from_imports_by_mtime`, `os.path.getmtime`, `get_scope_from_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:558 (get_object_by_name_from_another_object_in_same_module)`
- Test references: `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:40 (test_type_resolution_recovers_when_scope_cache_poisoned_during_partial_init)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:80 (test_recovered_scope_is_healed_and_not_rebuilt_on_every_lookup)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:133 (test_recovering_one_poisoned_name_heals_other_poisoned_names_in_same_scope)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:153 (test_recovering_one_poisoned_name_heals_other_poisoned_names_in_same_scope)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:184 (test_fallback_recompute_is_shared_across_lookups_within_the_same_import_generation)`

### `_fallback_scope_for_import_generation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L514-L530`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L514-L530) (17 LOC)

```python
@lru_cache(maxsize=None)
def _fallback_scope_for_import_generation(source_path: str, generation: int) -> DeferredImportScope
```

**Explanation:** Recompute *source_path*'s import scope, memoized per import-system generation.

A `TYPE_CHECKING` name whose module is still mid-import fails identically on every
retry, so the recompute runs again only once *generation*
(`ModulesThatFinishedInitializing.count_finished_modules`) has advanced.

**Parameters:**
- `source_path`: `str` — The file whose import scope is recomputed.
- `generation`: `int` — The import-system generation the recompute is valid for.

**Returns:** `DeferredImportScope` — The freshly computed import scope for *source_path*.

**Implementation Details:**
- Key calls: `get_scope_from_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:570 (get_object_by_name_from_another_object_in_same_module)`
- Test references: `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:76 (test_recovered_scope_is_healed_and_not_rebuilt_on_every_lookup)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:127 (test_recovering_one_poisoned_name_heals_other_poisoned_names_in_same_scope)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:180 (test_fallback_recompute_is_shared_across_lookups_within_the_same_import_generation)`

### `get_object_by_name_from_another_object_in_same_module`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L533-L580`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L533-L580) (48 LOC)

```python
def get_object_by_name_from_another_object_in_same_module(name: str, object_: Any) -> Any
```

**Explanation:** Resolves `name` relative to `object_`'s defining module by checking module globals first, then the mtime-cached `DeferredImportScope` of `inspect.getsourcefile(object_)`, then `builtins.__dict__`. If still missing (e.g., because the cached scope was captured mid-circular-import), recomputes an import-generation-memoized fresh scope via `ModulesThatFinishedInitializing().count_finished_modules()`, merges recovered names back via `scope.absorb()`, or raises `CouldNotResolveType`.

**Contract (Docstring):** Get the object with the given name from another object in the same module.

If the cached import scope for the object's module was built while a dependency was
still partially initialized (a circular import during module load), the recovered
names are merged back into that cached scope so later lookups do not repeat the
uncached recomputation.

**Parameters:**
- `name`: `str` — The name of the type to get.
- `object_`: `Any` — The object to get the type from.

**Returns:** `Any` — The object with the given name.

**Implementation Details:**
- Key calls: `CouldNotResolveType`, `scope.absorb`, `_fallback_scope_for_import_generation`, `ModulesThatFinishedInitializing().count_finished_modules`, `ModulesThatFinishedInitializing`, `_cached_scope_from_imports`, `inspect.getsourcefile`, `hasattr`, `getattr`, `inspect.getmodule`
- Raises: `CouldNotResolveType` (If the object cannot be resolved.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:257 (resolve_name_in_hierarchy)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:266 (resolve_name_in_hierarchy)`
- Test references: `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:102 (test_recovered_scope_is_healed_and_not_rebuilt_on_every_lookup)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:147 (test_recovering_one_poisoned_name_heals_other_poisoned_names_in_same_scope)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:229 (test_fallback_recompute_is_shared_across_lookups_within_the_same_import_generation)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:210 (test_fallback_recompute_is_shared_across_lookups_within_the_same_import_generation)`

### `get_class_unique_name`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L583-L595`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L583-L595) (13 LOC)

```python
def get_class_unique_name(cls: type) -> str
```

**Explanation:** Returns a unique identifier for a class based on its source file and qualified name.

**Returns:** `str` — The unique name of the class

**Implementation Details:**
- Key calls: `os.path.abspath`, `inspect.getfile`, `get_full_class_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `GeneratedModuleName`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L63-L72`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L63-L72) | **Bases:** `StrEnum` | **Class references:** 1 prod, 3 test

The names of modules generated from the classes of a package instead of defining
classes of their own.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TypeHintResolutionResult`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L304-L323`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L304-L323) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Represents the result of resolving generic type hints of an object using a
substitution dictionary.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `resolved_type` | `TypeVar \| type \| str` | *(required)* | The resolved type or the original type hint if no substitution was made. |
| `resolved` | `bool` | *(required)* | Whether any substitutions have been made. |
| `type_hint` | `TypeVar \| type \| str` | *(required)* | The original type hint. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ModulesThatFinishedInitializing`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L485-L510`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L485-L510) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 6 test

The modules of `sys.modules` that have finished executing.

A module is looked at until it is seen finished and never again, so counting costs
what was loaded since the last count rather than everything that is loaded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `finished_module_names` | `set[str]` | `field(default_factory=set, init=False)` | Names of the modules seen finished so far. |

#### `ModulesThatFinishedInitializing.count_finished_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/utils.py:L498-L510`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py#L498-L510) (13 LOC)

```python
def count_finished_modules(self) -> int
```

**Explanation:** Count the modules that have finished executing.

The count only grows as modules complete loading, so two calls returning the
same value guarantee that nothing relevant to an in-progress circular import
could have changed in between.

**Returns:** `int` — Returns `len(self.finished_module_names)`.

**Implementation Details:**
- Key calls: `len`, `set(sys.modules).difference`, `set`, `getattr`, `sys.modules.get`, `self.finished_module_names.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:571 (get_object_by_name_from_another_object_in_same_module)`
- Test references: `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:277 (test_a_module_counts_once_it_has_finished_initializing)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:280 (test_a_module_counts_once_it_has_finished_initializing)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:284 (test_a_module_counts_once_it_has_finished_initializing)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:298 (test_a_module_seen_finished_is_not_inspected_again)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:300 (test_a_module_seen_finished_is_not_inspected_again)`
