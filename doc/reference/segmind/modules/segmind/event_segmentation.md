[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.event_segmentation`

- **Source:** [`segmind/src/segmind/event_segmentation.py`](../../../../../segmind/src/segmind/event_segmentation.py) (272 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 15 total functions/methods (13 active, 2 test-only, 0 unreferenced)

## Overview

Provides the primary high-level runtime facade `Segmind`, a context manager that compiles selected detector nodes into a `cramph.StatechartExecutor` (configured with `EpisodeSegmentation`) and ticks them on a background daemon thread while a robot plan or simulation runs. Exposes factory constructors `create_for_bodies` and `create_for_semantic_annotation_types` (used cross-package by `coraplex` demos), adapts inter-tick sleep duration so watching never holds `world._world_lock` for more than half the run, drains `ticks_to_see_the_world_at_rest` final ticks on `stop()`, and logs all detected events on context exit.

> **Module docstring:** SegMind itself: what it watches and what it is asked to detect while a run goes on.

## Contents

- **Classes:** [`Segmind`](#class-segmind) (15 methods)

## Classes

### Class `Segmind`

**Source:** [`segmind/src/segmind/event_segmentation.py:L33-L272`](../../../../../segmind/src/segmind/event_segmentation.py#L33-L272) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 19 test

SegMind segmenting a run into events while it goes on.

Entering it starts ticking the detectors on a thread of their own, and leaving it
stops them and reports what they detected, so a run states what it wants watched and
what it wants detected, and keeps the rest to its plan.

A tick holds the world's lock, so it never reads the world while another thread is
in the middle of changing it. Ticks begin `tick_period` apart, so the share of
the run spent watching falls as ticks get cheaper, and every tick is followed by a
pause at least as long as the tick, so a plan changing the world keeps going while
it is watched.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world the run takes place in. |
| `detectors` | `list[AbstractDetector]` | *(required)* | The detectors ticked. |
| `tick_period` | `float` | `field(kw_only=True, default=0.5)` | The time, in seconds, from the start of one tick to the start of the next.  A tick that takes longer than half of it is followed by a pause as long as the tick took instead, so watching never holds the world for more than half the run. |
| `pause_between_ticks` | `float` | `field(kw_only=True, default=0.01)` | The least time, in seconds, the world is left to other threads after a tick. |
| `executor` | `StatechartExecutor` | `field(init=False)` | Compiles and ticks the detectors. |
| `stopping` | `threading.Event` | `field(init=False, default_factory=threading.Event)` | Set when the detectors are to stop being ticked. |
| `thread` | `threading.Thread \| None` | `field(init=False, default=None)` | The thread the detectors are ticked on, once started. |

#### `Segmind.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/event_segmentation.py:L86-L95`](../../../../../segmind/src/segmind/event_segmentation.py#L86-L95) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Constructs the internal `cramph.executor.StatechartExecutor` bound to `StatechartContext(world=self.world)` with an `EpisodeSegmentation()` extension (which installs `SegmindContext` and detects holes), then builds and compiles a `cramph.Statechart` containing `self.detectors` via `DetectorStatechartBuilder`. Prepares `Segmind` so `tick()` or `start()` can run immediately after construction.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.executor`
- Key calls: `self.executor.compile`, `DetectorStatechartBuilder(self.detectors).build`, `DetectorStatechartBuilder`, `StatechartExecutor`, `StatechartContext`, `EpisodeSegmentation`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Segmind.create_for_bodies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L98-L126`](../../../../../segmind/src/segmind/event_segmentation.py#L98-L126) (29 LOC)

```python
@classmethod
def create_for_bodies(cls, world: World, bodies: Sequence[Body], detector_types: Sequence[type[AbstractDetector]]=()) -> Self
```

**Explanation:** Factory classmethod that constructs a `Segmind` instance watching a specific sequence of `bodies` in `world`. Resolves the topologically ordered detector classes via `DetectorSelection.of(*detector_types)` (or `DetectorSelection.of_every_kind()` when `detector_types` is empty), instantiates nodes via each class's `create_for_run(bodies, selection.detector_types)` (creating one node per body for body detectors and one shared node for `EventCombiningDetector` subclasses), and returns `cls(world=world, detectors=detectors)`.

**Contract (Docstring):** SegMind detecting what happens to `bodies`.

**Parameters:**
- `world`: `World` — The world the run takes place in.
- `bodies`: `Sequence[Body]` — The bodies the run handles, which the detectors watch.
- `detector_types`: `Sequence[type[AbstractDetector]]` = `()` — The kinds of detector asked for. Every kind they are read from is brought along (see `segmind.detector_selection.DetectorSelection`), so asking for what is to be detected is enough. Without any, every kind SegMind defines.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `detector_type.create_for_run`, `DetectorSelection.of`, `DetectorSelection.of_every_kind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:156 (Segmind.create_for_semantic_annotation_types)`
- Test references: `test/segmind_test/test_event_segmentation.py:132 (test_a_run_is_given_every_detector_what_it_asks_for_is_read_from)`, `test/segmind_test/test_event_segmentation.py:145 (test_what_happens_while_a_run_is_watched_is_detected)`, `test/segmind_test/test_event_segmentation.py:448 (test_watching_bodies_ticks_every_object_detector_for_each_body)`, `test/segmind_test/test_event_segmentation.py:474 (test_watching_bodies_combines_their_events_once_for_all_of_them)`, `test/segmind_test/test_event_segmentation.py:493 (test_watching_for_what_is_asked_watches_each_body_with_what_that_is_read_from)`

#### `Segmind.create_for_semantic_annotation_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L129-L156`](../../../../../segmind/src/segmind/event_segmentation.py#L129-L156) (28 LOC)

```python
@classmethod
def create_for_semantic_annotation_types(cls, world: World, semantic_annotation_types: Sequence[type[SemanticAnnotation]], detector_types: Sequence[type[AbstractDetector]]=()) -> Self
```

**Explanation:** High-level factory classmethod that resolves every body belonging to the requested `semantic_annotation_types` in `world` via `world.get_semantic_annotations_by_type`, raising `NoSemanticAnnotationToWatch` if any requested annotation type has zero matches in the world. Deduplicates the collected bodies while preserving order (`dict.fromkeys`) and delegates to `create_for_bodies`. This is SegMind's primary cross-package production entry point, invoked by `coraplex/demos/coraplex_bullet_world_demo/demo.py` (`BulletWorldDemonstration.segment_events`) to watch the milk, bowl, and spoon during robot execution.

**Contract (Docstring):** SegMind watching the bodies of every semantic annotation of the types a run
names.

**Parameters:**
- `world`: `World` — The world the run takes place in.
- `semantic_annotation_types`: `Sequence[type[SemanticAnnotation]]` — The types whose annotations in `world` have their bodies watched.
- `detector_types`: `Sequence[type[AbstractDetector]]` = `()` — The kinds of detector asked for.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.create_for_bodies`, `list`, `dict.fromkeys`, `world.get_semantic_annotations_by_type`, `NoSemanticAnnotationToWatch`, `bodies.extend`
- Raises: `NoSemanticAnnotationToWatch` (When `world` holds no annotation of a type asked for.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:330 (BulletWorldDemonstration.segment_events)`
- Test references: `test/segmind_test/test_event_segmentation.py:88 (test_a_run_watches_the_bodies_of_every_annotation_of_a_type_it_names)`, `test/segmind_test/test_event_segmentation.py:98 (test_a_body_annotated_by_two_of_the_types_named_is_watched_once)`, `test/segmind_test/test_event_segmentation.py:109 (test_a_run_cannot_watch_a_type_the_world_holds_no_annotation_of)`, `test/segmind_test/test_event_segmentation.py:120 (test_a_type_the_world_holds_no_annotation_of_is_reported_like_any_cram_error)`

#### `Segmind.watched_bodies`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/event_segmentation.py:L159-L169`](../../../../../segmind/src/segmind/event_segmentation.py#L159-L169) (11 LOC)

```python
@property
def watched_bodies(self) -> list[Body]
```

**Explanation:** The bodies the detectors watch, each named once, in the order they are ticked.

**Returns:** `list[Body]` — Returns `list(dict.fromkeys((detector.tracked_object for detector in self.detectors if detector.tracked_object is not None)))`.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_event_segmentation.py:90 (test_a_run_watches_the_bodies_of_every_annotation_of_a_type_it_names)`, `test/segmind_test/test_event_segmentation.py:100 (test_a_body_annotated_by_two_of_the_types_named_is_watched_once)`

#### `Segmind.detector_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L172-L178`](../../../../../segmind/src/segmind/event_segmentation.py#L172-L178) (7 LOC)

```python
@property
def detector_names(self) -> list[str]
```

**Explanation:** The kinds of detector ticked, each named once, in the order they are ticked.

**Returns:** `list[str]` — Returns `list(dict.fromkeys((type(detector).__name__ for detector in self.detectors)))`.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:266 (Segmind.__enter__)`
- Test references: `test/segmind_test/test_event_segmentation.py:136 (test_a_run_is_given_every_detector_what_it_asks_for_is_read_from)`

#### `Segmind.event_logger`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L181-L187`](../../../../../segmind/src/segmind/event_segmentation.py#L181-L187) (7 LOC)

```python
@property
def event_logger(self) -> EventLogger
```

**Explanation:** The logger holding every event the detectors detected.

**Returns:** `EventLogger` — Returns `self.executor.context.require_extension(extension_type=SegmindContext).logger`.

**Implementation Details:**
- Key calls: `self.executor.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:262 (Segmind.report_detected_events)`
- Test references: `test/segmind_test/test_event_segmentation.py:147 (test_what_happens_while_a_run_is_watched_is_detected)`, `test/segmind_test/test_event_segmentation.py:164 (test_what_happens_while_a_run_is_watched_is_detected)`, `test/segmind_test/test_event_segmentation.py:249 (test_a_body_moved_while_watched_is_seen_translating)`, `test/segmind_test/test_event_segmentation.py:265 (test_a_body_moved_while_watched_is_seen_translating)`, `test/segmind_test/test_event_segmentation.py:406 (test_a_body_that_stopped_as_watching_ends_is_seen_at_rest)` (+1 more)

#### `Segmind.ticks_to_see_the_world_at_rest`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L190-L202`](../../../../../segmind/src/segmind/event_segmentation.py#L190-L202) (13 LOC)

```python
@property
def ticks_to_see_the_world_at_rest(self) -> int
```

**Explanation:** How many ticks of a still world the detectors need to conclude what it ended in:
the longest motion window among them, and at least one.

**Returns:** `int` — Returns `max([detector.window_size for detector in self.detectors if isinstance(detector, MotionDetector)], default=1)`.

**Implementation Details:**
- Key calls: `max`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:245 (Segmind._tick_until_stopped)`

#### `Segmind.is_watching`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/event_segmentation.py:L205-L209`](../../../../../segmind/src/segmind/event_segmentation.py#L205-L209) (5 LOC)

```python
@property
def is_watching(self) -> bool
```

**Explanation:** Whether the detectors are being ticked on their thread.

**Returns:** `bool` — Returns `self.thread is not None and self.thread.is_alive()`.

**Implementation Details:**
- Key calls: `self.thread.is_alive`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_event_segmentation.py:432 (test_stopping_ends_the_watching_thread)`

#### `Segmind.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L211-L216`](../../../../../segmind/src/segmind/event_segmentation.py#L211-L216) (6 LOC)

```python
def tick(self) -> None
```

**Explanation:** Tick the detectors once, while no other thread changes the world.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.executor.tick`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:240 (Segmind._tick_until_stopped)`, `segmind/src/segmind/event_segmentation.py:246 (Segmind._tick_until_stopped)`

#### `Segmind.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L218-L224`](../../../../../segmind/src/segmind/event_segmentation.py#L218-L224) (7 LOC)

```python
def start(self) -> None
```

**Explanation:** Start ticking the detectors on a thread of their own.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.thread`
- Key calls: `self.thread.start`, `threading.Thread`, `self.stopping.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:267 (Segmind.__enter__)`

#### `Segmind.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L226-L231`](../../../../../segmind/src/segmind/event_segmentation.py#L226-L231) (6 LOC)

```python
def stop(self) -> None
```

**Explanation:** Stop ticking the detectors, once they have seen the world at rest.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.thread.join`, `self.stopping.set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:271 (Segmind.__exit__)`

#### `Segmind._tick_until_stopped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L233-L246`](../../../../../segmind/src/segmind/event_segmentation.py#L233-L246) (14 LOC)

```python
def _tick_until_stopped(self) -> None
```

**Explanation:** Tick the detectors until told to stop, then as long as they need to see the
world at rest.

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `self.tick`, `self.stopping.is_set`, `time.monotonic`, `self.stopping.wait`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:223 (Segmind.start)`

#### `Segmind.report_detected_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_segmentation.py:L248-L263`](../../../../../segmind/src/segmind/event_segmentation.py#L248-L263) (16 LOC)

```python
def report_detected_events(self) -> None
```

**Explanation:** Put every event detected on the console, which is where a run is read.

SegMind reports what it detected at debug level, which nothing shows by default,
and a run that already has a handler of its own would otherwise show each event
through both.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.event_logger.print_events`, `detected_events.addHandler`, `logging.StreamHandler`, `detected_events.setLevel`, `logging.getLogger`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:272 (Segmind.__exit__)`

#### `Segmind.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/event_segmentation.py:L265-L268`](../../../../../segmind/src/segmind/event_segmentation.py#L265-L268) (4 LOC)

```python
def __enter__(self) -> Self
```

**Explanation:** Context-manager entry hook that logs the active `detector_names` at `INFO` level, launches the background detector-ticking thread via `self.start()`, and returns `self`. Used by `coraplex.demonstrations.Demonstration.run` to wrap statechart plan compilation and execution inside `with event_segmentation:`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.start`, `logger.info`, `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Segmind.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/event_segmentation.py:L270-L272`](../../../../../segmind/src/segmind/event_segmentation.py#L270-L272) (3 LOC)

```python
def __exit__(self, exception_type, exception, traceback) -> None
```

**Explanation:** Context-manager exit hook that cleanly stops the background watching thread via `self.stop()` (which drains `ticks_to_see_the_world_at_rest` final ticks so motion windows settle) and prints every detected event to the console via `self.report_detected_events()`. Guarantees complete event reporting whether the wrapped robot plan finishes normally or raises an exception.

**Parameters:**
- `exception_type`
- `exception`
- `traceback`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.report_detected_events`, `self.stop`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
