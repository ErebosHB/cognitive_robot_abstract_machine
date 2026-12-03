[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.subclass_safe_generic`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py) (515 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (13 active, 1 test-only, 0 unreferenced)

## Overview

Implements `SubClassSafeGeneric(ABC)`, the metaprogramming engine that automatically narrows inherited dataclass field types and class `__annotations__` whenever a subclass binds `TypeVar` or `TypeVarTuple` parameters of a generic base class. Runs during `__init_subclass__`, resolves multi-level substitution chains transitively with cycle detection and `Unpack` flattening, skips interface-declared attributes, tolerates transient forward-reference import errors, and exposes `get_type_of_generic_parameter()` and `get_generic_type_parameters()` for runtime reflection across `cramph`, `giskardpy`, `semantic_digital_twin`, and `krrood`.

> **Module docstring:** Generic classes whose field types narrow to the concrete types a subclass binds.

## Contents

- **Classes:** [`SubClassSafeGeneric`](#class-subclasssafegeneric) (13 methods)

## Classes

### Class `SubClassSafeGeneric`

**Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L68-L515`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L68-L515) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 50 prod, 30 test

Generic-agnostic engine that updates field types when a subclass binds the generic type
parameters of its generic base to concrete types. It resolves every parameter (multiple
`TypeVar` s and `TypeVarTuple` s) across the whole inheritance chain.

A class that wants safe subclassing declares its **own** `Generic[...]` and inherits this
class alongside it — for a single parameter (`Generic[T]`), multiple parameters
(`Generic[T, T2]`), or a `TypeVarTuple` (`Generic[Unpack[Ts]]`). Put `Generic[...]`
before `SubClassSafeGeneric` in the bases.

Example:
    >>> T = TypeVar("T")
    >>> @dataclass
    ... class MyClass(Generic[T], SubClassSafeGeneric):
    ...     my_attribute: T
    >>>
    >>> @dataclass
    ... class MyClass2(MyClass[int]): ...
    >>> assert next(f for f in fields(MyClass2) if f.name == "my_attribute").type is int

> **Note:**
    This class is intentionally **not** `Generic` itself; it only carries the field-updating
    engine. The parameterization always comes from the subclass's own `Generic[...]` base, so
    one class serves every generic shape.

#### `SubClassSafeGeneric.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L95-L104`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L95-L104) (10 LOC)

```python
def __init_subclass__(cls, **kwargs)
```

**Explanation:** Class-creation hook invoked automatically whenever a subclass of `SubClassSafeGeneric` is defined. Calls `cls._narrow_fields_to_bound_types()` before forwarding to `super().__init_subclass__(**kwargs)` so downstream base hooks (such as `DataclassFieldDescriptorOwner` or domain registries) observe the already-narrowed field annotations and `Field` objects.

**Contract (Docstring):** Automatically updates the field types that use the generic type parameters with
the new specified types, before the class is initialized.

The base classes' own subclass hooks run afterwards, so they see the updated
fields.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init_subclass__`, `super`, `cls._narrow_fields_to_bound_types`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.feature_extraction.aggregations.AggregationStatistic.__init_subclass__`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithClassBasedID.__init_subclass__`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:375 (WorldEntityWithClassBasedID.__init_subclass__)`

#### `SubClassSafeGeneric._narrow_fields_to_bound_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L107-L133`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L107-L133) (27 LOC)

```python
@classmethod
def _narrow_fields_to_bound_types(cls) -> None
```

**Explanation:** Computes `cls._get_generic_type_substitutions()` and, when non-empty, resolves the class's generic field annotations via `get_and_resolve_generic_type_hints_of_object_using_substitutions(cls, substitutions)`. Transient forward-reference resolution failures (`TRANSIENT_TYPE_RESOLUTION_ERRORS`) are caught and logged at debug level so circular imports do not block class definition; for every resolved attribute not declared on an `Interface`, it writes the narrowed type via `cls._update_field_kwargs()`.

