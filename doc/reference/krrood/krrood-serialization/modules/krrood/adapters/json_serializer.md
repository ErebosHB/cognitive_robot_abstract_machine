[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.json_serializer`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py) (1079 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 30 classes, 5 top-level functions, 49 total functions/methods (48 active, 1 test-only, 0 unreferenced)

## Overview

Core polymorphic JSON serialization engine for CRAM, exposing top-level `to_json()` and `from_json()` functions, the `SubclassJSONSerializer` mixin, the `JSONSerializableTypeRegistry` singleton, `ExternalClassJSONSerializer[T]` extension hook, `ReferenceWriter[ReferencedType]`, shallow diffing (`JSONAttributeDiff`, `shallow_diff_json`), and built-in external serializers (`DataclassJSONSerializer`, `DictJSONSerializer`, `EnumJSONSerializer`, `ClassJSONSerializer`, `UUIDJSONSerializer`, `TimedeltaJSONSerializer`, `TimezoneJSONSerializer`, `PurePathJSONSerializer`, `RangeJSONSerializer`, `SliceJSONSerializer`, `PatternJSONSerializer`, `ExceptionJSONSerializer`, `NumpyNDarrayJSONSerializer`, `NumpyFloatJSONSerializer`).

> **Module docstring:** Converts objects and the types they hold to and from JSON.

## Contents

- **Top-Level Functions:** [`resolve_class_from_full_name`](#resolve_class_from_full_name), [`from_json`](#from_json), [`to_json`](#to_json), [`shallow_diff_json`](#shallow_diff_json), [`_compute_attribute_diff`](#_compute_attribute_diff)
- **Classes:** [`JSONSerializableTypeRegistry`](#class-jsonserializabletyperegistry) (2 methods), [`SubclassJSONSerializer`](#class-subclassjsonserializer) (5 methods), [`AttributeDiffJSONKey`](#class-attributediffjsonkey) (0 methods), [`JSONAttributeDiff`](#class-jsonattributediff) (3 methods), [`ExternalClassJSONSerializer`](#class-externalclassjsonserializer) (3 methods), [`ReferenceWriter`](#class-referencewriter) (2 methods), [`UUIDJSONKey`](#class-uuidjsonkey) (0 methods), [`UUIDJSONSerializer`](#class-uuidjsonserializer) (2 methods), [`TimedeltaJSONKey`](#class-timedeltajsonkey) (0 methods), [`TimedeltaJSONSerializer`](#class-timedeltajsonserializer) (2 methods), [`TimezoneJSONKey`](#class-timezonejsonkey) (0 methods), [`TimezoneJSONSerializer`](#class-timezonejsonserializer) (2 methods), [`PurePathJSONKey`](#class-purepathjsonkey) (0 methods), [`PurePathJSONSerializer`](#class-purepathjsonserializer) (2 methods), [`RangeJSONKey`](#class-rangejsonkey) (0 methods), [`RangeJSONSerializer`](#class-rangejsonserializer) (2 methods), [`SliceJSONSerializer`](#class-slicejsonserializer) (2 methods), [`DictJSONSerializer`](#class-dictjsonserializer) (2 methods), [`PatternJSONKey`](#class-patternjsonkey) (0 methods), [`PatternJSONSerializer`](#class-patternjsonserializer) (2 methods), [`ClassJSONSerializer`](#class-classjsonserializer) (2 methods), [`EnumJSONKey`](#class-enumjsonkey) (0 methods), [`EnumJSONSerializer`](#class-enumjsonserializer) (2 methods), [`ExceptionJSONKey`](#class-exceptionjsonkey) (0 methods), [`ExceptionJSONSerializer`](#class-exceptionjsonserializer) (2 methods), [`NumpyArrayJSONKey`](#class-numpyarrayjsonkey) (0 methods), [`NumpyNDarrayJSONSerializer`](#class-numpyndarrayjsonserializer) (2 methods), [`DataclassJSONSerializer`](#class-dataclassjsonserializer) (3 methods), [`NumpyFloatJSONKey`](#class-numpyfloatjsonkey) (0 methods), [`NumpyFloatJSONSerializer`](#class-numpyfloatjsonserializer) (2 methods)

## Top-Level Functions

### `resolve_class_from_full_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L61-L87`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L61-L87) (27 LOC)

```python
def resolve_class_from_full_name(fully_qualified_class_name: str) -> type
```

**Explanation:** Delegates resolution of a dotted `"module.ClassName"` string to `krrood.utils.resolve_class_from_full_name` and translates low-level Python import errors into domain-specific `JSONSerializationError` subclasses: `ValueError` becomes `InvalidTypeFormatError`, `ModuleNotFoundError` becomes `UnknownModuleError`, and `AttributeError` becomes `ClassNotFoundError`. Used by `SubclassJSONSerializer.from_json` and `DataclassJSONSerializer.from_json` to dynamically reconstruct target classes and collection types.

**Contract (Docstring):** Import and return the class named by a fully qualified name of the form
`"module.submodule.ClassName"`, as written by
`krrood.utils.get_full_class_name`.

Delegates the resolution itself to `krrood.utils.resolve_class_from_full_name`
(also used by `krrood.ormatic.custom_types.TypeType`) and translates its
failures into the JSON-specific exceptions callers of this module expect.

**Parameters:**
- `fully_qualified_class_name`: `str` — The fully qualified class name.

**Returns:** `type` — The resolved class.

**Implementation Details:**
- Key calls: `_resolve_class_from_full_name`, `InvalidTypeFormatError`, `fully_qualified_class_name.rsplit`, `UnknownModuleError`, `ClassNotFoundError`
- Raises: `ClassNotFoundError`; `InvalidTypeFormatError`; `UnknownModuleError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:200 (SubclassJSONSerializer.from_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:1027 (DataclassJSONSerializer.from_json)`

### `from_json`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L252-L259`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L252-L259) (8 LOC)

```python
def from_json(data: dict[str, Any], **kwargs) -> SubclassJSONSerializer | Any
```

**Explanation:** Top-level deserialization entry point that delegates directly to `SubclassJSONSerializer.from_json(data=data, **kwargs)`. It is the single most-called cross-package function in `krrood` (`96` cross-package production call sites across `coraplex`, `cramph`, `giskardpy`, `robokudo`, `semantic_digital_twin`, and `domain_models`), handling scalars, sequences, `SubclassJSONSerializer` subclasses, dataclasses, and registered external types uniformly.

**Contract (Docstring):** Deserialize a JSON dict to an object.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON string
- `**kwargs`

**Returns:** `SubclassJSONSerializer | Any` — The deserialized object

**Implementation Details:**
- Key calls: `SubclassJSONSerializer.from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (96 sites) (cross-pkg: 96, intra-pkg: 29, dynamic: 0, tests: 166)
- Cross-package callers: `coraplex/src/coraplex/perception.py:140 (PerceptionQuery._from_json)`, `coraplex/src/coraplex/perception.py:139 (PerceptionQuery._from_json)`, `coraplex/src/coraplex/perception.py:138 (PerceptionQuery._from_json)`, `coraplex/src/coraplex/training_environments/training_environment.py:297 (MoveToReachTrainingEnvironment.setup_backend_from_path)`, `cramph/src/cramph/node.py:1316 (StatechartNode._from_json)`, `cramph/src/cramph/node.py:1313 (StatechartNode._from_json)` (+90 more)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:139 (create_engine)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:573 (EdgeMarkedGraph._from_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:572 (EdgeMarkedGraph._from_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:37 (ProbabilisticModelWrapper.load_context)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:635 (JointProbabilityTree._from_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:671 (JointProbabilityTree._from_json)` (+23 more)
- Test references: `test/coraplex_test/test_perception.py:986 (test_perception_task_survives_a_json_round_trip)`, `test/coraplex_test/test_plan/test_plan_statechart.py:336 (test_an_underspecified_node_is_sent_as_a_node_choosing_its_child)`, `test/cramph_test/test_statechart/test_node_ownership.py:185 (test_the_structure_owner_survives_a_trip_through_json)`, `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:55 (read_node)`, `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:183 (test_the_class_of_a_node_another_framework_ticks_is_never_imported)` (+161 more)

### `to_json`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L262-L301`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L262-L301) (40 LOC)

```python
def to_json(obj: SubclassJSONSerializer | Any, **kwargs) -> JSON_RETURN_TYPE
```

**Explanation:** Top-level recursive JSON serialization entry point (`89` cross-package production call sites). It evaluates dispatch rules in strict precedence order: pass-through dicts that already contain `JSONField.TYPE`, `enum.Enum` via `EnumJSONSerializer` (checked before scalars so `IntEnum`/`StrEnum` keep their enum type), `LeafKind.JSON_SCALAR` literals, `CollectionKind.ELEMENT_SEQUENCE` sequences mapped recursively, matching `ReferenceWriter` context hooks from `kwargs`, `SubclassJSONSerializer.to_json`, Python class objects via `ClassJSONSerializer`, and finally the external serializer resolved by `JSONSerializableTypeRegistry`.

**Contract (Docstring):** Serialize an object to a JSON dict.

**Parameters:**
- `obj`: `SubclassJSONSerializer | Any` — The object to convert to json
- `**kwargs` — Keyword arguments handed on to every nested `to_json` call, for example a `ReferenceWriter`.

**Returns:** `JSON_RETURN_TYPE` — The JSON string

**Implementation Details:**
- Recursive implementation.
- Key calls: `registered_json_serializer.to_json`, `JSONSerializableTypeRegistry().get_external_serializer`, `JSONSerializableTypeRegistry`, `type`, `inspect.isclass`, `ClassJSONSerializer.to_json`, `isinstance`, `obj.to_json`, `reference_writer.write_reference`, `ReferenceWriter.find_for` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (89 sites) (cross-pkg: 89, intra-pkg: 27, dynamic: 0, tests: 177)
- Cross-package callers: `coraplex/src/coraplex/perception.py:128 (PerceptionQuery.to_json)`, `coraplex/src/coraplex/perception.py:129 (PerceptionQuery.to_json)`, `coraplex/src/coraplex/perception.py:130 (PerceptionQuery.to_json)`, `cramph/src/cramph/statechart.py:1141 (Statechart.nodes_from_to_json)`, `cramph/src/cramph/statechart_changes.py:257 (NodeAddition.to_json)`, `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:177 (TopicSynchronizer.publish)` (+83 more)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:138 (create_engine)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:561 (EdgeMarkedGraph.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:560 (EdgeMarkedGraph.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:619 (JointProbabilityTree.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:629 (JointProbabilityTree.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:124 (PartLearningMethods.to_json)` (+21 more)
- Test references: `test/coraplex_test/test_perception.py:986 (test_perception_task_survives_a_json_round_trip)`, `test/coraplex_test/test_plan/test_plan_statechart.py:336 (test_an_underspecified_node_is_sent_as_a_node_choosing_its_child)`, `test/cramph_test/test_statechart/test_json_parsing.py:632 (test_node_state_variable_is_not_json_serializable)`, `test/cramph_test/test_statechart/test_node_ownership.py:186 (test_the_structure_owner_survives_a_trip_through_json)`, `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:56 (read_node)` (+172 more)

### `shallow_diff_json`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L385-L405`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L385-L405) (21 LOC)

```python
def shallow_diff_json(original_json: dict[str, Any], new_json: dict[str, Any], **kwargs) -> list[JSONAttributeDiff]
```

**Explanation:** Computes a list of `JSONAttributeDiff` objects representing the shallow top-level differences needed to transform `original_json` into `new_json`. Takes the union of keys from both dictionaries and collects non-`None` results from `_compute_attribute_diff` for each key, used for incremental state synchronization.

**Contract (Docstring):** Create a shallow diff between two JSON dicts.

Result describes the changes that need to be applied to first json to get second
json.

**Parameters:**
- `original_json`: `dict[str, Any]` — The original JSON dict.
- `new_json`: `dict[str, Any]` — The new JSON dict.
- `**kwargs`

**Returns:** `list[JSONAttributeDiff]` — List of JSONAttributeDiff describing the changes that need to be applied to first json to get second json.

**Implementation Details:**
- Key calls: `_compute_attribute_diff`, `original_json.keys`, `new_json.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 7)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:872 (synchronized_attribute_modification.wrapper)`
- Test references: `test/krrood_test/test_utils/test_json_serializer.py:347 (test_shallow_diff_json)`, `test/krrood_test/test_utils/test_json_serializer.py:375 (test_update_from_json_diff)`, `test/krrood_test/test_utils/test_json_serializer.py:391 (test_shallow_diff_json_nested)`, `test/krrood_test/test_utils/test_json_serializer.py:694 (TestListDiffWithRepeatedItems.test_diff_records_an_item_added_again)`, `test/krrood_test/test_utils/test_json_serializer.py:705 (TestListDiffWithRepeatedItems.test_update_appends_an_item_added_again)` (+2 more)

### `_compute_attribute_diff`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L408-L443`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L408-L443) (36 LOC)

```python
def _compute_attribute_diff(original_json: Any, new_json: Any, key: str, **kwargs) -> JSONAttributeDiff | None
```

**Explanation:** Compares `original_json.get(key)` and `new_json.get(key)` to produce a `JSONAttributeDiff` or `None` when unchanged. For non-sequence values, it emits a single-element removal/addition pair if unequal; for `CollectionKind.ELEMENT_SEQUENCE` values, it computes a multiset difference by removing matched items one-for-one from a copy of `original_values` and collecting unmatched `new_values` as additions.

**Contract (Docstring):** Compute the attribute diff for a single key between two JSON dicts.

**Parameters:**
- `original_json`: `Any` — The original JSON dict.
- `new_json`: `Any` — The new JSON dict.
- `key`: `str` — The key to compute the diff for. :return JSONAttributeDiff describing the changes that need to be applied to first json to get second json for a specific key.
- `**kwargs`

**Returns:** `JSONAttributeDiff | None`

**Implementation Details:**
- Key calls: `JSONAttributeDiff`, `remove.remove`, `add.append`, `list`, `isinstance`, `new_json.get`, `original_json.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:402 (shallow_diff_json)`

## Classes

### Class `JSONSerializableTypeRegistry`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L91-L145`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L91-L145) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 7 test

Singleton registry for custom serializers and deserializers.

Use this registry when you need to add custom JSON serialization/deserialization
logic for a type where you cannot control its inheritance.

#### `JSONSerializableTypeRegistry.get_external_serializer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L99-L129`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L99-L129) (31 LOC)

```python
def get_external_serializer(self, *, clazz: type) -> type[ExternalClassJSONSerializer]
```

**Explanation:** Finds the `ExternalClassJSONSerializer` subclass responsible for `clazz`. It short-circuits `enum.Enum` subclasses to `EnumJSONSerializer`, otherwise iterates `recursive_subclasses(ExternalClassJSONSerializer)` checking `matches_generic_type(clazz=clazz)` for an immediate match (such as exact generic type equality or `DataclassJSONSerializer`'s `is_dataclass` check) while tracking `shortest_inheritance_path_length(clazz, subclass.original_class())`; if no direct match exists, it returns the closest superclass serializer or raises `ClassNotSerializableError`.

**Contract (Docstring):** Get the external serializer for the given class.

This returns the serializer of the closest superclass if no direct match is
found.

**Parameters:**
- `clazz`: `type` — The class to get the serializer for.

**Returns:** `type[ExternalClassJSONSerializer]` — The serializer class.

**Implementation Details:**
- Key calls: `ClassNotSerializableError`, `min`, `recursive_subclasses`, `subclass.matches_generic_type`, `shortest_inheritance_path_length`, `subclass.original_class`, `issubclass`
- Raises: `ClassNotSerializableError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:209 (SubclassJSONSerializer.from_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:297 (to_json)`
- Test references: `test/krrood_test/dataset/subclass_serializer_lookup.py:14 (<module>)`, `test/krrood_test/test_utils/test_sparse_array_json_serializer.py:29 (test_importing_the_module_registers_the_serializer_of_each_sparse_format)`, `test/krrood_test/test_utils/test_sparse_array_json_serializer.py:32 (test_importing_the_module_registers_the_serializer_of_each_sparse_format)`

#### `JSONSerializableTypeRegistry.has_type_specific_serializer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L131-L145`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L131-L145) (15 LOC)

```python
def has_type_specific_serializer(self, *, clazz: type) -> bool
```

**Explanation:** Whether a serializer is registered for the class or one of its superclasses.

Serializers that match classes by their shape, such as the one for any dataclass,
do not count.

**Parameters:**
- `clazz`: `type` — The class to check.

**Returns:** `bool` — True if a serializer is registered for the class hierarchy.

**Implementation Details:**
- Key calls: `inspect.isclass`, `any`, `serializer.original_class`, `issubclass`, `recursive_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:149 (FieldToStore.has_json_serializer)`
- Test references: `test/krrood_test/test_utils/test_json_serializer.py:664 (test_type_with_its_own_serializer_is_recognised)`, `test/krrood_test/test_utils/test_json_serializer.py:681 (test_type_without_its_own_serializer_is_not_recognised)`

### Class `SubclassJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L148-L249`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L148-L249) | **Class references:** 50 prod, 20 test

Class for automatic (de)serialization of subclasses using importlib.

Stores the fully qualified class name in
`krrood.adapters.json_field.JSONField.TYPE` during serialization and imports
that class during deserialization.

#### `SubclassJSONSerializer.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L157-L163`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L157-L163) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Base serialization method returning `{JSONField.TYPE: get_full_class_name(self.__class__)}`. Concrete subclasses across `coraplex`, `cramph`, `semantic_digital_twin`, `giskardpy`, and `krrood` call `super().to_json(**kwargs)` (`34` cross-package production sites) and merge their domain-specific serialized fields into the returned dictionary.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Key calls: `get_full_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (34 sites) (cross-pkg: 34, intra-pkg: 14, dynamic: 10, tests: 26)
- Overridden by: `coraplex.perception.PerceptionQuery.to_json`, `cramph.node.TransitionCondition.to_json`, `cramph.node.StatechartNode.to_json`, `cramph.state.State.to_json`, `cramph.statechart.Statechart.to_json`, `cramph.statechart_changes.ChangeOfNode.to_json`, `cramph.statechart_changes.NodeAddition.to_json`, `cramph.statechart_changes.ChangeNamingChildren.to_json` (+50 more)
- Cross-package callers: `coraplex/src/coraplex/perception.py:127 (PerceptionQuery.to_json)`, `cramph/src/cramph/node.py:369 (TransitionCondition.to_json)`, `cramph/src/cramph/state.py:170 (State.to_json)`, `cramph/src/cramph/statechart.py:1115 (Statechart.to_json)`, `cramph/src/cramph/statechart_changes.py:219 (ChangeOfNode.to_json)`, `cramph/src/cramph/statechart_changes.py:256 (NodeAddition.to_json)` (+28 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:315 (SerializationRules)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:617 (JointProbabilityTree.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:120 (PartLearningMethods.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:465 (LeafUnit.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1939 (ProbabilisticCircuit.to_json)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:153 (SimpleInterval.to_json)` (+8 more)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:71 (TestRotationMatrix.test_expression_with_structural_zeros_is_written_the_same_after_a_round_trip)`, `test/krrood_test/dataset/example_classes.py:652 (JSONSerializableClass.to_json)`, `test/krrood_test/dataset/example_classes.py:686 (GenericJSONSerializableClass.to_json)`, `test/krrood_test/dataset/referenced_objects.py:58 (ReaderOwnedElementReference.to_json)`, `test/krrood_test/dataset/referenced_objects.py:74 (ReaderOwnedElementReferenceWriter.write_reference)` (+21 more)

#### `SubclassJSONSerializer._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L166-L178`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L166-L178) (13 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `coraplex.perception.PerceptionQuery._from_json`, `cramph.node.TransitionCondition._from_json`, `cramph.node.StatechartNode._from_json`, `cramph.state.State._from_json`, `cramph.statechart.Statechart._from_json`, `cramph.statechart_changes.ChangeOfNode._from_json`, `cramph.statechart_changes.NodeAddition._from_json`, `cramph.statechart_changes.ChangeNamingChildren._from_json` (+53 more)
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:206 (SubclassJSONSerializer.from_json)`

#### `SubclassJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L181-L214`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L181-L214) (34 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Polymorphic deserialization dispatcher that passes through `LeafKind.JSON_SCALAR` primitives and recursively maps `CollectionKind.ELEMENT_SEQUENCE` containers via `from_json`. For dictionaries, it reads `JSONField.TYPE` (raising `MissingTypeError` if absent), resolves the target class with `resolve_class_from_full_name`, and dispatches to `ClassJSONSerializer.from_json` when `JSONField.IS_CLASS` is set, to `target_cls._from_json` if `target_cls` subclasses `SubclassJSONSerializer`, or else to the external serializer from `JSONSerializableTypeRegistry().get_external_serializer(clazz=target_cls)`.

**Contract (Docstring):** Create the correct instanceof the subclass from a json dict.

**Parameters:**
- `data`: `dict[str, Any]` — The json dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The correct instance of the subclass

**Implementation Details:**
- Recursive implementation.
- Key calls: `external_json_deserializer.from_json`, `JSONSerializableTypeRegistry().get_external_serializer`, `JSONSerializableTypeRegistry`, `issubclass`, `target_cls._from_json`, `data.get`, `ClassJSONSerializer.from_json`, `resolve_class_from_full_name`, `MissingTypeError`, `isinstance` (+1 more)
- Raises: `MissingTypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (12 sites) (cross-pkg: 12, intra-pkg: 9, dynamic: 1, tests: 94)
- Cross-package callers: `cramph/src/cramph/orm/model.py:157 (StatechartMapping.to_domain_object)`, `cramph/src/cramph/reported_statechart.py:291 (ReportedStatechart.take_over)`, `cramph/src/cramph/statechart.py:608 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart.py:1218 (Statechart._register_nodes_from_json)`, `cramph/src/cramph/statechart_changes.py:453 (ConditionChange._from_json)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:333 (BenchmarkMultiRun._measure_in_subprocess)` (+6 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:316 (SerializationRules)`, `krrood/krrood-probabilistic-models/scripts/start_gui.py:31 (main)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:142 (ModelController.load_model_from_json_file)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:231 (SimpleEvent._from_json)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:246 (SimpleEvent.from_json_given_variables)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:377 (AbstractCompositeSet._from_json)` (+3 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:668 (test_an_action_is_sent_with_its_collision_allowances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2393 (test_a_carry_runs_where_the_statechart_was_received)`, `test/coraplex_test/test_perception.py:1072 (test_perception_task_survives_a_chart_round_trip)`, `test/coraplex_test/test_plan/test_plan_statechart.py:532 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:561 (test_an_expanded_action_is_received_with_the_steps_it_runs)` (+89 more)

#### `SubclassJSONSerializer.update_from_json_diff`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L216-L227`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L216-L227) (12 LOC)

```python
def update_from_json_diff(self, *, diffs: list[JSONAttributeDiff], **kwargs) -> None
```

**Explanation:** Update the current object from a list of shallow diffs.

**Parameters:**
- `diffs`: `list[JSONAttributeDiff]` — The shallow diffs to apply.
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._apply_diff`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_utils/test_json_serializer.py:377 (test_update_from_json_diff)`, `test/krrood_test/test_utils/test_json_serializer.py:705 (TestListDiffWithRepeatedItems.test_update_appends_an_item_added_again)`, `test/krrood_test/test_utils/test_json_serializer.py:714 (TestListDiffWithRepeatedItems.test_update_removes_the_last_occurrence_of_a_removed_item)`

#### `SubclassJSONSerializer._apply_diff`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L229-L249`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L229-L249) (21 LOC)

```python
def _apply_diff(self, *, diff: JSONAttributeDiff, **kwargs) -> None
```

**Explanation:** Apply a single diff to the current object.

**Parameters:**
- `diff`: `JSONAttributeDiff` — The diff to apply.
- `**kwargs`

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `diff.apply_to_list`, `from_json`, `setattr`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:227 (SubclassJSONSerializer.update_from_json_diff)`

### Class `AttributeDiffJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L304-L322`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L304-L322) | **Bases:** `enum.StrEnum` | **Class references:** 6 prod, 0 test

The keys of the JSON a shallow attribute diff is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JSONAttributeDiff`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L326-L382`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L326-L382) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 12 test

A class representing a shallow diff for JSON-serializable keyword arguments.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_name` | `str` | `field(kw_only=True)` | The name of the attribute that has changed. |
| `added_values` | `list[JSONData]` | `field(default_factory=list)` | The items that have been added to the attribute, appended at its end. |
| `removed_values` | `list[JSONData]` | `field(default_factory=list)` | The items that have been removed from the attribute, each taking out its last equal occurrence. |

#### `JSONAttributeDiff.apply_to_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L347-L366`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L347-L366) (20 LOC)

```python
def apply_to_list(self, *, items: list[Any], removed_items: list[Any], added_items: list[Any]) -> None
```

**Explanation:** Mutates `items` in place to apply a list-level diff: for each `removed_item` in `removed_items`, it finds all equal indices and deletes the last matching occurrence (no-op if absent), then appends all `added_items` via `items.extend(added_items)`. Used by `SubclassJSONSerializer._apply_diff` and synchronization consumers (`krrood_synchronization` / `cramph`) to patch list attributes incrementally.

**Contract (Docstring):** Applies the diff to a list, given its removed and added values as objects.

Each removed item takes out its last equal occurrence and is skipped if the list
does not contain it. Added items are appended.

**Parameters:**
- `items`: `list[Any]` — The list to change.
- `removed_items`: `list[Any]` — The deserialized `removed_values`.
- `added_items`: `list[Any]` — The deserialized `added_values`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `items.extend`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:804 (AttributeUpdateModification._apply_to_list)`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:237 (SubclassJSONSerializer._apply_diff)`

#### `JSONAttributeDiff.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L368-L374`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L368-L374) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes the diff record into a JSON dictionary containing `JSONField.TYPE` plus `attribute_name`, `removed_values`, and `added_values` (using `AttributeDiffJSONKey` keys). Leaves `removed_values` and `added_values` as their raw `JSONData` payloads without double-encoding.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Key calls: `get_full_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 19)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:715 (SetDofHasHardwareInterface.to_json)`
- Test references: `test/krrood_test/test_utils/test_json_serializer.py:49 (Animal.to_json)`, `test/krrood_test/test_utils/test_json_serializer.py:77 (Dog.to_json)`, `test/krrood_test/test_utils/test_json_serializer.py:104 (Bulldog.to_json)`, `test/krrood_test/test_utils/test_json_serializer.py:131 (Cat.to_json)`, `test/krrood_test/test_utils/test_json_serializer.py:154 (ClassThatNeedsKWARGS.to_json)` (+14 more)

#### `JSONAttributeDiff._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L377-L382`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L377-L382) (6 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:206 (SubclassJSONSerializer.from_json)`

### Class `ExternalClassJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L450-L489`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L450-L489) | **Bases:** `HasGeneric[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 34 prod, 2 test

ABC for all added JSON de/serializers that are outside the control of your classes.

Create a new subclass of this class pointing to your original class whenever you
can't change its inheritance path to `SubclassJSONSerializer`.

#### `ExternalClassJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L459-L467`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L459-L467) (9 LOC)

```python
@classmethod
def to_json(cls, *, instance: Any, **kwargs) -> dict[str, Any]
```

**Explanation:** Convert an object to a JSON serializable dictionary.

**Parameters:**
- `instance`: `Any` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.array_types.BackendArrayJSONSerializer.to_json`, `krrood.adapters.json_serializer.UUIDJSONSerializer.to_json`, `krrood.adapters.json_serializer.TimedeltaJSONSerializer.to_json`, `krrood.adapters.json_serializer.TimezoneJSONSerializer.to_json`, `krrood.adapters.json_serializer.PurePathJSONSerializer.to_json`, `krrood.adapters.json_serializer.RangeJSONSerializer.to_json`, `krrood.adapters.json_serializer.SliceJSONSerializer.to_json`, `krrood.adapters.json_serializer.DictJSONSerializer.to_json` (+15 more)
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `ExternalClassJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L470-L478`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L470-L478) (9 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[T], **kwargs) -> Any
```

**Explanation:** Create a class instance from a JSON serializable dictionary.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[T]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `Any` — The instantiated class object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.array_types.BackendArrayJSONSerializer.from_json`, `krrood.adapters.json_serializer.UUIDJSONSerializer.from_json`, `krrood.adapters.json_serializer.TimedeltaJSONSerializer.from_json`, `krrood.adapters.json_serializer.TimezoneJSONSerializer.from_json`, `krrood.adapters.json_serializer.PurePathJSONSerializer.from_json`, `krrood.adapters.json_serializer.RangeJSONSerializer.from_json`, `krrood.adapters.json_serializer.SliceJSONSerializer.from_json`, `krrood.adapters.json_serializer.DictJSONSerializer.from_json` (+15 more)
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

#### `ExternalClassJSONSerializer.matches_generic_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L481-L489`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L481-L489) (9 LOC)

```python
@classmethod
def matches_generic_type(cls, *, clazz: type) -> bool
```

**Explanation:** Determines if the provided class type matches the original class type.

**Parameters:**
- `clazz`: `type` — The class type to compare against the original class type.

**Returns:** `bool` — A boolean value indicating whether the provided class type matches the original class type.

**Implementation Details:**
- Key calls: `cls.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.adapters.json_serializer.DataclassJSONSerializer.matches_generic_type`, `semantic_digital_twin.adapters.multi_sim.MujocoEnumJSONSerializer.matches_generic_type`, `semantic_digital_twin.adapters.ros.ros_msg_serializer.Ros2MessageJSONSerializer.matches_generic_type`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:117 (JSONSerializableTypeRegistry.get_external_serializer)`

### Class `ReferenceWriter`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L496-L527`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L496-L527) | **Bases:** `SerializationKeywordArgument`, `HasGeneric[ReferencedType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Writes the objects of the type it is bound to as references, because whoever reads
the document already has them.

Passed through the keyword arguments of `to_json`, it replaces such an object with
its reference wherever the object sits in the document.

#### `ReferenceWriter.find_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L506-L520`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L506-L520) (15 LOC)

```python
@classmethod
def find_for(cls, *, obj: Any, to_json_kwargs: dict[str, Any]) -> ReferenceWriter | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `obj`: `Any` — The object about to be serialized.
- `to_json_kwargs`: `dict[str, Any]` — The keyword arguments of the `to_json` call.

**Returns:** `ReferenceWriter | None` — The reference writer among the keyword arguments that writes the object as a reference, if there is one.

**Implementation Details:**
- Key calls: `to_json_kwargs.values`, `isinstance`, `value.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:287 (to_json)`
- Test references: `test/krrood_test/test_utils/test_reference_writer.py:75 (test_a_reference_writer_is_found_only_for_its_referenced_type)`, `test/krrood_test/test_utils/test_reference_writer.py:77 (test_a_reference_writer_is_found_only_for_its_referenced_type)`

#### `ReferenceWriter.write_reference`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L523-L527`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L523-L527) (5 LOC)

```python
@abstractmethod
def write_reference(self, *, obj: ReferencedType) -> dict[str, Any]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `obj`: `ReferencedType` — The object to refer to.

**Returns:** `dict[str, Any]` — The JSON the document holds in place of the object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.world_description.world_entity.WorldEntityReferenceWriter.write_reference`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:289 (to_json)`
- Test references: `test/krrood_test/test_utils/test_reference_writer.py:39 (test_a_referenced_object_is_written_as_its_reference)`

### Class `UUIDJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L530-L538`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L530-L538) | **Bases:** `enum.StrEnum` | **Class references:** 2 prod, 0 test

The keys of the JSON a UUID is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UUIDJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L542-L554`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L542-L554) | **Bases:** `ExternalClassJSONSerializer[uuid.UUID]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

#### `UUIDJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L544-L548`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L544-L548) (5 LOC)

```python
@classmethod
def to_json(cls, *, instance: uuid.UUID, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `uuid.UUID` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `UUIDJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L551-L554`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L551-L554) (4 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[uuid.UUID], **kwargs) -> uuid.UUID
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[uuid.UUID]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `uuid.UUID` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `TimedeltaJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L557-L575`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L557-L575) | **Bases:** `enum.StrEnum` | **Class references:** 6 prod, 0 test

The keys of the JSON a duration is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TimedeltaJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L579-L604`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L579-L604) | **Bases:** `ExternalClassJSONSerializer[timedelta]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

External JSON serializer for durations.

Stored as the three components a duration normalises itself to, so a value survives
the round trip exactly rather than through a float of seconds.

#### `TimedeltaJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L588-L594`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L588-L594) (7 LOC)

```python
@classmethod
def to_json(cls, *, instance: timedelta, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `timedelta` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `TimedeltaJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L597-L604`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L597-L604) (8 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[timedelta], **kwargs) -> timedelta
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[timedelta]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `timedelta` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `TimezoneJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L607-L620`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L607-L620) | **Bases:** `enum.StrEnum` | **Class references:** 4 prod, 0 test

The keys of the JSON a fixed-offset timezone is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TimezoneJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L624-L647`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L624-L647) | **Bases:** `ExternalClassJSONSerializer[timezone]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

External JSON serializer for fixed-offset timezones, which keeps the name they were
created with.

#### `TimezoneJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L631-L637`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L631-L637) (7 LOC)

```python
@classmethod
def to_json(cls, *, instance: timezone, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `timezone` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_full_class_name`, `type`, `to_json`, `instance.__getinitargs__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `TimezoneJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L640-L647`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L640-L647) (8 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[timezone], **kwargs) -> timezone
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[timezone]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `timezone` — The instantiated class object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `clazz`, `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `PurePathJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L650-L658`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L650-L658) | **Bases:** `enum.StrEnum` | **Class references:** 2 prod, 0 test

The keys of the JSON a path is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PurePathJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L662-L678`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L662-L678) | **Bases:** `ExternalClassJSONSerializer[pathlib.PurePath]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

External JSON serializer for paths of any flavour.

#### `PurePathJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L668-L672`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L668-L672) (5 LOC)

```python
@classmethod
def to_json(cls, *, instance: pathlib.PurePath, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `pathlib.PurePath` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `PurePathJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L675-L678`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L675-L678) (4 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[pathlib.PurePath], **kwargs) -> pathlib.PurePath
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[pathlib.PurePath]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `pathlib.PurePath` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `RangeJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L681-L699`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L681-L699) | **Bases:** `enum.StrEnum` | **Class references:** 10 prod, 0 test

The keys of the JSON a range or slice is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RangeJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L703-L721`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L703-L721) | **Bases:** `ExternalClassJSONSerializer[range]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

External JSON serializer for ranges of integers.

#### `RangeJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L709-L715`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L709-L715) (7 LOC)

```python
@classmethod
def to_json(cls, *, instance: range, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `range` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `RangeJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L718-L721`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L718-L721) (4 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[range], **kwargs) -> range
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[range]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `range` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `SliceJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L725-L746`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L725-L746) | **Bases:** `ExternalClassJSONSerializer[slice]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

External JSON serializer for slices, whose bounds are serialized with
`to_json`.

#### `SliceJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L732-L738`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L732-L738) (7 LOC)

```python
@classmethod
def to_json(cls, *, instance: slice, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `slice` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_full_class_name`, `type`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `SliceJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L741-L746`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L741-L746) (6 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[slice], **kwargs) -> slice
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[slice]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `slice` — The instantiated class object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `clazz`, `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `DictJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L750-L786`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L750-L786) | **Bases:** `ExternalClassJSONSerializer[dict]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

External JSON serializer for dictionaries.

Keys and values are serialized with `to_json` as two lists in the
dictionary's order, so keys that a JSON object cannot hold, such as integers or
enum members, read back with their own type.

#### `DictJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L760-L769`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L760-L769) (10 LOC)

```python
@classmethod
def to_json(cls, *, instance: dict, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** `ExternalClassJSONSerializer.to_json` for a dictionary, whose keys and
values are written as two lists in its order.

**Parameters:**
- `instance`: `dict` — The object to convert.
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_full_class_name`, `type`, `to_json`, `instance.keys`, `instance.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `DictJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L772-L786`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L772-L786) (15 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[dict], **kwargs: Any) -> dict
```

**Explanation:** `ExternalClassJSONSerializer.from_json` for a dictionary written by
`to_json`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[dict]` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `dict` — The instantiated class object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `result.update`, `zip`, `from_json`, `clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:1036 (DataclassJSONSerializer.from_json)`

### Class `PatternJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L789-L802`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L789-L802) | **Bases:** `enum.StrEnum` | **Class references:** 3 prod, 0 test

The keys of the JSON a compiled regular expression is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PatternJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L806-L823`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L806-L823) | **Bases:** `ExternalClassJSONSerializer[re.Pattern]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

External JSON serializer for compiled regular expressions over text.

#### `PatternJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L812-L817`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L812-L817) (6 LOC)

```python
@classmethod
def to_json(cls, *, instance: re.Pattern, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `re.Pattern` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `PatternJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L820-L823`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L820-L823) (4 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[re.Pattern], **kwargs) -> re.Pattern
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[re.Pattern]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `re.Pattern` — The instantiated class object.

**Implementation Details:**
- Key calls: `re.compile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `ClassJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L827-L848`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L827-L848) | **Bases:** `ExternalClassJSONSerializer[None]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A class that provides mechanisms for serializing and deserializing Python classes to
and from JSON representations.

#### `ClassJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L834-L844`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L834-L844) (11 LOC)

```python
@classmethod
def to_json(cls, *, instance: type, **kwargs) -> dict[str, Any]
```

**Explanation:** This is a special case because we need to remember that the type of the class is
a class, not a type.

> **Note:** We can't do type(instance) because that often returns just `type`.

**Parameters:**
- `instance`: `type` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `inspect.isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:295 (to_json)`

#### `ClassJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L847-L848`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L847-L848) (2 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type, **kwargs) -> type
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `type` — The instantiated class object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:203 (SubclassJSONSerializer.from_json)`

### Class `EnumJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L851-L859`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L851-L859) | **Bases:** `enum.StrEnum` | **Class references:** 2 prod, 0 test

The keys of the JSON an enum member is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EnumJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L863-L875`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L863-L875) | **Bases:** `ExternalClassJSONSerializer[enum.Enum]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

#### `EnumJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L865-L869`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L865-L869) (5 LOC)

```python
@classmethod
def to_json(cls, *, instance: enum.Enum, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `enum.Enum` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:279 (to_json)`

#### `EnumJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L872-L875`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L872-L875) (4 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[enum.Enum], **kwargs) -> enum.Enum
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[enum.Enum]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `enum.Enum` — The instantiated class object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `ExceptionJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L878-L886`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L878-L886) | **Bases:** `enum.StrEnum` | **Class references:** 2 prod, 0 test

The keys of the JSON an exception is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExceptionJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L890-L902`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L890-L902) | **Bases:** `ExternalClassJSONSerializer[Exception]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

#### `ExceptionJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L892-L896`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L892-L896) (5 LOC)

```python
@classmethod
def to_json(cls, *, instance: Exception, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `Exception` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `ExceptionJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L899-L902`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L899-L902) (4 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[Exception], **kwargs) -> Exception
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[Exception]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `Exception` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`

### Class `NumpyArrayJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L905-L923`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L905-L923) | **Bases:** `enum.StrEnum` | **Class references:** 6 prod, 0 test

The keys of the JSON a numpy array is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyNDarrayJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L927-L960`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L927-L960) | **Bases:** `ExternalClassJSONSerializer[np.ndarray]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

External JSON serializer for numpy ndarrays, which keeps the elements as their raw
bytes, a fraction of the memory a list of Python numbers takes.

#### `NumpyNDarrayJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L934-L950`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L934-L950) (17 LOC)

```python
@classmethod
def to_json(cls, *, instance: np.ndarray, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `np.ndarray` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `list`, `base64.b64encode(np.require(instance, requirements='C')).decode`, `base64.b64encode`, `np.require`, `StructuredArraySerializationError`, `ObjectArraySerializationError`
- Raises: `ObjectArraySerializationError` (If the array holds Python objects.); `StructuredArraySerializationError` (If the array holds records.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:67 (BackendArrayJSONSerializer.to_json)`

#### `NumpyNDarrayJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L953-L960`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L953-L960) (8 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[np.ndarray], **kwargs) -> np.ndarray
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[np.ndarray]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `np.ndarray` — The instantiated class object.

**Implementation Details:**
- Key calls: `np.frombuffer(bytearray(base64.b64decode(data[NumpyArrayJSONKey.ELEMENTS])), dtype=data[NumpyArrayJSONKey.ELEMENT_TYPE])`, `np.frombuffer`, `bytearray`, `base64.b64decode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:79 (BackendArrayJSONSerializer.from_json)`

### Class `DataclassJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L964-L1050`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L964-L1050) | **Bases:** `ExternalClassJSONSerializer[None]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 24 prod, 15 test

Generic JSON serializer for dataclasses.

It creates a dict where all fields are serialized using the to_json function. A
`list`-like field (see `CollectionKind.ELEMENT_SEQUENCE`) always serializes as a JSON
object that also records its collection type as a fully qualified class name, so
`from_json` restores that same type on the way back rather than guessing or
defaulting to `list`. If this is not enough, you still need to implement a custom
serializer.

#### `DataclassJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L977-L991`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L977-L991) (15 LOC)

```python
@classmethod
def to_json(cls, *, instance: Any, **kwargs) -> dict[str, Any]
```

**Explanation:** Generic external serializer for arbitrary Python dataclasses (`matches_generic_type` checks `is_dataclass(clazz)`). It records `JSONField.TYPE`, discovers non-skipped dataclass fields with `DataclassOnlyIntrospector().discover(owner_cls=instance.__class__)`, wraps any `CollectionKind.ELEMENT_SEQUENCE` value in `{JSONField.COLLECTION_TYPE, JSONField.ITEMS}` to preserve concrete sequence types like `tuple` or `set`, and recursively serializes all other field values via `to_json(value, **kwargs)`.

**Inherited Contract (`krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

**Parameters:**
- `instance`: `Any` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Recursive implementation.
- Key calls: `introspector.discover`, `getattr`, `isinstance`, `get_full_class_name`, `type`, `to_json`, `DataclassOnlyIntrospector`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 2, dynamic: 1, tests: 22)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Cross-package callers: `cramph/src/cramph/node.py:1284 (StatechartNode.to_json)`, `cramph/src/cramph/node.py:1295 (StatechartNode.to_json)`, `domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:85 (MessageOrigin.to_json)`, `robokudo/src/robokudo/io/cas_view_codecs.py:534 (CameraObservationCodec.encode)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:335 (ReferencedWorldEntity.to_json)`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:312 (SerializationRules)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:559 (EdgeMarkedGraph.to_json)`
- Test references: `test/krrood_test/dataset/referenced_objects.py:32 (ReaderOwnedElement.to_json)`, `test/krrood_test/dataset/referenced_objects.py:58 (ReaderOwnedElementReference.to_json)`, `test/krrood_test/dataset/referenced_objects.py:74 (ReaderOwnedElementReferenceWriter.write_reference)`, `test/krrood_test/dataset/referenced_objects.py:105 (ElementHolderWithOwnSerialization.to_json)`, `test/krrood_test/dataset/shared_references.py:27 (KeyedElement.to_json)` (+17 more)

#### `DataclassJSONSerializer.matches_generic_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L994-L995`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L994-L995) (2 LOC)

```python
@classmethod
def matches_generic_type(cls, *, clazz: type) -> bool
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type`):** Determines if the provided class type matches the original class type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `clazz`: `type` — The class type to compare against the original class type.

**Returns:** `bool` — A boolean value indicating whether the provided class type matches the original class type.

**Implementation Details:**
- Key calls: `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:151 (FieldToStore.has_json_serializer)`

#### `DataclassJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L998-L1050`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L998-L1050) (53 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type, **kwargs: Any) -> Self
```

**Explanation:** Reconstructs a dataclass instance of `clazz` from a JSON dictionary by discovering fields via `DataclassOnlyIntrospector`. For each field present in `data`, it restores `{COLLECTION_TYPE, ITEMS}` envelopes by resolving and calling the recorded collection class, restores `{KEYS, VALUES}` dicts via `DictJSONSerializer.from_json`, or recurses with `from_json`; fields with `field_.init` are passed to `clazz(**init_args)` while `init=False` fields are applied afterward via `setattr`.

**Contract (Docstring):** `ExternalClassJSONSerializer.from_json` for a dataclass: a list-like field
restores its recorded collection class, and a dictionary field is read by
`DictJSONSerializer`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `Self` — The instantiated class object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `post_init_args.items`, `setattr`, `clazz`, `discovered_attributes.items`, `data.keys`, `isinstance`, `current_data.keys`, `from_json`, `resolve_class_from_full_name`, `collection_type` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 2, dynamic: 1, tests: 2)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Cross-package callers: `cramph/src/cramph/node.py:1317 (StatechartNode._from_json)`, `domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:92 (MessageOrigin._from_json)`, `robokudo/src/robokudo/io/cas_view_codecs.py:559 (CameraObservationCodec.decode_with_tracker)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:345 (ReferencedWorldEntity._from_json)`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:313 (SerializationRules)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:570 (EdgeMarkedGraph._from_json)`
- Test references: `test/krrood_test/dataset/referenced_objects.py:36 (ReaderOwnedElement._from_json)`, `test/krrood_test/dataset/shared_references.py:32 (KeyedElement._from_json)`

### Class `NumpyFloatJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L1053-L1061`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L1053-L1061) | **Bases:** `enum.StrEnum` | **Class references:** 2 prod, 0 test

The keys of the JSON a numpy float is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyFloatJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L1065-L1079`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L1065-L1079) | **Bases:** `ExternalClassJSONSerializer[np.float32]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

External JSON serializer for numpy floats.

#### `NumpyFloatJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L1071-L1075`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L1071-L1075) (5 LOC)

```python
@classmethod
def to_json(cls, *, instance: np.float32, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `np.float32` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:301 (to_json)`

#### `NumpyFloatJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L1078-L1079`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py#L1078-L1079) (2 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type, **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `Self` — The instantiated class object.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Polymorphic/dynamic production references: `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:212 (SubclassJSONSerializer.from_json)`
