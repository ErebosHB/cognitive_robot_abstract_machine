[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.statecharts.segmind_statechart`

- **Source:** [`segmind/src/segmind/statecharts/segmind_statechart.py`](../../../../../../segmind/src/segmind/statecharts/segmind_statechart.py) (53 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `DetectorStatechartBuilder`, a thin builder dataclass that packages a list of `AbstractDetector` nodes (defaulting to `ContactDetector`, `SupportDetector`, `ContainmentDetector`, `TranslationDetector`, `PlacingDetector`, `InsertionDetector`, and `PickUpDetector`—excluding rotation, grasp, and opening detectors) into a `cramph.statechart.Statechart` bound to a `StatechartContext`. Used by `Segmind.__post_init__` and test harnesses to assemble runnable detector statecharts.

## Contents

- **Classes:** [`DetectorStatechartBuilder`](#class-detectorstatechartbuilder) (1 methods)

## Classes

### Class `DetectorStatechartBuilder`

**Source:** [`segmind/src/segmind/statecharts/segmind_statechart.py:L24-L53`](../../../../../../segmind/src/segmind/statecharts/segmind_statechart.py#L24-L53) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 33 test

Builds a statechart that runs detectors against a shared
`segmind.detectors.base.SegmindContext`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `detectors` | `list[AbstractDetector]` | `field(default_factory=lambda: [ContactDetector(), SupportDetector(), ContainmentDetector(), TranslationDetector(), PlacingDetector(), InsertionDetector(), PickUpDetector()])` | The detectors the statechart runs; by default every detector except the rotation detectors. |

#### `DetectorStatechartBuilder.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/statecharts/segmind_statechart.py:L46-L53`](../../../../../../segmind/src/segmind/statecharts/segmind_statechart.py#L46-L53) (8 LOC)

```python
def build(self, context: StatechartContext) -> Statechart
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `context`: `StatechartContext` — The context of the executor that runs the statechart.

**Returns:** `Statechart` — A statechart holding `detectors` as its nodes.

**Implementation Details:**
- Key calls: `statechart.add_nodes`, `Statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 25)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:92 (Segmind.__post_init__)`
- Test references: `test/segmind_test/test_detectors/test_detectors_reporting_both_ends.py:58 (_ticking)`, `test/segmind_test/test_detectors/test_grasps.py:135 (_executor_for)`, `test/segmind_test/test_detectors/test_openings.py:91 (segmenting_executor)`, `test/segmind_test/test_detectors/test_pick_ups.py:138 (_pick_ups_concluded_beside_a_grasp_detector)`, `test/segmind_test/test_detectors/test_robot_bodies.py:118 (_supporters_detected_for)` (+20 more)