**Contract (Docstring):** Update the type of every field that uses a type parameter this class binds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `resolution_results.items`, `cls._is_declared_by_an_interface`, `cls._update_field_kwargs`, `get_and_resolve_generic_type_hints_of_object_using_substitutions`, `logger.debug`, `cls._get_generic_type_substitutions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:103 (SubClassSafeGeneric.__init_subclass__)`

#### `SubClassSafeGeneric._is_declared_by_an_interface`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L136-L147`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L136-L147) (12 LOC)

```python
@classmethod
def _is_declared_by_an_interface(cls, *, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The name of an annotated attribute of this class.

**Returns:** `bool` — Whether the nearest class annotating it is an interface, which declares the attribute without making it a field.

**Implementation Details:**
- Key calls: `Interface.is_interface`, `next`, `vars(base).get`, `vars`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:131 (SubClassSafeGeneric._narrow_fields_to_bound_types)`

#### `SubClassSafeGeneric.get_generic_type_parameters`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L150-L154`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L150-L154) (5 LOC)

```python
@classmethod
def get_generic_type_parameters(cls) -> list[type]
```

**Explanation:** Classmethod returning the generic type parameters bound or declared by `cls` with respect to `SubClassSafeGeneric` by delegating to `krrood.utils.get_generic_type_parameters(cls, SubClassSafeGeneric)`. Actively called across `4` cross-package production sites in `giskardpy` and `semantic_digital_twin` (such as `CommandFormat.message_type`, `LatestMessageSubscriber.message_type`, and `GraphOfBoundingBoxes.box_type`).

