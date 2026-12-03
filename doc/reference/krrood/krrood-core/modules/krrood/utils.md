[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../README.md)

# Module `krrood.utils`

- **Source:** [`krrood/krrood-core/src/krrood/utils.py`](../../../../../../krrood/krrood-core/src/krrood/utils.py) (512 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 0 classes, 26 top-level functions, 26 total functions/methods (25 active, 0 test-only, 1 unreferenced)

## Overview

Standard-library reflection and path-resolution utilities shared across `krrood` and higher-level CRAM packages: subclass traversal (`recursive_subclasses`, `shortest_inheritance_path_length`), class/module naming and dynamic loading (`get_full_class_name`, `module_and_class_name`, `get_module_of_type`, `resolve_class_from_full_name`), dataclass field inspection (`get_default_value`, `get_default_values_for_dataclass`, `own_dataclass_fields`, `get_existing_field_by_name`), generic type parameter extraction (`get_generic_type_parameters`), filesystem-to-import-path conversion (`get_import_root_from_path`, `get_import_path_from_path`, `make_path_importable`, `get_relative_import`, `get_path_starting_from_latest_encounter_of`), callable metadata helpers, hashability helpers (`is_hashable`, `ensure_hashable`), and `is_dynamic_class`.

> **Module docstring:** Standard-library helpers for naming and resolving classes, modules and import paths, and
reading dataclass fields.

## Contents

- **Top-Level Functions:** [`recursive_subclasses`](#recursive_subclasses), [`shortest_inheritance_path_length`](#shortest_inheritance_path_length), [`get_full_class_name`](#get_full_class_name), [`module_and_class_name`](#module_and_class_name), [`get_module_of_type`](#get_module_of_type), [`resolve_class_from_full_name`](#resolve_class_from_full_name), [`get_default_value`](#get_default_value), [`get_default_values_for_dataclass`](#get_default_values_for_dataclass), [`own_dataclass_fields`](#own_dataclass_fields), [`is_typing_type`](#is_typing_type), [`is_builtin_type`](#is_builtin_type), [`get_import_root_from_path`](#get_import_root_from_path), [`get_import_path_from_path`](#get_import_path_from_path), [`make_path_importable`](#make_path_importable), [`get_function_import_data`](#get_function_import_data), [`get_method_name`](#get_method_name), [`get_class_and_attribute_name`](#get_class_and_attribute_name), [`get_method_class_name_if_exists`](#get_method_class_name_if_exists), [`get_method_file_name`](#get_method_file_name), [`get_relative_import`](#get_relative_import), [`get_path_starting_from_latest_encounter_of`](#get_path_starting_from_latest_encounter_of), [`get_generic_type_parameters`](#get_generic_type_parameters), [`get_existing_field_by_name`](#get_existing_field_by_name), [`is_hashable`](#is_hashable), [`ensure_hashable`](#ensure_hashable), [`is_dynamic_class`](#is_dynamic_class)

## Top-Level Functions

### `recursive_subclasses`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L41-L48`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L41-L48) (8 LOC)

```python
def recursive_subclasses(cls: type[T]) -> list[type[T]]
```

**Explanation:** Recursively traverses Python's `cls.__subclasses__()` tree and returns a flat list of all direct and indirect subclasses of `cls` (excluding `cls` itself). One of the core reflection primitives across CRAM (`16` cross-package and `17` intra-package production call sites), powering `JSONSerializableTypeRegistry`, `SpecificityRankedAlternative`, `SymbolGraph`, `coraplex` documentation maps, and `experiments` class discovery.

**Returns:** `list[type[T]]` — A list of the classes subclasses without the class itself.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls.__subclasses__`, `recursive_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (16 sites) (cross-pkg: 16, intra-pkg: 17, dynamic: 0, tests: 10)
- Cross-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:471 (ParameterMixinMap.from_code)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:723 (IsolatedBenchmarkSession.__enter__)`, `experiments/src/experiments/ormatic_experiments/scalability.py:61 (build_cram_class_sets)`, `experiments/src/experiments/ormatic_experiments/scalability.py:67 (build_cram_class_sets)`, `experiments/src/experiments/ormatic_experiments/scalability.py:70 (build_cram_class_sets)`, `experiments/src/experiments/sage_10k/sage10k_demo.py:74 (<module>)` (+10 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:106 (concrete_subclasses)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:283 (SymbolGraph._collect_symbol_classes)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:349 (SymbolGraph.get_instances_of_type)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:221 (PositionalFieldsChecker.is_enum_mixin)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:124 (ClassExpression.from_node)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:231 (PropertyDescriptor.chain_positions)` (+11 more)
- Test references: `test/conftest.py:240 (_session_class_diagram)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:108 (TestFeatureFunctions.test_a_feature_function_gives_way_to_collision_avoidance_by_default)`, `test/krrood_test/conftest.py:132 (generate_sqlalchemy_interface)`, `test/krrood_test/conftest.py:147 (generate_sqlalchemy_interface)`, `test/semantic_digital_twin_test/conftest.py:48 (pytest_configure)` (+5 more)

### `shortest_inheritance_path_length`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L52-L77`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L52-L77) (26 LOC)

```python
@lru_cache
def shortest_inheritance_path_length(child_class: type, parent_class: type) -> int | None
```

**Explanation:** Memoized (`@lru_cache`) function returning the minimum number of inheritance hops from `child_class` up to `parent_class` (or `None` if either argument is not a class or `child_class` is not a subclass of `parent_class`). Returns `0` when equal and recurses over `child_class.__bases__` filtering by `issubclass(base, parent_class)` (treating virtual ABC subclasses as distance `1` via `default=0`); used by `JSONSerializableTypeRegistry` to pick the nearest superclass serializer.

**Parameters:**
- `child_class`: `type` — The class whose ancestors are searched.
- `parent_class`: `type` — The ancestor to reach.

**Returns:** `int | None` — The number of inheritance levels between the two classes along the shortest branch, or none if `child_class` is not a subclass of `parent_class`. A virtual subclass of an abstract base class is one level below it.

**Implementation Details:**
- Recursive implementation.
- Key calls: `min`, `shortest_inheritance_path_length`, `issubclass`, `isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/inheritance_path_length.py:49 (InheritancePathLength.__call__)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:120 (JSONSerializableTypeRegistry.get_external_serializer)`

### `get_full_class_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L80-L87`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L80-L87) (8 LOC)

```python
def get_full_class_name(cls)
```

**Explanation:** Returns the dotted fully qualified identifier `cls.__module__ + "." + cls.__name__` for a Python class. Widely used across CRAM (`10` cross-package and `21` intra-package production call sites) to write `__json_type__` discriminators in `krrood-serialization`, `cramph`, `giskardpy`, `robokudo`, and `semantic_digital_twin`.

**Contract (Docstring):** Return the full name of a class, including the module name.

**Returns:** The full name of the class

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 21, dynamic: 0, tests: 10)
- Cross-package callers: `cramph/src/cramph/node.py:1285 (StatechartNode.to_json)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:422 (MotionServer.serialize_error)`, `robokudo/src/robokudo/io/cas_annotation_codecs.py:48 (Open3DPointCloudJSONSerializer.to_json)`, `robokudo/src/robokudo/io/cas_annotation_codecs.py:77 (NumpyScalarJSONSerializer.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1308 (MujocoEnumJSONSerializer.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:58 (Ros2MessageJSONSerializer.to_json)` (+4 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:595 (get_class_unique_name)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:163 (SubclassJSONSerializer.to_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:370 (JSONAttributeDiff.to_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:546 (UUIDJSONSerializer.to_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:590 (TimedeltaJSONSerializer.to_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:634 (TimezoneJSONSerializer.to_json)` (+15 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:919 (TestGoalResult.test_a_failure_that_cannot_be_serialized_is_reported_by_its_message)`, `test/krrood_test/test_utils/test_json_serializer.py:216 (test_roundtrip_dog_and_cat)`, `test/krrood_test/test_utils/test_json_serializer.py:217 (test_roundtrip_dog_and_cat)`, `test/krrood_test/test_utils/test_json_serializer.py:232 (test_deep_subclass_discovery)`, `test/krrood_test/test_utils/test_json_serializer.py:483 (test_dataclass_list)` (+5 more)

### `module_and_class_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L90-L95`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L90-L95) (6 LOC)

```python
def module_and_class_name(type_: type | _SpecialForm) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type | _SpecialForm` — A class or special form.

**Returns:** `str` — Its fully qualified `"{module}.{name}"` identifier.

**Implementation Details:**
- Key calls: `get_module_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (38 sites) (cross-pkg: 0, intra-pkg: 38, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:59 (DataclassRenderer._initialized_base_classes)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:423 (WrappedClass.name_with_entire_path)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:123 (WrappedField.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:122 (VerbalizationResultsOfPackage.discovered_callables)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:160 (VerbalizationResultsOfPackage.assert_results_cover_every_callable)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:165 (VerbalizationResultsOfPackage.assert_results_cover_every_callable)` (+32 more)

### `get_module_of_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L98-L105`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L98-L105) (8 LOC)

```python
def get_module_of_type(type_: type | _SpecialForm) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type | _SpecialForm` — The type of which the module is obtained.

**Returns:** `str` — The module name of the given type_.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/utils.py:95 (module_and_class_name)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:153 (ORMatic.__post_init__)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:155 (ORMatic.__post_init__)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:157 (ORMatic.__post_init__)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:170 (ORMatic.__post_init__)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:176 (ORMatic.__post_init__)` (+7 more)

### `resolve_class_from_full_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L108-L119`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L108-L119) (12 LOC)

```python
def resolve_class_from_full_name(fully_qualified_class_name: str) -> type
```

**Explanation:** Import and return the class named by a fully qualified name of the form
`"module.submodule.ClassName"`, as written by `get_full_class_name` or
`module_and_class_name`.

**Parameters:**
- `fully_qualified_class_name`: `str` — The fully qualified class name.

**Returns:** `type` — The resolved class.

**Implementation Details:**
- Key calls: `getattr`, `importlib.import_module`, `fully_qualified_class_name.rsplit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:119 (TypeType.process_result_value)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:75 (resolve_class_from_full_name)`

### `get_default_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L122-L139`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L122-L139) (18 LOC)

```python
def get_default_value(dataclass_type, field_name)
```

**Explanation:** Return the default value for a given field in a dataclass.

**Parameters:**
- `dataclass_type` — The dataclass type to get the default value for.
- `field_name` — The name of the field to get the default value for.

**Returns:** The default value for the field.

**Implementation Details:**
- Key calls: `fields`, `f.default_factory`, `NoDefaultValueFound`
- Raises: `NoDefaultValueFound`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:125 (infer_variables_from_dataframe)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:106 (infer_variables_from_dataframe)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:105 (infer_variables_from_dataframe)`

### `get_default_values_for_dataclass`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L142-L159`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L142-L159) (18 LOC)

```python
def get_default_values_for_dataclass(dataclass_type)
```

**Explanation:** Return a dict mapping field names to their default values.

Only includes fields that actually define a default.

**Parameters:**
- `dataclass_type` — The dataclass type to get the default values for.

**Returns:** A dict mapping field names to their default values.

**Implementation Details:**
- Key calls: `fields`, `f.default_factory`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `own_dataclass_fields`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L163-L172`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L163-L172) (10 LOC)

```python
@lru_cache
def own_dataclass_fields(cls) -> list[Field]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Field]` — The fields of the dataclass that are not inherited from a base class.

**Implementation Details:**
- Key calls: `fields`, `hasattr`, `base_fields.update`, `base.__dataclass_fields__.keys`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:364 (WrappedClass.own_fields)`

### `is_typing_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L175-L180`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L175-L180) (6 LOC)

```python
def is_typing_type(type_object: Any)
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_object`: `Any` — A type object to check.

**Returns:** True if the type is a type from the typing module, False otherwise.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/imports.py:127 (get_type_names_per_module_from_types)`, `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:104 (value_to_source)`

### `is_builtin_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L183-L192`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L183-L192) (10 LOC)

```python
def is_builtin_type(type_object: Any)
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_object`: `Any` — A type object to check.

**Returns:** True if the type is a built-in type, False otherwise.

**Implementation Details:**
- Key calls: `isinstance`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py:135 (get_types_to_import_from_type_hints)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:162 (behaves_like_a_built_in_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:204 (WrappedField.is_builtin_type)`

### `get_import_root_from_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L195-L214`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L195-L214) (20 LOC)

```python
def get_import_root_from_path(path: Path) -> Path
```

**Explanation:** Find the directory an import of a path is resolved against.

**Parameters:**
- `path`: `Path` — The file system path to find the import root of.

**Returns:** `Path` — The nearest ancestor of the path that is neither a package nor a portion of an importable namespace package.

**Implementation Details:**
- Key calls: `Path(portion).resolve`, `Path`, `root.name.isidentifier`, `importlib.util.find_spec`, `(root / '__init__.py').exists`, `Path(path).resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/utils.py:225 (get_import_path_from_path)`, `krrood/krrood-core/src/krrood/utils.py:241 (make_path_importable)`

### `get_import_path_from_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L217-L228`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L217-L228) (12 LOC)

```python
def get_import_path_from_path(path: str) -> str | None
```

**Explanation:** Convert a file system path to a Python import path.

**Parameters:**
- `path`: `str` — The file system path to convert.

**Returns:** `str | None` — The Python import path, or None if the path is not inside a package.

**Implementation Details:**
- Key calls: `str(absolute_path.relative_to(root)).replace`, `str`, `absolute_path.relative_to`, `get_import_root_from_path`, `Path(path).resolve`, `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:385 (_resolve_relative_import)`, `krrood/krrood-core/src/krrood/utils.py:259 (get_function_import_data)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:40 (ImportedModule.module)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:720 (RippleDownRules.get_rdr_classifier_from_python_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:155 (get_and_import_python_modules_in_a_package)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:189 (get_and_import_python_module)`
- Test references: `test/krrood_test/test_namespace_package.py:62 (test_import_path_of_a_subpackage_keeps_the_namespace)`, `test/krrood_test/test_namespace_package.py:77 (test_import_path_of_a_package_outside_the_search_path_starts_at_the_package)`

### `make_path_importable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L231-L243`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L231-L243) (13 LOC)

```python
def make_path_importable(path: Path) -> None
```

**Explanation:** Put the directory an import of a path is resolved against on the search path.

> **Note:** Generated code is written wherever its caller chose, which need not be a
    directory Python already searches, so importing it back requires saying where
    to look for it.

**Parameters:**
- `path`: `Path` — The file system path that is about to be imported.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sys.path.insert`, `str`, `get_import_root_from_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:39 (ImportedModule.module)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:154 (get_and_import_python_modules_in_a_package)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:188 (get_and_import_python_module)`

### `get_function_import_data`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L246-L267`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L246-L267) (22 LOC)

```python
def get_function_import_data(func: Callable) -> tuple[str, str]
```

**Explanation:** Get the import path of a function.

**Parameters:**
- `func`: `Callable` — The function to get the import path for.

**Returns:** `tuple[str, str]` — The import path of the function.

**Implementation Details:**
- Key calls: `get_import_path_from_path`, `dirname`, `func_file_path.split('/')[-1].split`, `func_file_path.split`, `get_method_file_name`, `get_method_class_name_if_exists`, `get_method_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/imports.py:131 (get_type_names_per_module_from_types)`

### `get_method_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L270-L277`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L270-L277) (8 LOC)

```python
def get_method_name(method: Callable) -> str
```

**Explanation:** Get the name of a method.

**Parameters:**
- `method`: `Callable` — The method to get the name of.

**Returns:** `str` — The name of the method.

**Implementation Details:**
- Key calls: `hasattr`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/utils.py:253 (get_function_import_data)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:650 (get_func_rdr_model_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:719 (get_function_representation)`

### `get_class_and_attribute_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L280-L288`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L280-L288) (9 LOC)

```python
def get_class_and_attribute_name(class_name: str, attribute_name: str) -> str
```

**Explanation:** Return the dot-qualified name `"{class_name}.{attribute_name}"`.

**Parameters:**
- `class_name`: `str` — The owner class name, typically `SomeClass.__name__`.
- `attribute_name`: `str` — The attribute or variable name to qualify.

**Returns:** `str` — The qualified name string.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:172 (RelationalCircuitRegistry._ground_and_rename)`

### `get_method_class_name_if_exists`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L291-L307`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L291-L307) (17 LOC)

```python
def get_method_class_name_if_exists(method: Callable) -> str | None
```

**Explanation:** Get the class name of a method if it has one.

**Parameters:**
- `method`: `Callable` — The method to get the class name of.

**Returns:** `str | None` — The class name of the method.

**Implementation Details:**
- Key calls: `hasattr`, `method.__qualname__.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/utils.py:254 (get_function_import_data)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:651 (get_func_rdr_model_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:720 (get_function_representation)`

### `get_method_file_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L310-L317`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L310-L317) (8 LOC)

```python
def get_method_file_name(method: Callable) -> str
```

**Explanation:** Get the file name of a method.

**Parameters:**
- `method`: `Callable` — The method to get the file name of.

**Returns:** `str` — The file name of the method.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/utils.py:255 (get_function_import_data)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:653 (get_func_rdr_model_name)`

### `get_relative_import`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L320-L371`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L320-L371) (52 LOC)

```python
def get_relative_import(target_file_path: str | PathLike[str], imported_module_path: str | None=None, module_name: str | None=None, package_name: str | None=None) -> str
```

**Explanation:** Computes a Python relative import path (e.g., `"..module"` or `".sibling"`) from `target_file_path` to `imported_module_path` (or `sys.modules[module_name].__file__`, raising `NoModuleSourceProvided` if neither yields a path). Optionally trims both resolved paths to start from the latest occurrence of `package_name` via `get_path_starting_from_latest_encounter_of`, computes `os.path.relpath` between parent directories, and converts `..` segments into leading Python import dots followed by the module stem.

**Contract (Docstring):** Get a relative import path from the target file to the imported module.

**Parameters:**
- `target_file_path`: `str | PathLike[str]` — The file path of the target file.
- `imported_module_path`: `str | None` = `None` — The file path of the module being imported.
- `module_name`: `str | None` = `None` — The module name, if available.
- `package_name`: `str | None` = `None` — The name of the root package where the module is located.

**Returns:** `str` — A relative import path as a string.

**Implementation Details:**
- Key calls: `''.join`, `'.'.join`, `part.replace`, `Path`, `os.path.relpath`, `get_path_starting_from_latest_encounter_of`, `str`, `Path(imported_module_path).resolve`, `Path(target_file_path).resolve`, `NoModuleSourceProvided`
- Raises: `NoModuleSourceProvided`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/imports.py:198 (get_imports_from_types)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_utils.py:45 (UtilsTestCase.test_get_relative_import)`, `test/krrood_test/test_ripple_down_rules/test_utils.py:52 (UtilsTestCase.test_get_relative_import)`, `test/krrood_test/test_ripple_down_rules/test_utils.py:61 (UtilsTestCase.test_get_relative_import)`

### `get_path_starting_from_latest_encounter_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L374-L404`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L374-L404) (31 LOC)

```python
def get_path_starting_from_latest_encounter_of(path: str, package_name: str, should_contain: list[str]) -> str
```

**Explanation:** Splits `path` on `os.path.sep`, raises `PackageNameNotFoundError` if `package_name` does not appear, and advances through successive occurrences of `package_name` as long as every component in `should_contain` still appears in the remaining suffix. Returns the joined subpath starting from the latest valid occurrence, or raises `PathMissingRequiredPartsError` if the required components are absent.

**Contract (Docstring):** Get the path starting from the package name.

**Parameters:**
- `path`: `str` — The full path to the file.
- `package_name`: `str` — The name of the package to start from.
- `should_contain`: `list[str]` — The names of the files or directories to look for.

**Returns:** `str` — The path starting from the package name that contains all the names in should_contain, otherwise raise an error.

**Implementation Details:**
- Key calls: `all`, `os.path.join`, `PathMissingRequiredPartsError`, `path_parts.index`, `PackageNameNotFoundError`, `path.split`
- Raises: `PackageNameNotFoundError` (If the package name could not be found in the path.); `PathMissingRequiredComponentsError` (If the path does not contain all the names in should_contain.); `PathMissingRequiredPartsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/utils.py:347 (get_relative_import)`, `krrood/krrood-core/src/krrood/utils.py:354 (get_relative_import)`

### `get_generic_type_parameters`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L407-L453`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L407-L453) (47 LOC)

```python
def get_generic_type_parameters(cls, generic_base: type, include_root_generic_base: bool=True, include_specialized_generic_base: bool=True) -> list[type[T]]
```

**Explanation:** Inspects a class's own unbound `__parameters__` (when `include_root_generic_base=True`) and specialized `__orig_bases__` whose origin subclasses `generic_base` (when `include_specialized_generic_base=True`) to extract its generic type parameters or concrete bound arguments. Actively used across `5` cross-package production call sites in `semantic_digital_twin` (robot part mixins and specifications) as well as internally by `SubClassSafeGeneric` and `Role.get_role_taker_type`.

**Contract (Docstring):** Given a subclass and its generic base, return the concrete type parameter(s).

Example:
    get_generic_type_parameters(Employee, Role) -> [<class '__main__.Person'>]

Direct parameterizations (e.g. `class C(B, Generic[U])`) take priority over
an inherited binding discovered by recursing into an unparameterized base.

**Parameters:**
- `generic_base`: `type` — The generic base class to check against.
- `include_root_generic_base`: `bool` = `True` — Whether to include type parameters the class gets from its own typing.Generic directly.
- `include_specialized_generic_base`: `bool` = `True` — Whether to include type parameters from superclasses that are generic, which are not typing.Generic.

**Returns:** `list[type[T]]` — A list of concrete type parameters

**Implementation Details:**
- Key calls: `getattr`, `get_origin`, `issubclass`, `get_args`, `isinstance`, `parameters.append`, `parameters.extend`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 5, dynamic: 0, tests: 5)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:140 (HasFingers.thumb)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:349 (HasTwoFingers.finger)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1203 (MobileBase.get_drive_connection_type)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:85 (ConnectionSpecification.connection_type)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:121 (KinematicStructureEntitySpecification.to_domain_object)`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/role.py:99 (Role.get_role_taker_type)`, `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:154 (SubClassSafeGeneric.get_generic_type_parameters)`, `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:303 (SubClassSafeGeneric._get_resolved_type_substitutions)`, `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:61 (ValueType.bound_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:110 (get_aggregation_class)`
- Test references: `test/krrood_test/test_patterns/test_subclass_safe_generic.py:134 (assert_field_kwargs_are_preserved_when_resolving_generic_type)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:168 (_assert_generic_type_is_resolved)`, `test/semantic_digital_twin_test/test_geometry/test_bounding_box_point_type.py:35 (test_a_box_binds_the_point_type_it_is_asked_about)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:43 (test_a_box_has_its_corners_as_points_of_its_own_type)`, `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:56 (mobile_base_type)`

### `get_existing_field_by_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L456-L467`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L456-L467) (12 LOC)

```python
def get_existing_field_by_name(cls, name: str) -> Field | None
```

**Explanation:** Walks `cls.__mro__` looking for the first base class whose `__dataclass_fields__` dictionary contains `name`, returning that `dataclasses.Field` or `None` if no dataclass in the hierarchy declares it. Used by `SubClassSafeGeneric._update_field_kwargs` and cross-package reflection code to locate inherited field metadata before narrowing field types.

**Contract (Docstring):** Find the existing field in the MRO if it exists.

**Parameters:**
- `name`: `str` — The name of the field.

**Returns:** `Field | None` — The existing field if found, otherwise None.

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:808 (HasInputSource.source_family)`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:207 (SubClassSafeGeneric._update_field_kwargs)`

### `is_hashable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L470-L481`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L470-L481) (12 LOC)

```python
def is_hashable(obj) -> bool
```

**Explanation:** Checks if an object is hashable by attempting to compute its hash.

**Parameters:**
- `obj` — The object to check.

**Returns:** `bool` — True if the object is hashable, False otherwise.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:70 (CallArguments.hashable_form)`, `krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:43 (CallSignature.from_callable)`, `krrood/krrood-core/src/krrood/utils.py:488 (ensure_hashable)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:899 (TestSymbolicType.test_a_non_scalar_is_not_hashable)`

### `ensure_hashable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L484-L490`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L484-L490) (7 LOC)

```python
def ensure_hashable(obj) -> Hashable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `obj`

**Returns:** `Hashable` — The object itself if it is hashable, otherwise its id.

**Implementation Details:**
- Key calls: `is_hashable`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:83 (CallArguments.hashable_form)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:356 (resolve_type)`, `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:332 (SubClassSafeGeneric._get_resolved_type_substitutions)`, `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:442 (SubClassSafeGeneric._resolve_substitutions_transitively._resolve_recursive)`, `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:48 (SeenSet.add)`, `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:87 (SeenSet.exact_contains)` (+5 more)
- Test references: `test/krrood_test/test_patterns/test_subclass_safe_generic.py:501 (test_multiple_generic_bases_map_failure)`

### `is_dynamic_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/utils.py:L493-L512`](../../../../../../krrood/krrood-core/src/krrood/utils.py#L493-L512) (20 LOC)

```python
def is_dynamic_class(cls: type) -> bool
```

**Explanation:** Check if a class is dynamically created.

This is done by checking if the class is actually registered in that module under
its own name Normal classes will be found; classes created with  for instance
make_dataclass  usually won't be unless manually assigned.

**Returns:** `bool` — True if the class is dynamically created, False otherwise.

**Implementation Details:**
- Key calls: `getattr`, `sys.modules.get`, `isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:56 (DataclassRenderer._initialized_base_classes)`
- Test references: `test/krrood_test/test_utils/test_misc.py:5 (test_is_dynamic_class)`, `test/krrood_test/test_utils/test_misc.py:7 (test_is_dynamic_class)`
