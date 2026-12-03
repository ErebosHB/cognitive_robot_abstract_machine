[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.error_handling`

- **Source:** [`robokudo/src/robokudo/utils/error_handling.py`](../../../../../../robokudo/src/robokudo/utils/error_handling.py) (132 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 5 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides `py_trees` blackboard exception propagation helpers (`raise_to_blackboard`, `has_blackboard_exception`, `get_blackboard_exception`, `clear_blackboard_exception`) and the `@catch_and_raise_to_blackboard` annotator decorator used by synchronous annotators to surface failures cleanly to `QueryActionServer`.

> **Module docstring:** Error handling utilities for RoboKudo.

This module provides error handling utilities for behavior trees.

:module: error_handling :synopsis: Error handling utilities for behavior trees
:moduleauthor: RoboKudo Team

## Contents

- **Top-Level Functions:** [`raise_to_blackboard`](#raise_to_blackboard), [`has_blackboard_exception`](#has_blackboard_exception), [`get_blackboard_exception`](#get_blackboard_exception), [`clear_blackboard_exception`](#clear_blackboard_exception), [`catch_and_raise_to_blackboard`](#catch_and_raise_to_blackboard)

## Top-Level Functions

### `raise_to_blackboard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/error_handling.py:L21-L37`](../../../../../../robokudo/src/robokudo/utils/error_handling.py#L21-L37) (17 LOC)

```python
def raise_to_blackboard(exception: Exception | None) -> None
```

**Explanation:** Store exception in blackboard.

:Example:

.. code-block:: python

    try:
        # Some code that might raise
        pass
    except Exception as e:
        raise_to_blackboard(e)

**Parameters:**
- `exception`: `Exception | None` — Exception to store or None to clear

**Returns:** `None`

**Implementation Details:**
- Key calls: `Blackboard().set`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/utils/error_handling.py:89 (clear_blackboard_exception)`, `robokudo/src/robokudo/utils/error_handling.py:128 (catch_and_raise_to_blackboard.wrapper)`
- Test references: `test/robokudo_test/test_utils_error_handling.py:44 (TestUtilsErrorHandling.test_raise_to_blackboard)`, `test/robokudo_test/test_utils_error_handling.py:51 (TestUtilsErrorHandling.test_has_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:60 (TestUtilsErrorHandling.test_get_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:70 (TestUtilsErrorHandling.test_clear_blackboard_exception)`

### `has_blackboard_exception`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/error_handling.py:L40-L57`](../../../../../../robokudo/src/robokudo/utils/error_handling.py#L40-L57) (18 LOC)

```python
def has_blackboard_exception() -> bool
```

**Explanation:** Check if blackboard contains an exception.

:Example:

.. code-block:: python

    if has_blackboard_exception():
        # Handle exception
        pass

**Returns:** `bool` — True if exception exists and is not None

**Implementation Details:**
- Key calls: `Blackboard().exists`, `Blackboard`, `get_blackboard_exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 7)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:583 (QueryActionServer.execute_cb)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:237 (RunningUntilExceptionHandled.update)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:278 (ActionServerPresentAndDone.update)`, `robokudo/src/robokudo/utils/error_handling.py:122 (catch_and_raise_to_blackboard.wrapper)`
- Test references: `test/robokudo_test/test_utils_error_handling.py:50 (TestUtilsErrorHandling.test_has_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:52 (TestUtilsErrorHandling.test_has_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:83 (TestUtilsErrorHandling.test_catch_and_raise_to_blackboard)`, `test/robokudo_test/test_utils_error_handling.py:88 (TestUtilsErrorHandling.test_catch_and_raise_to_blackboard)`, `test/robokudo_test/test_utils_error_handling.py:92 (TestUtilsErrorHandling.test_catch_and_raise_to_blackboard)` (+2 more)

### `get_blackboard_exception`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/error_handling.py:L60-L75`](../../../../../../robokudo/src/robokudo/utils/error_handling.py#L60-L75) (16 LOC)

```python
def get_blackboard_exception() -> Exception | None
```

**Explanation:** Retrieve exception from blackboard.

:Example:

.. code-block:: python

    exc = get_blackboard_exception()
    if exc is not None:
        # Handle exception
        pass

**Returns:** `Exception | None` — Stored exception or None if not found

**Implementation Details:**
- Key calls: `Blackboard().get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 7)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:584 (QueryActionServer.execute_cb)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:241 (RunningUntilExceptionHandled.update)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:278 (ActionServerPresentAndDone.update)`, `robokudo/src/robokudo/behaviours/goal_canceled.py:64 (GoalCanceled.update)`, `robokudo/src/robokudo/utils/error_handling.py:56 (has_blackboard_exception)`
- Test references: `test/robokudo_test/test_cas_color2depth_ratio.py:54 (test_sift_missing_ratio_records_failure)`, `test/robokudo_test/test_cas_color2depth_ratio.py:82 (test_sift_worker_missing_ratio_returns_failure)`, `test/robokudo_test/test_utils_error_handling.py:58 (TestUtilsErrorHandling.test_get_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:62 (TestUtilsErrorHandling.test_get_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:68 (TestUtilsErrorHandling.test_clear_blackboard_exception)` (+2 more)

### `clear_blackboard_exception`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/error_handling.py:L78-L89`](../../../../../../robokudo/src/robokudo/utils/error_handling.py#L78-L89) (12 LOC)

```python
def clear_blackboard_exception() -> None
```

**Explanation:** Clear any stored exception from blackboard.

:Example:

.. code-block:: python

    clear_blackboard_exception()
    assert not has_blackboard_exception()

**Returns:** `None`

**Implementation Details:**
- Key calls: `raise_to_blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:586 (QueryActionServer.execute_cb)`, `robokudo/src/robokudo/behaviours/clear_errors.py:62 (ClearErrors.update)`
- Test references: `test/robokudo_test/test_utils_error_handling.py:75 (TestUtilsErrorHandling.test_clear_blackboard_exception)`, `test/robokudo_test/test_utils_error_handling.py:103 (TestUtilsErrorHandling.test_catch_and_raise_to_blackboard)`

### `catch_and_raise_to_blackboard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/error_handling.py:L92-L132`](../../../../../../robokudo/src/robokudo/utils/error_handling.py#L92-L132) (41 LOC)

```python
def catch_and_raise_to_blackboard(function: Callable[[...], Any]) -> Callable[None, Status]
```

**Explanation:** Decorator widely applied to synchronous annotator `update` / `compute` methods (`spkg=18`) to integrate exceptions with RoboKudo's `py_trees` blackboard and `QueryActionServer` error reporting. Wraps `function` with `functools.wraps` so unhandled exceptions are printed, persisted on the blackboard via `raise_to_blackboard`, and converted into `Status.FAILURE`.

**Contract (Docstring):** Catch and store exceptions in blackboard.

This decorator is used to catch exceptions in Annotators to place them into the blackboard. Mostly useful in
analysis-engines that have a query-interface which should return a failure back to the action-server caller
if one of the Annotators yields an exception.

:Example:

.. code-block:: python

    @catch_and_raise_to_blackboard
    def update(self) -> Status:
        # Method code here
        pass

> **Warning:**
    Should not be used on ThreadedAnnotators

**Parameters:**
- `function`: `Callable[[...], Any]` — The update or compute method of the desired Annotator

**Returns:** `Callable[None, Status]` — Exception that has been catched or found in the Blackboard or wrapped function that handles exceptions

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (18 sites) (cross-pkg: 0, intra-pkg: 18, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:843 (FoundationPoseAnnotator.compute)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:263 (ImageClusterExtractor.update)`, `robokudo/src/robokudo/annotators/location.py:130 (LocationAnnotator.compute)`, `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:143 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/annotators/object_pose_visualizer.py:45 (ObjectPoseVisualizer.update)`, `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:198 (OpenVocabularyObjectDetectionAnnotator.compute)` (+12 more)
- Test references: `test/robokudo_test/test_utils_error_handling.py:23 (DummyAnnotator.update)`

#### `catch_and_raise_to_blackboard.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/error_handling.py:L119-L130`](../../../../../../robokudo/src/robokudo/utils/error_handling.py#L119-L130) (12 LOC)

```python
@wraps(function)
def wrapper(*args, **kwargs)
```

**Explanation:** Inner exception-trapping closure returned by `catch_and_raise_to_blackboard`. Immediately returns `Status.FAILURE` if `has_blackboard_exception()` is already set; otherwise calls `function(*args, **kwargs)` and on any `Exception`, prints the traceback, stores the exception on the blackboard via `raise_to_blackboard(e)`, and returns `Status.FAILURE`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `function`, `traceback.print_exc`, `raise_to_blackboard`, `has_blackboard_exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `catch_and_raise_to_blackboard` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