**Returns:** `list[type]` — The generic type parameters of this class.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 3, dynamic: 1, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:285 (CommandFormat.message_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:106 (LatestMessageSubscriber.message_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:98 (SpatialTypeMarkerRenderer.input_type)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:125 (GraphOfBoundingBoxes.box_type)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:91 (SelectorBranchSemantics.selector_type)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:40 (Converter.input_type)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:47 (Converter.output_type)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1339 (test_a_relation_is_generic_in_the_kinds_of_thing_it_relates)`

#### `SubClassSafeGeneric.get_type_of_generic_parameter`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L158-L172`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L158-L172) (15 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def get_type_of_generic_parameter(cls, *, parameter: TypeVar) -> ResolvableType
```

**Explanation:** Memoized (`@lru_cache`) classmethod that looks up the concrete type bound to a specific `TypeVar` `parameter` anywhere in `cls`'s inheritance hierarchy via `cls._get_generic_type_substitutions().get(parameter)`. Raises `UnboundGenericParameter` if the parameter is absent or still maps to a `TypeVar`/`TypeVarTuple`, providing the repository-mandated safe replacement for inspecting `__orig_bases__` directly (used across `cramph`, `semantic_digital_twin`, and `krrood`).

**Contract (Docstring):** Read back the type this class binds one type parameter to.

The parameter may be declared anywhere in the inheritance chain, so a class that
binds its own parameter still reports what its bases bound theirs to.

**Parameters:**
- `parameter`: `TypeVar` — The type parameter to read.

**Returns:** `ResolvableType` — The concrete type it is bound to.

**Implementation Details:**
- Key calls: `isinstance`, `UnboundGenericParameter`, `cls._get_generic_type_substitutions().get`, `cls._get_generic_type_substitutions`
- Raises: `UnboundGenericParameter` (If it is bound to no concrete type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 7, dynamic: 5, tests: 14)
- Cross-package callers: `cramph/src/cramph/composites.py:970 (ChildChooser.node_type)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:53 (GraspStrategy.statement)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1624 (AxisAlignedBox._corner_at)`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:62 (SourceEmitter.emitted_type)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/type_hints.py:85 (TypeHintsRules)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:54 (LeafRealization.leaf_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:92 (TrialModel.trial_type)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:58 (ParameterSpace.pattern)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:399 (AdjustmentCriterion.graph_class)` (+1 more)
- Test references: `test/conftest.py:537 (world_with_urdf_factory)`, `test/krrood_test/test_eql/test_core/test_triple.py:65 (test_a_triple_reads_back_the_types_it_relates)`, `test/krrood_test/test_eql/test_ground_term.py:115 (test_expression_binds_the_value_type_of_the_ground_terms_it_reads)`, `test/krrood_test/test_eql/test_ground_term.py:114 (test_expression_binds_the_value_type_of_the_ground_terms_it_reads)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:771 (test_a_parameter_an_intermediate_class_bound_is_read_back)` (+9 more)

#### `SubClassSafeGeneric._substitutions_bind_a_concrete_type`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L175-L194`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L175-L194) (20 LOC)

```python
@staticmethod
def _substitutions_bind_a_concrete_type(*, substitutions: dict[Any, ResolvableType]) -> bool
```

**Explanation:** Report whether the substitution map assigns at least one type parameter to a
concrete type, rather than only renaming type variables.

When resolution fails, this distinguishes a genuine loss (a field would have
been narrowed to a concrete type — worth a warning) from a pure type-variable
rename (a no-op).

**Parameters:**
- `substitutions`: `dict[Any, ResolvableType]` — The substitution map that could not be applied.

**Returns:** `bool` — True if any substitution assigns a concrete type; False if every substitution only renames a type variable, or the map is empty.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `substitutions.values`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_patterns/test_subclass_safe_generic.py:308 (test_subclass_safe_generic_flags_a_lost_concrete_binding)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:324 (test_subclass_safe_generic_does_not_flag_a_typevar_only_rename)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:330 (test_subclass_safe_generic_does_not_flag_a_typevar_only_rename)`

#### `SubClassSafeGeneric._update_field_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L197-L239`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L197-L239) (43 LOC)

```python
@classmethod
def _update_field_kwargs(cls, *, name: str, kwargs: dict[str, Any], type_: type | None=None) -> None
```

**Explanation:** Updates both the dataclass `Field` descriptor (if present directly on `cls` or inherited in its MRO) and `cls`'s own `__annotations__` dict for `name`. It shallow-copies `target_field` before applying `kwargs` so parent classes' `Field` objects are never mutated, and ensures `"__annotations__"` is initialized in `vars(cls)` so updating `vars(cls)["__annotations__"][name]` never writes into a base class's annotation dictionary.

**Contract (Docstring):** Update the field kwargs with the provided keyword arguments.

**Parameters:**
- `name`: `str` — The name of the field.
- `kwargs`: `dict[str, Any]` — Keyword arguments to update the field with.
- `type_`: `type | None` = `None` — The type of the field.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.__annotations__`
- Key calls: `vars`, `copy`, `kwargs.items`, `setattr`, `hasattr`, `getattr`, `isinstance`, `get_existing_field_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:133 (SubClassSafeGeneric._narrow_fields_to_bound_types)`

#### `SubClassSafeGeneric._get_generic_type_substitutions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L242-L285`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L242-L285) (44 LOC)

```python
@classmethod
def _get_generic_type_substitutions(cls) -> dict[Any, ResolvableType]
```

**Explanation:** Computes and caches (per-class in `cls.__dict__["_subclass_safe_substitutions"]`) the complete mapping from ancestral `TypeVar`/`TypeVarTuple` parameters to the concrete or intermediate types bound by `cls`. Iterates `cls.__orig_bases__`, extracts each `SubClassSafeGeneric` base's origin and arguments via `_resolve_base_origin_and_arguments`, merges direct bindings (`_get_resolved_type_substitutions`) with recursively inherited parent substitutions, and resolves chains transitively via `_resolve_substitutions_transitively`.

**Contract (Docstring):** Get the generic type substitutions for this class.

**Returns:** `dict[Any, ResolvableType]` — A mapping from each old generic type (as declared on the parent class) to the new generic type used by this class, for every position whose binding changed.

**Implementation Details:**
- Mutates state: `self._subclass_safe_substitutions`
- Key calls: `cls._resolve_substitutions_transitively`, `getattr`, `cls._resolve_base_origin_and_arguments`, `issubclass`, `substitutions.update`, `cls._get_resolved_type_substitutions`, `base_origin._get_generic_type_substitutions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:111 (SubClassSafeGeneric._narrow_fields_to_bound_types)`, `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:169 (SubClassSafeGeneric.get_type_of_generic_parameter)`
- Test references: `test/krrood_test/test_patterns/test_subclass_safe_generic.py:498 (test_multiple_generic_bases_map_failure)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:531 (test_transitive_map_failure)`

#### `SubClassSafeGeneric._get_resolved_type_substitutions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L288-L337`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L288-L337) (50 LOC)

```python
@classmethod
def _get_resolved_type_substitutions(cls, *, base_origin: type, resolved_types: tuple[type, ...]) -> dict[Any, ResolvableType]
```

**Explanation:** Matches the root generic parameters declared on `base_origin` (obtained via `get_generic_type_parameters(..., include_root_generic_base=True, include_specialized_generic_base=False)`) against the `resolved_types` passed in a subclass's base specialization. Handles both fixed-arity parameter lists (raising `MismatchingNumberOfGenericParametersAndResolvedTypes` on length mismatch) and variadic `TypeVarTuple` parameters (via `_match_type_var_tuple_variable_to_resolved_type`), filtering matched pairs with `_fulfills_substitution_condition` and keying them via `ensure_hashable`.

**Contract (Docstring):** Retrieves resolved type substitutions for a given base origin and resolved
types.

**Parameters:**
- `base_origin`: `type` — The base origin type for which substitutions are retrieved.
- `resolved_types`: `tuple[type, ...]` — The resolved types to match against the base origin's generic parameters.

**Returns:** `dict[Any, ResolvableType]` — A dictionary of resolved type substitutions.

**Implementation Details:**
- Key calls: `ensure_hashable`, `cls._fulfills_substitution_condition`, `len`, `MismatchingNumberOfGenericParametersAndResolvedTypes`, `zip`, `cls._match_type_var_tuple_variable_to_resolved_type`, `next`, `enumerate`, `isinstance`, `get_generic_type_parameters`
- Raises: `MismatchingNumberOfGenericParametersAndResolvedTypes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:269 (SubClassSafeGeneric._get_generic_type_substitutions)`

#### `SubClassSafeGeneric._fulfills_substitution_condition`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L340-L368`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L340-L368) (29 LOC)

```python
@classmethod
def _fulfills_substitution_condition(cls, *, old_type: Any, new_type: type | tuple[type, ...] | None) -> bool
```

**Explanation:** Predicate deciding whether a `(old_type, new_type)` pair represents a genuine substitution to record. Rejects pairs where `old_type` is not a `TypeVar`/`TypeVarTuple`, where `old_type is new_type` or `new_type is None`, or where a `TypeVarTuple` is trivially re-bound to a 1-tuple `(Unpack[old_type],)`.

**Contract (Docstring):** Determines if a substitution condition is fulfilled based on the old and new
types.

**Parameters:**
- `old_type`: `Any` — The old type to compare against.
- `new_type`: `type | tuple[type, ...] | None` — The new type to compare with.

**Returns:** `bool` — True if the substitution condition is fulfilled, False otherwise.

**Implementation Details:**
- Key calls: `get_origin`, `get_args`, `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:334 (SubClassSafeGeneric._get_resolved_type_substitutions)`

#### `SubClassSafeGeneric._match_type_var_tuple_variable_to_resolved_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L371-L423`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L371-L423) (53 LOC)

```python
@classmethod
def _match_type_var_tuple_variable_to_resolved_type(cls, *, type_var_tuple_index: int, root_parameters: list[Any], resolved_types: tuple[type, ...], base_origin: type) -> list[tuple[type, type]]
```

**Explanation:** Aligns a generic parameter list containing a `TypeVarTuple` at `type_var_tuple_index` against a `resolved_types` tuple by slicing fixed-length prefix and suffix parameters on either side and grouping the middle slice into a tuple bound to the `TypeVarTuple`. Raises `MismatchingNumberOfGenericParametersAndResolvedTypes` if `len(resolved_types)` is shorter than `prefix_length + suffix_length`.

**Contract (Docstring):** Matches type variables in a tuple with resolved types, considering prefix and
suffix lengths.

**Parameters:**
- `type_var_tuple_index`: `int` — Index of the TypeVarTuple within root_parameters.
- `root_parameters`: `list[Any]` — List of root parameters to match against resolved types.
- `resolved_types`: `tuple[type, ...]` — Tuple of resolved types to match with root parameters.
- `base_origin`: `type` — Base origin type for substitutions.

**Returns:** `list[tuple[type, type]]` — List of matched type variable tuples.

**Implementation Details:**
- Key calls: `range`, `matched_pairs.append`, `tuple`, `len`, `MismatchingNumberOfGenericParametersAndResolvedTypes`
- Raises: `MismatchingNumberOfGenericParametersAndResolvedTypes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:324 (SubClassSafeGeneric._get_resolved_type_substitutions)`

#### `SubClassSafeGeneric._resolve_substitutions_transitively`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L426-L493`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L426-L493) (68 LOC)

```python
@classmethod
def _resolve_substitutions_transitively(cls, *, substitutions: dict[Any, ResolvableType]) -> dict[Any, ResolvableType]
```

**Explanation:** Flattens multi-hop generic bindings (e.g., `T1 -> T2 -> int` or `list[T1] -> list[int]`) by applying the nested `_resolve_recursive` helper to every value in `substitutions`. Produces a new dictionary in which every mapped type is resolved to its most concrete form while safely breaking cyclic type-variable references.

**Contract (Docstring):** Recursively resolve TypeVars in the substitution map to their most concrete form
using cycle detection to handle complex generic hierarchies safely.

**Parameters:**
- `substitutions`: `dict[Any, ResolvableType]` — The substitution map to resolve.

**Returns:** `dict[Any, ResolvableType]` — A new substitution map with fully resolved types.

**Implementation Details:**
- Key calls: `substitutions.items`, `_resolve_recursive`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:280 (SubClassSafeGeneric._get_generic_type_substitutions)`
- Test references: `test/krrood_test/test_patterns/test_subclass_safe_generic.py:576 (test_circular_reference_resolution)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:584 (test_circular_reference_resolution)`

##### `SubClassSafeGeneric._resolve_substitutions_transitively.<locals>._resolve_recursive`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L438-L488`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L438-L488) (51 LOC)

```python
def _resolve_recursive(current_type: ResolvableType, visited: set[Any]) -> ResolvableType
```

**Explanation:** Recursive type-tree rewriter inside `_resolve_substitutions_transitively` that tracks `visited` keys to prevent infinite loops on cyclic `TypeVar` chains. It follows `TypeVar`/`TypeVarTuple` entries in `substitutions`, resolves elements of `CollectionKind.ELEMENT_SEQUENCE` containers (splicing unpacked `Unpack[Ts]` tuples inline), unwraps `Unpack[...]` origins into concrete tuples when bound, and reconstructs parameterized generic aliases `origin[resolved_args]` only when at least one type argument changed.

**Parameters:**
- `current_type`: `ResolvableType`
- `visited`: `set[Any]`

**Returns:** `ResolvableType`

**Implementation Details:**
- Recursive implementation.
- Key calls: `tuple`, `_resolve_recursive`, `get_origin`, `isinstance`, `resolved_args.extend`, `resolved_args.append`, `get_args`, `resolved_items.extend`, `resolved_items.append`, `type(current_type)` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_resolve_substitutions_transitively` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SubClassSafeGeneric._resolve_base_origin_and_arguments`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L496-L515`](../../../../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py#L496-L515) (20 LOC)

```python
@classmethod
def _resolve_base_origin_and_arguments(cls, *, base: type) -> tuple[type | None, tuple[type, ...]]
```

**Explanation:** Resolve the origin and generic arguments for a base class.

**Parameters:**
- `base`: `type` — The base to resolve.

**Returns:** `tuple[type | None, tuple[type, ...]]` — A tuple of the origin class and its generic arguments.

**Implementation Details:**
- Key calls: `isclass`, `get_args`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:260 (SubClassSafeGeneric._get_generic_type_substitutions)`
