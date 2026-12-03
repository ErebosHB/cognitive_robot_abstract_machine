[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.threaded_nodes`

- **Source:** [`cramph/src/cramph/threaded_nodes.py`](../../../../../cramph/src/cramph/threaded_nodes.py) (145 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides `ThreadedNode` and `FunctionCall` for executing blocking Python work in a background daemon thread without stalling the synchronous statechart tick loop. Tracks a monotonic `_start_count` so outcomes of superseded runs after a reset/restart are silently discarded, while `FunctionCall` observes `UNKNOWN` until `has_finished`, then returns `TRUE` on normal completion, `FALSE` on configured `failure_types` exceptions (failing via `FailsOnObservingFalse`), or re-raises unexpected exceptions out of `on_tick`.

> **Module docstring:** Statechart nodes that do their work in a thread of their own, so slow work does not hold
up the ticks.

## Contents

- **Classes:** [`ThreadedNode`](#class-threadednode) (4 methods), [`FunctionCall`](#class-functioncall) (2 methods)

## Classes

### Class `ThreadedNode`

**Source:** [`cramph/src/cramph/threaded_nodes.py:L26-L102`](../../../../../cramph/src/cramph/threaded_nodes.py#L26-L102) | **Bases:** `StatechartNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 0 test

Runs `run` in a daemon thread of its own every time it starts, and keeps what
it returned or raised for `on_tick`. The thread runs on when this node ends,
but the outcome of a run that a later start superseded is discarded.

> **Warning:** What `run` calls is usually not serializable, so such a node only
    works in a locally ticked statechart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_thread` | `threading.Thread \| None` | `field(default=None, init=False, repr=False)` | The thread `run` runs in, from the start of this node on. |
| `_result` | `Any` | `field(default=None, init=False, repr=False)` | What `run` returned the last time it returned. |
| `_error` | `BaseException \| None` | `field(default=None, init=False, repr=False)` | What `run` raised, if it raised. |
| `_start_count` | `int` | `field(default=0, init=False, repr=False)` | How often this node started; only the run of the latest start keeps its outcome. |

#### `ThreadedNode.run`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/threaded_nodes.py:L57-L62`](../../../../../cramph/src/cramph/threaded_nodes.py#L57-L62) (6 LOC)

```python
@abstractmethod
def run(self) -> Any
```

**Explanation:** The work this node does, in its own thread.

**Returns:** `Any` — The outcome `on_tick` observes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.threaded_nodes.FunctionCall.run`, `robokudo.statechart.nodes.ThreadedAnnotatorNode.run`
- Intra-package callers: `cramph/src/cramph/threaded_nodes.py:96 (ThreadedNode._run_and_keep_outcome)`

#### `ThreadedNode.has_finished`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/threaded_nodes.py:L65-L69`](../../../../../cramph/src/cramph/threaded_nodes.py#L65-L69) (5 LOC)

```python
@property
def has_finished(self) -> bool
```

**Explanation:** Returns `True` when the background worker thread `_thread` was started (`is not None`) and has exited (`not self._thread.is_alive()`). Polled inside `on_tick()` by `FunctionCall` and `robokudo`'s `ThreadedAnnotatorNode` to detect completion without blocking ticks.

**Returns:** `bool` — Whether `run` returned or raised since this node last started.

**Implementation Details:**
- Key calls: `self._thread.is_alive`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `robokudo/src/robokudo/statechart/nodes.py:133 (ThreadedAnnotatorNode.on_tick)`
- Intra-package callers: `cramph/src/cramph/threaded_nodes.py:138 (FunctionCall.on_tick)`

#### `ThreadedNode.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/threaded_nodes.py:L71-L84`](../../../../../cramph/src/cramph/threaded_nodes.py#L71-L84) (14 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Start `run` in a new thread, superseding any run of an earlier start.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._error`, `self._result`, `self._start_count`, `self._thread`
- Key calls: `self._thread.start`, `threading.Thread`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`
- Overridden by: `robokudo.statechart.nodes.ThreadedAnnotatorNode.on_start`

#### `ThreadedNode._run_and_keep_outcome`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/threaded_nodes.py:L86-L102`](../../../../../cramph/src/cramph/threaded_nodes.py#L86-L102) (17 LOC)

```python
def _run_and_keep_outcome(self, *, start_number: int) -> None
```

**Explanation:** Call `run` and keep what it returned or raised, unless this node started
again since.

**Parameters:**
- `start_number`: `int` — Which start of this node the run belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._error`, `self._result`
- Key calls: `self.run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/threaded_nodes.py:79 (ThreadedNode.on_start)`

### Class `FunctionCall`

**Source:** [`cramph/src/cramph/threaded_nodes.py:L109-L145`](../../../../../cramph/src/cramph/threaded_nodes.py#L109-L145) | **Bases:** `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `ThreadedNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 27 test

Calls a function once when it starts, in a thread of its own, and observes unknown
while it runs.

It succeeds once the function returned, and fails if it raised one of
`failure_types`; any other exception is raised out of the tick.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function` | `Callable[[], Any]` | *(required)* | The function to call. |
| `failure_types` | `tuple[type[BaseException], ...]` | `()` | The exceptions that make this node fail rather than being raised out of the tick. |

#### `FunctionCall.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/threaded_nodes.py:L128-L129`](../../../../../cramph/src/cramph/threaded_nodes.py#L128-L129) (2 LOC)

```python
def run(self) -> Any
```

**Explanation (Inherited from `cramph.threaded_nodes.ThreadedNode.run`):** The work this node does, in its own thread.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Any` — The outcome `on_tick` observes.

**Implementation Details:**
- Key calls: `self.function`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.threaded_nodes.ThreadedNode.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.threaded_nodes.ThreadedNode.run`

#### `FunctionCall.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/threaded_nodes.py:L131-L145`](../../../../../cramph/src/cramph/threaded_nodes.py#L131-L145) (15 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation:** Observe whether the function succeeded, once it returned or raised.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `isinstance`, `logger.info`
- Raises: `BaseException` (What the function raised, unless it is one of `failure_types`.); `self._error`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`
