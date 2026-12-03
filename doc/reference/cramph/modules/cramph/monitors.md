[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.monitors`

- **Source:** [`cramph/src/cramph/monitors.py`](../../../../../cramph/src/cramph/monitors.py) (233 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 8 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Provides generic, motion-agnostic monitor nodes built on `EndedByOwner` and `StatechartNode` for observing time, ticks, resets, and debug output. Includes `CheckTickCount` (symbolic threshold on `context.tick_variable`), `Print`, `CountSeconds` (wall-clock monotonic timer), `TickCounter` with `CountSimulationTimeSeconds` and `CountTicks`, `Pulse` (true for `length` ticks then false), and `CountNodeResets` (tracks how many times a target node re-entered `NOT_STARTED`, surviving its own resets to bound `RepeatUntil` loops).

## Contents

- **Classes:** [`CheckTickCount`](#class-checktickcount) (1 methods), [`Print`](#class-print) (1 methods), [`CountSeconds`](#class-countseconds) (2 methods), [`TickCounter`](#class-tickcounter) (3 methods), [`CountSimulationTimeSeconds`](#class-countsimulationtimeseconds) (1 methods), [`CountTicks`](#class-countticks) (1 methods), [`Pulse`](#class-pulse) (2 methods), [`CountNodeResets`](#class-countnoderesets) (1 methods)

## Classes

### Class `CheckTickCount`

**Source:** [`cramph/src/cramph/monitors.py:L14-L27`](../../../../../cramph/src/cramph/monitors.py#L14-L27) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 4 test

Sets observation to True if the tick count is above threshold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `int` | *(required)* | After this many ticks, the node will turn True. |

#### `CheckTickCount.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L24-L27`](../../../../../cramph/src/cramph/monitors.py#L24-L27) (4 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `Print`

**Source:** [`cramph/src/cramph/monitors.py:L34-L46`](../../../../../cramph/src/cramph/monitors.py#L34-L46) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 7 test

Prints a message to the console every tick.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message` | `str` | `''` | The text printed on every tick. |

#### `Print.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L44-L46`](../../../../../cramph/src/cramph/monitors.py#L44-L46) (3 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `print`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

### Class `CountSeconds`

**Source:** [`cramph/src/cramph/monitors.py:L53-L88`](../../../../../cramph/src/cramph/monitors.py#L53-L88) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 8 test

This node counts X seconds and then turns True.

Only counts while in state RUNNING, and it is up to its owner to stop it once it has
counted far enough.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seconds` | `float` | *(required)* | How many seconds to count before turning True. |
| `tolerance` | `float` | `1e-05` | How many seconds short of `seconds` still count as having counted them. |
| `_now` | `Callable[[], float]` | `field(default=time.monotonic, repr=False)` | The clock the seconds are read from. |
| `_start_time` | `float` | `field(init=False)` | What `_now` read when this node started. |

#### `CountSeconds.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L81-L85`](../../../../../cramph/src/cramph/monitors.py#L81-L85) (5 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `self._now`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

#### `CountSeconds.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L87-L88`](../../../../../cramph/src/cramph/monitors.py#L87-L88) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._start_time`
- Key calls: `self._now`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

### Class `TickCounter`

**Source:** [`cramph/src/cramph/monitors.py:L92-L119`](../../../../../cramph/src/cramph/monitors.py#L92-L119) | **Bases:** `EndedByOwner`, `StatechartNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 0 test

Base for nodes that count ticks while RUNNING and turn True once a target is
reached.

Only counts while in state RUNNING, and it is up to its owner to stop it once it
reaches its target.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_counter` | `int` | `field(init=False, default=0)` | Number of ticks counted since the last start/reset. |

#### `TickCounter.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L106-L107`](../../../../../cramph/src/cramph/monitors.py#L106-L107) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._counter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `cramph.node.StatechartNode.on_start`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1307 (test_count_ticks_returns_false_until_target)`, `test/cramph_test/test_statechart/test_statechart.py:1321 (test_count_simulation_time_seconds_reaches_target_on_exact_tick)`, `test/cramph_test/test_statechart/test_statechart.py:1334 (test_count_simulation_time_seconds_on_start_resets_counter)`, `test/cramph_test/test_statechart/test_statechart.py:1337 (test_count_simulation_time_seconds_on_start_resets_counter)`

#### `TickCounter.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L109-L113`](../../../../../cramph/src/cramph/monitors.py#L109-L113) (5 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self._counter`
- Key calls: `self._reached_target`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1308 (test_count_ticks_returns_false_until_target)`, `test/cramph_test/test_statechart/test_statechart.py:1309 (test_count_ticks_returns_false_until_target)`, `test/cramph_test/test_statechart/test_statechart.py:1310 (test_count_ticks_returns_false_until_target)`, `test/cramph_test/test_statechart/test_statechart.py:1323 (test_count_simulation_time_seconds_reaches_target_on_exact_tick)`, `test/cramph_test/test_statechart/test_statechart.py:1324 (test_count_simulation_time_seconds_reaches_target_on_exact_tick)` (+3 more)

#### `TickCounter._reached_target`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/monitors.py:L116-L119`](../../../../../cramph/src/cramph/monitors.py#L116-L119) (4 LOC)

```python
@abstractmethod
def _reached_target(self) -> bool
```

**Explanation:** Whether the counted target has been reached on the current tick.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.monitors.CountSimulationTimeSeconds._reached_target`, `cramph.monitors.CountTicks._reached_target`
- Intra-package callers: `cramph/src/cramph/monitors.py:111 (TickCounter.on_tick)`

### Class `CountSimulationTimeSeconds`

**Source:** [`cramph/src/cramph/monitors.py:L123-L137`](../../../../../cramph/src/cramph/monitors.py#L123-L137) | **Bases:** `TickCounter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 33 test

This node counts X seconds of simulation time (ticks * tick duration) and then turns
True.

Only counts while in state RUNNING.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seconds` | `float` | *(required)* | How many seconds of simulation time to count. |

#### `CountSimulationTimeSeconds._reached_target`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L136-L137`](../../../../../cramph/src/cramph/monitors.py#L136-L137) (2 LOC)

```python
def _reached_target(self) -> bool
```

**Explanation (Inherited from `cramph.monitors.TickCounter._reached_target`):** Whether the counted target has been reached on the current tick.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — Returns `self.context.require_tick_duration() * self._counter >= self.seconds`.

**Implementation Details:**
- Key calls: `self.context.require_tick_duration`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.monitors.TickCounter._reached_target) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.monitors.TickCounter._reached_target`

### Class `CountTicks`

**Source:** [`cramph/src/cramph/monitors.py:L141-L154`](../../../../../cramph/src/cramph/monitors.py#L141-L154) | **Bases:** `TickCounter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 18 prod, 50 test

This node counts `ticks`-many ticks and then turns True.

Only counts while in state RUNNING.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ticks` | `int` | *(required)* | Turns True after this many ticks. |

#### `CountTicks._reached_target`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L153-L154`](../../../../../cramph/src/cramph/monitors.py#L153-L154) (2 LOC)

```python
def _reached_target(self) -> bool
```

**Explanation (Inherited from `cramph.monitors.TickCounter._reached_target`):** Whether the counted target has been reached on the current tick.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — Returns `self._counter >= self.ticks`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.monitors.TickCounter._reached_target) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.monitors.TickCounter._reached_target`

### Class `Pulse`

**Source:** [`cramph/src/cramph/monitors.py:L161-L184`](../../../../../cramph/src/cramph/monitors.py#L161-L184) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 31 test

Will stay True for a single tick, then turn False.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_counter` | `int` | `field(default=0, init=False)` | Keeps track of how many ticks have passed since first True. |
| `length` | `int` | `1` | Number of ticks to stay True. |

#### `Pulse.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L176-L177`](../../../../../cramph/src/cramph/monitors.py#L176-L177) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._counter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `Pulse.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L179-L184`](../../../../../cramph/src/cramph/monitors.py#L179-L184) (6 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self._counter`, `self._triggered`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

### Class `CountNodeResets`

**Source:** [`cramph/src/cramph/monitors.py:L191-L233`](../../../../../cramph/src/cramph/monitors.py#L191-L233) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 14 test

Turns True once `node` has been reset `target` times.

Counts attempts rather than ticks, by watching the node re-enter NOT_STARTED. Its
count is never cleared, unlike the counters that reset themselves when they start,
so it survives the resets it is counting.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node whose resets are counted. |
| `target` | `int` | *(required)* | Number of resets after which this turns True. |
| `resets` | `int` | `field(default=0, init=False)` | Resets of `node` seen so far. |
| `_previous_life_cycle` | `LifeCycleValue \| None` | `field(default=None, init=False, repr=False)` | Life cycle state of `node` on the previous tick. |

#### `CountNodeResets.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/monitors.py:L222-L233`](../../../../../cramph/src/cramph/monitors.py#L222-L233) (12 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self._previous_life_cycle`, `self.resets`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`
