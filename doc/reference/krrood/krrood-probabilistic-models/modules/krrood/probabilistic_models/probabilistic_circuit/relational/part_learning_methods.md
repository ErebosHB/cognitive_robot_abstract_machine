[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.relational.part_learning_methods`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py) (135 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Defines `PartLearningMethods`, a JSON-serializable (`SubclassJSONSerializer`) mapping from EQL `Attribute` access chains (normalized to dotted path strings such as `'floors.rooms'`) to `LearningMethod` instances for exchangeable parts of a relational circuit. Supports lazy deep-copying from a configurable `default` (defaulting to `JointProbabilityTree`), scoping to nested sub-parts via `of_part`, and strict validation via `NotAnAttributeAccessError` and `MissingPartLearningMethodError`.

> **Module docstring:** What the exchangeable parts of a relational circuit are fitted with, keyed by EQL
attribute accesses.

## Contents

- **Classes:** [`PartLearningMethods`](#class-partlearningmethods) (9 methods)

## Classes

### Class `PartLearningMethods`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L25-L135`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L25-L135) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 21 test

A defaultdict of learning methods keyed by attribute accesses from a variable of the
class of a relational circuit to its exchangeable parts, such as
`variable(SceneBuilding).floors.rooms`.

Every attribute access is stored under its path, such as `"floors.rooms"`, since
attribute accesses hash by identity and compare symbolically.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `default` | `LearningMethod \| None` | `field(default_factory=JointProbabilityTree)` | What a part without a learning method is fitted with, copied for every such part, or `None` to require a learning method for every part. |
| `methods_by_path` | `dict[str, LearningMethod]` | `field(init=False, default_factory=dict)` | The learning method of every part, keyed by its path. |

#### `PartLearningMethods.from_methods_and_default`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L47-L61`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L47-L61) (15 LOC)

```python
@classmethod
def from_methods_and_default(cls, methods: dict[Attribute, LearningMethod], default: LearningMethod | None) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `methods`: `dict[Attribute, LearningMethod]` — The learning methods of the parts.
- `default`: `LearningMethod | None` — What a part without a learning method is fitted with, or `None` to require a learning method for every part.

**Returns:** `Self` — The learning methods of the parts.

**Implementation Details:**
- Key calls: `methods.items`, `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:433 (test_fit_stratifies_an_exchangeable_parts_template_by_the_given_variable)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:503 (test_minimum_samples_per_leaf_reaches_an_exchangeable_parts_template)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:587 (_part_attribute_causal_circuit)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1449 (test_part_learning_methods_are_keyed_by_the_path_of_an_attribute_access)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1465 (test_part_learning_methods_survive_a_json_round_trip)` (+2 more)

#### `PartLearningMethods.path_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L64-L78`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L64-L78) (15 LOC)

```python
@staticmethod
def path_of(part: Attribute) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part`: `Attribute` — An attribute access on a variable.

**Returns:** `str` — The path of the attribute access.

**Implementation Details:**
- Key calls: `'.'.join`, `reversed`, `isinstance`, `NotAnAttributeAccessError`, `reversed_names.append`
- Raises: `NotAnAttributeAccessError` (If the part is not an attribute access on a variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:81 (PartLearningMethods.__getitem__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:84 (PartLearningMethods.__setitem__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:87 (PartLearningMethods.__contains__)`

#### `PartLearningMethods.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L80-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L80-L81) (2 LOC)

```python
def __getitem__(self, part: Attribute) -> LearningMethod
```

**Explanation:** Retrieves the `LearningMethod` registered for an EQL `Attribute` access `part` by converting `part` to its dotted path string via `path_of` and delegating to `method_of_path`. Lazily deep-copies `self.default` if the path has not been configured explicitly, or raises `MissingPartLearningMethodError` when `default` is `None`.

**Parameters:**
- `part`: `Attribute`

**Returns:** `LearningMethod`

**Implementation Details:**
- Key calls: `self.method_of_path`, `self.path_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartLearningMethods.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L83-L84`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L83-L84) (2 LOC)

```python
def __setitem__(self, part: Attribute, method: LearningMethod)
```

**Explanation:** Associates a `LearningMethod` with an EQL `Attribute` access `part` by translating `part` into its canonical dotted path string with `path_of(part)` and storing `method` in `self.methods_by_path`. Raises `NotAnAttributeAccessError` if `part` is not rooted at an EQL `Variable`.

**Parameters:**
- `part`: `Attribute`
- `method`: `LearningMethod`

**Implementation Details:**
- Key calls: `self.path_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartLearningMethods.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L86-L87`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L86-L87) (2 LOC)

```python
def __contains__(self, part: Attribute) -> bool
```

**Explanation:** Checks whether an explicit `LearningMethod` has already been stored in `self.methods_by_path` for the dotted path extracted from EQL `Attribute` `part` via `path_of(part)`. Unlike `__getitem__`, membership testing does not lazily populate missing entries from `self.default`.

**Parameters:**
- `part`: `Attribute`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.path_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartLearningMethods.method_of_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L89-L101`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L89-L101) (13 LOC)

```python
def method_of_path(self, path: str) -> LearningMethod
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `str` — The path of a part.

**Returns:** `LearningMethod` — The learning method of the part, which is a copy of the default if the part has none yet.

**Implementation Details:**
- Key calls: `MissingPartLearningMethodError`, `copy.deepcopy`
- Raises: `MissingPartLearningMethodError` (If the part has no learning method and there is no default.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:81 (PartLearningMethods.__getitem__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:416 (RelationalProbabilisticCircuit._fit_exchangeable_part)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1455 (test_part_learning_methods_are_keyed_by_the_path_of_an_attribute_access)`

#### `PartLearningMethods.of_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L103-L116`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L103-L116) (14 LOC)

```python
def of_part(self, part: str) -> PartLearningMethods
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part`: `str` — The field name of an exchangeable part.

**Returns:** `PartLearningMethods` — The learning methods of the parts nested in the part, with the same default.

**Implementation Details:**
- Key calls: `path.removeprefix`, `self.methods_by_path.items`, `path.startswith`, `PartLearningMethods`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:419 (RelationalProbabilisticCircuit._fit_exchangeable_part)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1455 (test_part_learning_methods_are_keyed_by_the_path_of_an_attribute_access)`

#### `PartLearningMethods.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L118-L126`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L118-L126) (9 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`, `list`, `self.methods_by_path.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `PartLearningMethods._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L129-L135`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py#L129-L135) (7 LOC)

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
- Key calls: `from_json`, `zip`, `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
