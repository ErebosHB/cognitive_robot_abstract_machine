[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py) (218 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 7 classes, 0 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Defines seven typed `ProbabilisticModelException` subclasses for `LayeredProbabilisticCircuit` and its layers: `UndefinedCumulativeDistributionError` (CDF on unordered symbolic variables), `NonPositiveScaleError`, `CopiesNotAlignedError` (with structural path diagnostics for `AlignedCopiesStacker`), `UnsupportedArrayBackendError`, `HostOnlyQueryError` (structural/sampling queries attempted on GPU/JAX/Torch circuits), `LayerOverSeveralVariablesError`, and `UnsortedNodeVariablesError`.

> **Module docstring:** Exceptions raised by layered circuits and their layers.

## Contents

- **Classes:** [`UndefinedCumulativeDistributionError`](#class-undefinedcumulativedistributionerror) (2 methods), [`NonPositiveScaleError`](#class-nonpositivescaleerror) (2 methods), [`CopiesNotAlignedError`](#class-copiesnotalignederror) (4 methods), [`UnsupportedArrayBackendError`](#class-unsupportedarraybackenderror) (2 methods), [`HostOnlyQueryError`](#class-hostonlyqueryerror) (2 methods), [`LayerOverSeveralVariablesError`](#class-layeroverseveralvariableserror) (2 methods), [`UnsortedNodeVariablesError`](#class-unsortednodevariableserror) (2 methods)

## Classes

### Class `UndefinedCumulativeDistributionError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L24-L42`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L24-L42) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when the cumulative distribution function of a layer over an
unordered variable is queried.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer_type` | `type` | *(required)* | The type of the layer. |

#### `UndefinedCumulativeDistributionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L35-L39`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L35-L39) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UndefinedCumulativeDistributionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L41-L42`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L41-L42) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonPositiveScaleError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L46-L60`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L46-L60) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a layer has a scale that is not positive.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `np.ndarray` | *(required)* | The scales that are not positive. |

#### `NonPositiveScaleError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L56-L57`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L56-L57) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.scale.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonPositiveScaleError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L59-L60`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L59-L60) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CopiesNotAlignedError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L64-L126`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L64-L126) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Exception raised when copies of a layer graph that are to be stacked differ in their
structure.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `copies` | `tuple[Layer, ...]` | *(required)* | The layer at the same position in every copy of the layer graph, in the order of the copies. |
| `path` | `tuple[int, ...]` | *(required)* | The index of the child layer taken at every step from the roots of the copies down to `copies`.  Empty if the roots themselves differ. |

#### `CopiesNotAlignedError.misaligned_copies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L85-L98`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L85-L98) (14 LOC)

```python
@property
def misaligned_copies(self) -> tuple[int, ...]
```

**Explanation:** Read-only property returning `tuple((index for index, structure in enumerate(structures) if structure != structures[0]))`.

**Returns:** `tuple[int, ...]` — The index of every copy whose layer differs from the one of the first copy in its type, its number of nodes or its number of child layers.

**Implementation Details:**
- Key calls: `tuple`, `enumerate`, `type`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:117 (CopiesNotAlignedError.error_message)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:230 (TestCopiesNotAligned.test_differing_roots_are_reported_at_the_empty_path)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:249 (TestCopiesNotAligned.test_differing_child_layers_are_reported_at_their_path)`

#### `CopiesNotAlignedError.structure_of_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L100-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L100-L110) (11 LOC)

```python
def structure_of_copy(self, index: int) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a copy.

**Returns:** `str` — The type, number of nodes and number of child layers of the layer in that copy.

**Implementation Details:**
- Key calls: `type`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:117 (CopiesNotAlignedError.error_message)`

#### `CopiesNotAlignedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L112-L120`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L112-L120) (9 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `list`, `'; '.join`, `self.structure_of_copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CopiesNotAlignedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L122-L126`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L122-L126) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedArrayBackendError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L130-L148`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L130-L148) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a numeric query needs the normal distribution functions of an
array backend for which none are available.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace_name` | `str` | *(required)* | The name of the Array API namespace of the backend. |

#### `UnsupportedArrayBackendError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L141-L145`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L141-L145) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedArrayBackendError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L147-L148`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L147-L148) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `HostOnlyQueryError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L152-L173`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L152-L173) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a structural query or sampling is asked of a circuit whose
parameters are not numpy arrays.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `backend` | `str` | *(required)* | The name of the Array API namespace of the parameters. |

#### `HostOnlyQueryError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L163-L167`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L163-L167) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `HostOnlyQueryError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L169-L173`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L169-L173) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LayerOverSeveralVariablesError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L177-L195`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L177-L195) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when the single variable of a leaf layer is asked of a layer whose
nodes are over several variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `VariableIndices` | *(required)* | The indices of the variables of the nodes of the layer. |

#### `LayerOverSeveralVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L188-L192`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L188-L192) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.variables.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `LayerOverSeveralVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L194-L195`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L194-L195) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsortedNodeVariablesError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L199-L218`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L199-L218) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when the nodes of a leaf layer are not sorted by their variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_variables` | `VariableIndices` | *(required)* | The index of the variable of every node of the layer. |

#### `UnsortedNodeVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L209-L212`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L209-L212) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.node_variables.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsortedNodeVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:L214-L218`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py#L214-L218) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
