[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.testing`

- **Source:** [`robokudo/src/robokudo/annotators/testing.py`](../../../../../../robokudo/src/robokudo/annotators/testing.py) (373 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 7 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Provides synthetic behavior-tree test and debugging annotators: `SlowAnnotator` (configurable sleep with timestamp overlay), `FailingAnnotator` (alternating success/failure), `FakeCollectionReaderAnnotator` (emits a synthetic CAS after 3 ticks), and `ScopedAnnotator` (demonstrates `get_data_from_analysis_scope` error/mode handling).

> **Module docstring:** Testing annotators for RoboKudo.

This module provides annotators for testing and debugging purposes.
It supports:

* Empty annotator for baseline testing
* Failing annotator for error handling testing
* Simulated processing delays
* Visual output generation
* Status feedback testing

The module is used for:

* System testing
* Error handling verification
* Performance testing
* Debug visualization

## Contents

- **Classes:** [`SlowAnnotator`](#class-slowannotator) (2 methods), [`EmptyAnnotator`](#class-emptyannotator) (2 methods), [`FailingAnnotator`](#class-failingannotator) (3 methods), [`FakeCollectionReaderAnnotator`](#class-fakecollectionreaderannotator) (5 methods), [`ScopedAnnotator`](#class-scopedannotator) (2 methods), [`ScopedAnnotator.Descriptor`](#class-scopedannotatordescriptor) (0 methods), [`ScopedAnnotator.Descriptor.Parameters`](#class-scopedannotatordescriptorparameters) (1 methods)

## Classes

### Class `SlowAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L43-L106`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L43-L106) | **Bases:** `ThreadedAnnotator` | **Class references:** 14 prod, 2 test

A slow annotator that demonstrates long-running processing using ThreadedAnnotator.

This annotator simulates a time-consuming process by adding a configurable delay
and generating visual output. It is useful for:

* Testing thread handling
* Performance monitoring
* Timeout behavior verification
* Visual feedback testing

#### `SlowAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L55-L65`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L55-L65) (11 LOC)

```python
def __init__(self, name: str='SlowAnnotator', sleep_in_s: float=1.0) -> None
```

**Explanation:** Initialize the slow annotator.

**Parameters:**
- `name`: `str` = `'SlowAnnotator'` — Name of the annotator instance
- `sleep_in_s`: `float` = `1.0` — Sleep duration in seconds

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.sleep_in_s`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `SlowAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L67-L106`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L67-L106) (40 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Testing utility compute method that copies `CASViews.COLOR_IMAGE`, overlays the current wall-clock timestamp and a red rectangle at `(400, 400)-(650, 650)`, publishes the image to the output struct, sleeps for `self.sleep_in_s` seconds to simulate heavy threaded computation, and returns `Status.SUCCESS`.

**Contract (Docstring):** Perform the main computation with artificial delay.

This method:

* Retrieves the color image from CAS
* Adds timestamp and visual markers
* Sleeps for configured duration
* Sets feedback message

**Returns:** `Status` — Success status after completion

**Implementation Details:**
- Mutates state: `self.color`, `self.feedback_message`
- Key calls: `logger.debug`, `time.sleep`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `cv2.rectangle`, `cv2.putText`, `str`, `datetime.datetime.now`, `copy.deepcopy`, `self.get_cas().get` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`

### Class `EmptyAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L109-L136`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L109-L136) | **Bases:** `BaseAnnotator` | **Class references:** 2 prod, 4 test

Basic annotator that generates empty visual output.

This annotator creates a black image and sets it as output.
Used for testing visualization and output handling.

#### `EmptyAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L117-L123`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L117-L123) (7 LOC)

```python
def __init__(self, name: str='EmptyAnnotator', sleep_in_s: float=1) -> None
```

**Explanation:** Initialize the empty annotator.

**Parameters:**
- `name`: `str` = `'EmptyAnnotator'` — Annotator name
- `sleep_in_s`: `float` = `1` — Sleep duration in seconds

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `EmptyAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L125-L136`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L125-L136) (12 LOC)

```python
def update(self) -> Status
```

**Explanation:** Generate empty visual output.

Creates a black image and sets it as the annotator output.

**Returns:** `Status` — SUCCESS status

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `FailingAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L139-L188`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L139-L188) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 2 test

Annotator that simulates failures for testing with a long-running annotator using the ThreadedAnnotator class.

This annotator alternates between success and failure states,
with configurable delays. Used for testing error handling.

#### `FailingAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L147-L155`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L147-L155) (9 LOC)

```python
def __init__(self, name: str='FailingAnnotator') -> None
```

**Explanation:** Initialize the failing annotator.

**Parameters:**
- `name`: `str` = `'FailingAnnotator'` — Annotator name

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.counter`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `FailingAnnotator.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L157-L162`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L157-L162) (6 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize the annotator state.

Called on first tick and whenever status changes from non-running.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().initialise`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.initialise, Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.initialise`, `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`

#### `FailingAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L164-L188`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L164-L188) (25 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Testing utility compute method that sleeps 0.5 seconds and alternates every tick between returning `Status.SUCCESS` (incrementing `self.counter` from 0 to 1) and returning `Status.FAILURE` (resetting `self.counter` to 0) to exercise behavior-tree failure handling.

**Contract (Docstring):** Simulate processing with alternating success/failure.

Sleeps for a fixed duration and alternates between success and failure
states based on an internal counter.

**Returns:** `Status` — SUCCESS or FAILURE status

**Implementation Details:**
- Mutates state: `self.counter`
- Key calls: `logger.debug`, `self.feedback_message.put`, `self.feedback_message_queue.put`, `time.sleep`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`

### Class `FakeCollectionReaderAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L191-L288`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L191-L288) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 2 test

A simulated collection reader for testing pipeline behavior.

This annotator simulates a collection reader by:

* Waiting for a configurable number of iterations
* Creating synthetic CAS data
* Managing feedback messages
* Testing pipeline flow control

Used for:

* Pipeline integration testing
* Flow control verification
* Feedback message handling
* CAS creation testing

#### `FakeCollectionReaderAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L210-L220`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L210-L220) (11 LOC)

```python
def __init__(self, name: str='FakeCollectionReader') -> None
```

**Explanation:** Initialize the fake collection reader.

**Parameters:**
- `name`: `str` = `'FakeCollectionReader'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.collection_readers`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `FakeCollectionReaderAnnotator.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L222-L230`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L222-L230) (9 LOC)

```python
def setup(self, *, timeout: float) -> bool
```

**Explanation:** Set up the collection reader.

**Parameters:**
- `timeout`: `float` — Maximum time to wait for setup completion

**Returns:** `bool` — True if setup successful

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.setup, Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.setup`, `Behaviour.setup`

#### `FakeCollectionReaderAnnotator.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L232-L245`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L232-L245) (14 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize the reader state.

Called on first tick and whenever status changes from non-running.
Resets counter and clears feedback messages for all children in sequence.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.counter`
- Key calls: `isinstance`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`

#### `FakeCollectionReaderAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L247-L276`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L247-L276) (30 LOC)

```python
def update(self) -> Status
```

**Explanation:** Synthetic collection reader for behavior-tree testing that increments `self.counter` on each tick, returning `Status.RUNNING` for ticks 1 and 2 and `Status.SUCCESS` on tick 3 after creating a dummy `CAS` with a single timestamp percept and writing it directly to `Blackboard().set("CAS", cas)`.

**Contract (Docstring):** Update the reader state and generate synthetic data.

This method:

* Increments internal counter
* Creates new CAS data after 3 iterations
* Sets appropriate feedback messages
* Updates processing status

**Returns:** `Status` — Current processing status (RUNNING or SUCCESS)

**Implementation Details:**
- Mutates state: `self.counter`, `self.feedback_message`
- Key calls: `logger.debug`, `Blackboard`, `CAS`, `time.time`, `blackboard.set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `FakeCollectionReaderAnnotator.terminate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L279-L288`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L279-L288) (10 LOC)

```python
@called_positionally
def terminate(self, new_status: Status) -> None
```

**Explanation:** Clean up when transitioning to non-running state.

**Parameters:**
- `new_status`: `Status` — New status being transitioned to

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.terminate`, `Behaviour.terminate`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1599 (MultiprocessedViewer3D.close)`

### Class `ScopedAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L291-L373`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L291-L373) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Demonstrates the usage of analysis scopes in annotators.

This annotator shows how to:

* Define and use analysis scopes
* Handle different data types in the scope
* Process object hypotheses and scene data
* Manage scope parameters

The annotator can operate in two modes:

* Object Hypothesis Analysis - processes individual object hypotheses
* Scene Analysis - processes scene-level data

> **Note:**
    This is primarily a demonstration annotator for educational purposes.

#### `ScopedAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L325-L336`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L325-L336) (12 LOC)

```python
def __init__(self, name: str='ScopedAnnotator', descriptor: ScopedAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the scoped annotator.

**Parameters:**
- `name`: `str` = `'ScopedAnnotator'` — Name of the annotator instance
- `descriptor`: `ScopedAnnotator.Descriptor | None` = `None` — Descriptor instance with parameters

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ScopedAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L339-L373`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L339-L373) (35 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Demonstration/testing annotator that intentionally overwrites `analysis_scope = []` before calling `get_data_from_analysis_scope` (exercising the empty-scope exception path handled by `@catch_and_raise_to_blackboard`), and otherwise branches between `ObjectHypothesis`-level and scene-level `CASViews.CLOUD` inspection.

**Contract (Docstring):** Process data based on the current analysis scope.

This method:

* Retrieves data based on the analysis scope
* Determines the processing mode (OH or Scene analysis)
* Processes object hypotheses if present
* Handles scene-level analysis otherwise

**Returns:** `Status` — Processing status

**Implementation Details:**
- Key calls: `print`, `isinstance`, `len`, `self.get_data_from_analysis_scope`
- Raises: `Exception` (Any exceptions are caught and raised to the blackboard)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `ScopedAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L311-L323`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L311-L323) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Descriptor class defining the annotator's parameters.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ScopedAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/testing.py:L314-L320`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L314-L320) | **Class references:** 1 prod, 0 test

Parameter class for the ScopedAnnotator.

#### `ScopedAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/testing.py:L317-L320`](../../../../../../robokudo/src/robokudo/annotators/testing.py#L317-L320) (4 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize parameters with default analysis scope.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.analysis_scope`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
