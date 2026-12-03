[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py) (227 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 9 classes, 0 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Defines nine ROS 2 adapter exceptions covering SemDT/ROS conversion failures, laser scan beam mismatches, unknown world update entities, and unavailable services/topics.

> **Module docstring:** Exceptions of the ROS 2 adapters of semantic digital twin.

## Contents

- **Classes:** [`ROS2ConversionError`](#class-ros2conversionerror) (0 methods), [`CannotConvertSemDTToRos2Error`](#class-cannotconvertsemdttoros2error) (2 methods), [`CannotConvertRos2ToSemDTError`](#class-cannotconvertros2tosemdterror) (2 methods), [`LaserScanBeamCountMismatch`](#class-laserscanbeamcountmismatch) (2 methods), [`WorldUpdateReferencesUnknownEntityError`](#class-worldupdatereferencesunknownentityerror) (2 methods), [`ServiceUnavailableError`](#class-serviceunavailableerror) (2 methods), [`TopicNotFoundError`](#class-topicnotfounderror) (2 methods), [`AmbiguousTopicError`](#class-ambiguoustopicerror) (2 methods), [`NoMessageReceivedError`](#class-nomessagereceivederror) (2 methods)

## Classes

### Class `ROS2ConversionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L17-L20`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L17-L20) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 0 test

Base class for errors that occur during ROS2 message conversion.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CannotConvertSemDTToRos2Error`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L24-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L24-L38) | **Bases:** `ROS2ConversionError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a semDT object cannot be converted to a ROS2 message.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_type` | `type` | `field(kw_only=True)` | The type of the object that could not be converted. |

#### `CannotConvertSemDTToRos2Error.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L34-L35`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L34-L35) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotConvertSemDTToRos2Error.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L37-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L37-L38) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CannotConvertRos2ToSemDTError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L42-L56`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L42-L56) | **Bases:** `ROS2ConversionError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a ROS2 message cannot be converted to a semDT object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_type` | `type` | `field(kw_only=True)` | The type of the message that could not be converted. |

#### `CannotConvertRos2ToSemDTError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L52-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L52-L53) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotConvertRos2ToSemDTError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L55-L56`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L55-L56) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LaserScanBeamCountMismatch`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L60-L80`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L60-L80) | **Bases:** `ROS2ConversionError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a laser scan holds a different number of measurements than the beams its
own angles describe.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `beam_count` | `int` | `field(kw_only=True)` | How many beams the scan's angles describe. |
| `range_count` | `int` | `field(kw_only=True)` | How many measurements the scan holds. |

#### `LaserScanBeamCountMismatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L76-L77`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L76-L77) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `LaserScanBeamCountMismatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L79-L80`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L79-L80) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldUpdateReferencesUnknownEntityError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L87-L126`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L87-L126) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an update refers to an entity this world never received, which leaves
everything the missing update carried out of reach.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sender` | `Sender` | *(required)* | The node whose update could not be applied. |
| `entity_id` | `UUID` | *(required)* | The entity the update refers to.  Only its id is known, because the update that created it never arrived. |
| `entity_name` | `PrefixedName \| None` | *(required)* | The name the update calls that entity, or `None` where it carries none. |

#### `WorldUpdateReferencesUnknownEntityError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L110-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L110-L119) (10 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldUpdateReferencesUnknownEntityError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L121-L126`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L121-L126) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ServiceUnavailableError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L133-L147`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L133-L147) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a service does not become available in time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `service_name` | `str` | *(required)* | The service that was waited for. |

#### `ServiceUnavailableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L143-L144`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L143-L144) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ServiceUnavailableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L146-L147`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L146-L147) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TopicNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L154-L182`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L154-L182) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Raised when no topic of a message type is found on the ROS 2 graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type_name` | `str` | *(required)* | The name ROS 2 gives the message type that was looked for, e.g. `nav_msgs/msg/Odometry`. |
| `node_name` | `str \| None` | `None` | The node whose topics were searched, any node if `None`. |

#### `TopicNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L170-L176`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L170-L176) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TopicNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L178-L182`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L178-L182) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousTopicError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L186-L209`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L186-L209) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a single topic of a message type was expected but several were found.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type_name` | `str` | *(required)* | The name ROS 2 gives the message type that was looked for, e.g. `nav_msgs/msg/Odometry`. |
| `topic_names` | `list[str]` | *(required)* | The topics of that type that were found. |

#### `AmbiguousTopicError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L202-L206`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L202-L206) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousTopicError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L208-L209`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L208-L209) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoMessageReceivedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L213-L227`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L213-L227) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when no message arrives on a topic in time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic` | `str` | *(required)* | The topic that was waited on. |

#### `NoMessageReceivedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L223-L224`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L223-L224) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoMessageReceivedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py:L226-L227`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/exceptions.py#L226-L227) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
