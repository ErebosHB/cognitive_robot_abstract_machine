[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.decorators`

- **Source:** [`robokudo/src/robokudo/utils/decorators.py`](../../../../../../robokudo/src/robokudo/utils/decorators.py) (114 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 3 top-level functions, 6 total functions/methods (4 active, 2 test-only, 0 unreferenced)

## Overview

Provides execution decorators for RoboKudo annotators and helper functions: `timer_decorator` (logging wall-clock runtime), `record_time` (storing per-method duration on `self._times` for DOT timing displays), and `publish_variables` (automatically flushing `BaseAnnotator.publish_variables()`).

> **Module docstring:** Decorator utilities for RoboKudo annotators.

## Contents

- **Top-Level Functions:** [`timer_decorator`](#timer_decorator), [`record_time`](#record_time), [`publish_variables`](#publish_variables)

## Top-Level Functions

### `timer_decorator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/decorators.py:L14-L48`](../../../../../../robokudo/src/robokudo/utils/decorators.py#L14-L48) (35 LOC)

```python
def timer_decorator(func: Callable[[...], Any]) -> Callable[[...], Any]
```

**Explanation:** Function decorator that measures wall-clock execution duration of `func` using `timeit.default_timer` and logs an `INFO` message (`Function '<qualname>' took <t> seconds to execute.`) to `logging.getLogger(func.__module__)`. Preserves function metadata via `functools.wraps` and returns the original call result unchanged.

**Contract (Docstring):** Log execution time of decorated function.

:Example:

.. code-block:: python

    @timer_decorator
    def my_function():
        # Function code here
        pass

> **Note:**
    Logs at info level to the logger of the module that defines the decorated function.

**Parameters:**
- `func`: `Callable[[...], Any]` — Function to be timed

**Returns:** `Callable[[...], Any]` — Wrapped function that logs execution time

**Implementation Details:**
- Key calls: `logging.getLogger`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:300 (YoloAnnotator.compute)`
- Test references: `test/robokudo_test/test_utils_decorators.py:22 (DummyTimerClass.timer)`, `test/robokudo_test/test_utils_decorators.py:61 (TestUtilsDecorators.test_timer_decorator_logs_function_to_its_module_logger.timer)`

#### `timer_decorator.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/decorators.py:L36-L46`](../../../../../../robokudo/src/robokudo/utils/decorators.py#L36-L46) (11 LOC)

```python
@wraps(func)
def wrapper(*args, **kwargs)
```

**Explanation:** Call the decorated function and log how long it took.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** Returns `result`.

**Implementation Details:**
- Key calls: `logger.info`, `timeit.default_timer`, `func`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `timer_decorator` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `record_time`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/decorators.py:L51-L84`](../../../../../../robokudo/src/robokudo/utils/decorators.py#L51-L84) (34 LOC)

```python
def record_time(func: Callable[[...], Any]) -> Callable[[...], Any]
```

**Explanation:** Method decorator for RoboKudo annotators that records the most recent execution duration (in seconds via `timeit.default_timer`) of `func` on `self._times[func.__name__]`. Lazily initializes `self._times` as a `defaultdict(list)` on the annotator instance if not yet present so behavior-tree DOT renderers and timing exporters can read per-method runtimes.

**Contract (Docstring):** Record execution time of annotator method.

:Example:

.. code-block:: python

    @record_time
    def compute(self):
        # Method code here
        pass

> **Note:**
    Only works on annotator instance methods

**Parameters:**
- `func`: `Callable[[...], Any]` — Annotator method to time

**Returns:** `Callable[[...], Any]` — Wrapped method that records execution time

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:844 (FoundationPoseAnnotator.compute)`, `robokudo/src/robokudo/annotators/human_and_pose.py:333 (HumanAndPoseAnnotator.compute)`
- Test references: `test/robokudo_test/test_utils_decorators.py:39 (DummyAnnotator.compute)`

#### `record_time.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/decorators.py:L72-L82`](../../../../../../robokudo/src/robokudo/utils/decorators.py#L72-L82) (11 LOC)

```python
def wrapper(*args, **kwargs)
```

**Explanation:** Inner closure produced by `record_time` that captures `self = args[0]`, ensures `self._times` exists, brackets `func(*args, **kwargs)` with `timeit.default_timer()`, stores the elapsed float under `self._times[function_name]`, and returns `result`.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `timeit.default_timer`, `func`, `hasattr`, `setattr`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `record_time` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `publish_variables`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/decorators.py:L87-L114`](../../../../../../robokudo/src/robokudo/utils/decorators.py#L87-L114) (28 LOC)

```python
def publish_variables(func: Callable[[...], Any]) -> Callable[[...], Any]
```

**Explanation:** Method decorator for `BaseAnnotator` subclasses that automatically triggers `self.publish_variables()` immediately after the wrapped method returns. Primarily used in tests (`TEST_ONLY`) to automate diagnostic variable publishing without boilerplate in `update()`.

**Contract (Docstring):** Publish annotator variables after method execution.

:Example:

.. code-block:: python

    @publish_variables
    def update(self):
        # Method code here
        pass

> **Note:**
    Only works on BaseAnnotator instance methods

**Parameters:**
- `func`: `Callable[[...], Any]` — Annotator method to wrap

**Returns:** `Callable[[...], Any]` — Wrapped method that publishes variables

**Implementation Details:**
- Raises: `AssertionError` (If not used on BaseAnnotator instance method)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_decorators.py:26 (DummyTimerClass.update)`, `test/robokudo_test/test_utils_decorators.py:43 (DummyAnnotator.update)`

#### `publish_variables.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/decorators.py:L108-L112`](../../../../../../robokudo/src/robokudo/utils/decorators.py#L108-L112) (5 LOC)

```python
def wrapper(*args, **kwargs)
```

**Explanation:** Inner closure produced by `publish_variables` that invokes `func(*args, **kwargs)`, asserts `isinstance(args[0], BaseAnnotator)`, calls `args[0].publish_variables()`, and forwards the original return value.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `args[0].publish_variables`, `isinstance`, `func`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Local helper inside test-only function `publish_variables` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
