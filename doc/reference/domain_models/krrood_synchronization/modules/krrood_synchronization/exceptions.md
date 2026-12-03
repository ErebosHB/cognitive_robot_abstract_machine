[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_synchronization`)](../../README.md)

# Module `krrood_synchronization.exceptions`

- **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py) (38 lines)
- **Package / Subpackage:** `domain_models/krrood_synchronization`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DivergedFromPublisherError` (`DataclassException`), raised and recorded when an incoming synchronization stream message cannot be applied to a local model copy. Carries the offending `StreamPosition` and warns that partial application leaves the local copy potentially diverged from the publisher until a full re-fetch or reload occurs.

> **Module docstring:** Exceptions about the messages of a stream.

## Contents

- **Classes:** [`DivergedFromPublisherError`](#class-divergedfrompublishererror) (2 methods)

## Classes

### Class `DivergedFromPublisherError`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py:L14-L38`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py#L14-L38) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 12 test

Reports that a message of a publisher could not be applied, so that the copy of the
model it was applied to may differ from the publisher's from then on.

> **Warning:** A message that failed part-way stays applied as far as it got.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `StreamPosition` | *(required)* | The message that could not be applied. |

#### `DivergedFromPublisherError.error_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py:L27-L32`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py#L27-L32) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Polymorphic/dynamic production references: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:238 (TopicSynchronizer._handle_reporting_divergence)`

#### `DivergedFromPublisherError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py:L34-L38`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py#L34-L38) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
