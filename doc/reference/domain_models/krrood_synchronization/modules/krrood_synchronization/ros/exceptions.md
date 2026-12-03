[Master Index](../../../../../README.md) / [Package Guide (`domain_models/krrood_synchronization`)](../../../README.md)

# Module `krrood_synchronization.ros.exceptions`

- **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py) (37 lines)
- **Package / Subpackage:** `domain_models/krrood_synchronization`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `SynchronizerNotConnectedError` (`DataclassException`) for the optional ROS 2 synchronization transport layer. Raised by `TopicSynchronizer.wait_until_connected` when a topic publisher fails to match even its own subscriber within `connection_timeout`, indicating an inactive ROS 2 node or middleware discovery failure.

> **Module docstring:** Exceptions about streams carried over a ROS 2 topic.

## Contents

- **Classes:** [`SynchronizerNotConnectedError`](#class-synchronizernotconnectederror) (2 methods)

## Classes

### Class `SynchronizerNotConnectedError`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py:L14-L37`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py#L14-L37) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a synchronizer was created but its topic never became usable, so that
whatever it publishes would be dropped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | *(required)* | The topic the synchronizer publishes on and listens to. |
| `timeout` | `timedelta` | *(required)* | The time that was spent waiting for the topic. |

#### `SynchronizerNotConnectedError.error_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py:L30-L34`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py#L30-L34) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.timeout.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Polymorphic/dynamic production references: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:238 (TopicSynchronizer._handle_reporting_divergence)`

#### `SynchronizerNotConnectedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py:L36-L37`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py#L36-L37) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
