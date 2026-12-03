[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.statechart.nodes`

- **Source:** [`robokudo/src/robokudo/statechart/nodes.py`](../../../../../../robokudo/src/robokudo/statechart/nodes.py) (137 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines RoboKudo's `cramph`-based statechart annotator architecture: `PerceptionStatechartNode` (declaring `PerceptionFrameContext` as a required `ContextExtension` and exposing `self.cas`), synchronous `AnnotatorNode` (`SucceedsOnObservingTrue`, `FailsOnObservingFalse`, abstract `annotate(cas) -> bool`), and asynchronous `ThreadedAnnotatorNode` (capturing `_started_cas` in `on_start` and running on a `cramph` `ThreadedNode` worker thread).

> **Module docstring:** The nodes of a RoboKudo statechart: the base class of every perception node, and
annotators that work on the CAS of the current perception frame on the tick thread or in
a thread of their own.

## Contents

- **Classes:** [`PerceptionStatechartNode`](#class-perceptionstatechartnode) (3 methods), [`AnnotatorNode`](#class-annotatornode) (3 methods), [`ThreadedAnnotatorNode`](#class-threadedannotatornode) (3 methods)

## Classes

### Class `PerceptionStatechartNode`

**Source:** [`robokudo/src/robokudo/statechart/nodes.py:L27-L54`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L27-L54) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 2 test

The base class of every node of a RoboKudo statechart, giving it the CAS of the
current perception frame.

#### `PerceptionStatechartNode.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L34-L39`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L34-L39) (6 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Differs from `cramph.node.StatechartNode.required_context_extensions` in
also requiring `.PerceptionFrameContext`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `PerceptionStatechartNode.perception_frame_context`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L42-L47`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L42-L47) (6 LOC)

```python
@property
def perception_frame_context(self) -> PerceptionFrameContext
```

**Explanation:** Read-only property returning `self.context.require_extension(extension_type=PerceptionFrameContext)`.

**Returns:** `PerceptionFrameContext` — The extension of this node's context that holds the current perception frame.

**Implementation Details:**
- Key calls: `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/statechart/nodes.py:54 (PerceptionStatechartNode.cas)`
- Test references: `test/robokudo_test/test_statechart/_annotator_mimics.py:170 (NodeCapturingAPerceptionFrame.on_tick)`

#### `PerceptionStatechartNode.cas`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L50-L54`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L50-L54) (5 LOC)

```python
@property
def cas(self) -> CAS
```

**Explanation:** Read-only property returning `self.perception_frame_context.cas`.

**Returns:** `CAS` — The CAS of the perception frame this node's statechart works on now.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 12, tests: 89)
- Intra-package callers: `robokudo/src/robokudo/statechart/nodes.py:98 (AnnotatorNode.on_tick)`, `robokudo/src/robokudo/statechart/nodes.py:121 (ThreadedAnnotatorNode.on_start)`
- Test references: `test/robokudo_test/_perception_process.py:129 (put_pass_into_world)`, `test/robokudo_test/conftest.py:95 (MongoStoragePreservationCheck.snapshot)`, `test/robokudo_test/test_annotation_source.py:85 (_place_cloud_in_cas)`, `test/robokudo_test/test_annotation_source.py:89 (_place_cloud_in_cas)`, `test/robokudo_test/test_annotation_source.py:93 (_place_cloud_in_cas)` (+84 more)

### Class `AnnotatorNode`

**Source:** [`robokudo/src/robokudo/statechart/nodes.py:L61-L98`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L61-L98) | **Bases:** `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `PerceptionStatechartNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 3 test

Annotates the CAS of the current perception frame once when it is ticked, on the
tick thread, reading and writing nothing but that CAS.

It succeeds or fails as `annotate` says; an error it raises is raised out of
the tick.

#### `AnnotatorNode.annotate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L73-L81`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L73-L81) (9 LOC)

```python
@abstractmethod
def annotate(self, *, cas: CAS) -> bool
```

**Explanation:** Reads from `cas` and adds what this annotator finds to it.

**Parameters:**
- `cas`: `CAS` — The CAS to annotate.

**Returns:** `bool` — Whether the annotation succeeded, which this node observes. Finding nothing to annotate, such as no matching object hypotheses, is a success; `False` makes this node fail.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/statechart/nodes.py:98 (AnnotatorNode.on_tick)`, `robokudo/src/robokudo/statechart/nodes.py:125 (ThreadedAnnotatorNode.run)`

#### `AnnotatorNode.outcome_observation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L84-L91`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L84-L91) (8 LOC)

```python
@staticmethod
def outcome_observation(*, succeeded: bool) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `succeeded`: `bool` — What `annotate` returned.

**Returns:** `ObservationStateValue` — What an annotator observes once `annotate` returned that.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/statechart/nodes.py:98 (AnnotatorNode.on_tick)`, `robokudo/src/robokudo/statechart/nodes.py:137 (ThreadedAnnotatorNode.on_tick)`

#### `AnnotatorNode.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L93-L98`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L93-L98) (6 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation:** Annotate the CAS of the current perception frame and observe whether that
succeeded.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `self.outcome_observation`, `self.annotate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Overridden by: `robokudo.statechart.nodes.ThreadedAnnotatorNode.on_tick`

### Class `ThreadedAnnotatorNode`

**Source:** [`robokudo/src/robokudo/statechart/nodes.py:L102-L137`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L102-L137) | **Bases:** `AnnotatorNode`, `ThreadedNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Annotates the CAS of its start in a thread of its own, observing unknown until that
returned, so a slow annotator does not hold up the ticks.

A restart supersedes a running annotation: it finishes on the CAS of its own start,
which a later perception frame replaced, and its outcome is discarded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_started_cas` | `CAS \| None` | `field(default=None, init=False, repr=False)` | The CAS that was current when this node last started. |

#### `ThreadedAnnotatorNode.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L116-L122`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L116-L122) (7 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Take the CAS of the current perception frame, then start `run`, see
`cramph.threaded_nodes.ThreadedNode.on_start`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._started_cas`
- Key calls: `super().on_start`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`, `cramph.threaded_nodes.ThreadedNode.on_start`

#### `ThreadedAnnotatorNode.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L124-L125`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L124-L125) (2 LOC)

```python
def run(self) -> bool
```

**Explanation (Inherited from `cramph.threaded_nodes.ThreadedNode.run`):** The work this node does, in its own thread.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — The outcome `on_tick` observes.

**Implementation Details:**
- Key calls: `self.annotate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.threaded_nodes.ThreadedNode.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.threaded_nodes.ThreadedNode.run`

#### `ThreadedAnnotatorNode.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/statechart/nodes.py:L127-L137`](../../../../../../robokudo/src/robokudo/statechart/nodes.py#L127-L137) (11 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation:** Observe whether the annotation succeeded, once it returned or raised.

**Returns:** `ObservationStateValue`

**Implementation Details:**
- Key calls: `self.outcome_observation`
- Raises: `BaseException` (What `annotate` raised.); `self._error`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.statechart.nodes.AnnotatorNode.on_tick`, `cramph.node.StatechartNode.on_tick`
