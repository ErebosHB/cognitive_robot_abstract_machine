[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.query_test`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py) (142 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Self-contained ROS 2 query test Analysis Engine containing custom `CheckQueryType` and `PrintNumbers` behaviors wired with preemption monitoring (`ActionServerNoPreemptRequest`) to test query dispatch and cancellation without camera hardware.

> **Module docstring:** This script defines a Robokudo-based behavior tree pipeline for processing queries
related to numbers.

Features:
- Implements a PyTrees behavior tree to handle query processing.
- Includes a PrintNumbers behavior that sequentially processes numbers from 1 to 10.
- Utilizes a CheckQueryType annotator to validate if the query type is 'numbers'.
- Incorporates a conditional selector to manage task execution with preemption handling.
- Integrates with the Robokudo analysis engine and pipeline framework.
- Uses a feedback mechanism to report progress dynamically.

## Contents

- **Classes:** [`PrintNumbers`](#class-printnumbers) (3 methods), [`CheckQueryType`](#class-checkquerytype) (2 methods), [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `PrintNumbers`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L34-L71`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L34-L71) | **Bases:** `BaseAnnotator` | **Class references:** 1 prod, 0 test

#### `PrintNumbers.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L35-L40`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L35-L40) (6 LOC)

```python
def __init__(self, name: str='PrintNumbers') -> None
```

**Explanation (Inherited from `robokudo.annotators.core.BaseAnnotator.__init__`):** Initialize the BaseAnnotator.

Performs minimal one-time initialization of the annotator.

Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` = `'PrintNumbers'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.completed`, `self.current_number`, `self.result`, `self.result_string`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `PrintNumbers.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L42-L46`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L42-L46) (5 LOC)

```python
def initialise(self) -> None
```

**Explanation (Inherited from `robokudo.annotators.core.BaseAnnotator.initialise`):** Initialize the annotator state.

Called when first tick is received and anytime status is not running.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.completed`, `self.current_number`, `self.result`, `self.result_string`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`

#### `PrintNumbers.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L48-L71`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L48-L71) (24 LOC)

```python
def update(self) -> Status
```

**Explanation (Inherited from `robokudo.annotators.core.BaseAnnotator.update`):** Update the annotator state.

Called every time the behavior is ticked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.completed`, `self.current_number`, `self.result_string`
- Key calls: `print`, `self.result.append`, `Query.Feedback`, `feedback_queue.put`, `blackboard.set`, `Queue`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `CheckQueryType`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L74-L98`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L74-L98) | **Bases:** `BaseAnnotator` | **Class references:** 1 prod, 0 test

Checks if the query type on the CAS is 'numbers'.

#### `CheckQueryType.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L79-L80`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L79-L80) (2 LOC)

```python
def __init__(self, name: str='CheckQueryType') -> None
```

**Explanation (Inherited from `robokudo.annotators.core.BaseAnnotator.__init__`):** Initialize the BaseAnnotator.

Performs minimal one-time initialization of the annotator.

Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` = `'CheckQueryType'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `CheckQueryType.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L82-L98`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L82-L98) (17 LOC)

```python
def update(self) -> Status
```

**Explanation (Inherited from `robokudo.annotators.core.BaseAnnotator.update`):** Update the annotator state.

Called every time the behavior is ticked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Status` — `Status.SUCCESS` if the query on the CAS asks for `numbers`, `Status.FAILURE` otherwise or if there is no query.

**Implementation Details:**
- Key calls: `getattr`, `self.logger.info`, `self.logger.warning`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L101-L142`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L101-L142) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Answers a query of type `numbers` by counting, reporting each number as feedback,
unless the query is preempted.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L107-L108`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L107-L108) (2 LOC)

```python
def name(self) -> str
```

**Explanation (Inherited from `robokudo.analysis_engine.AnalysisEngineInterface.name`):** Get the name of this Analysis Engine.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — The unique name identifying this Analysis Engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_test.py:L110-L142`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_test.py#L110-L142) (33 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `OPExperiments` pipeline combining `pipeline_init()`, `QueryAnnotator()`, a preemption-checking `ConditionalSelector` guarding `CheckQueryType()` and `PrintNumbers()`, and `WorldUpdatingAnnotator()`.

**Inherited Contract (`robokudo.analysis_engine.AnalysisEngineInterface.implementation`):** Get the behavior tree implementation for this Analysis Engine.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `QueryAnnotator`, `WorldUpdatingAnnotator`, `Pipeline`, `conditional_selector.add_children`, `Inverter`, `ActionServerNoPreemptRequest`, `Selector`, `task_sequence.add_children` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
