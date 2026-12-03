[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.byte_track_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/byte_track_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/byte_track_annotator.py) (187 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ByteTrackAnnotator`, a multi-object tracking annotator wrapping `ByteTrackTracker` and `supervision` (`sv.Detections`) to maintain consistent track IDs across sequential frames. It converts `ObjectHypothesis` ROIs, optional instance masks, and `Classification` annotations into `sv.Detections`, automatically resets the tracker when timestamps jump backwards during looped playback, and renders track boxes, masks, traces, and labels.

> **Module docstring:** Tracking of detected objects across pipeline ticks with ByteTrack.

## Contents

- **Classes:** [`ByteTrackAnnotator`](#class-bytetrackannotator) (3 methods)

## Classes

### Class `ByteTrackAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/byte_track_annotator.py:L29-L187`](../../../../../../robokudo/src/robokudo/annotators/byte_track_annotator.py#L29-L187) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

A ByteTrack annotator that tracks detected objects across pipeline ticks.

The annotator is capable of utilizing:

* ObjectHypothesis ROI
* ObjectHypothesis ROI + Mask
* ObjectHypothesis ROI + Mask + Classification annotation

#### `ByteTrackAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/byte_track_annotator.py:L40-L65`](../../../../../../robokudo/src/robokudo/annotators/byte_track_annotator.py#L40-L65) (26 LOC)

```python
def __init__(self, name: str='ByteTrackAnnotator') -> None
```

**Explanation:** Initializes `ByteTrackAnnotator` by constructing a `ByteTrackTracker` instance, resetting `last_ts` to `0.0` for backward-timestamp detection, and configuring `supervision` visualization helpers (`RichLabelAnnotator` plus ordered `BoxAnnotator`, `MaskAnnotator`, and `TraceAnnotator`). These renderers color-code bounding boxes and trajectories by track ID while coloring instance masks by detection index.

**Inherited Contract (`robokudo.annotators.core.BaseAnnotator.__init__`):** Initialize the BaseAnnotator.

Performs minimal one-time initialization of the annotator.

**Parameters:**
- `name`: `str` = `'ByteTrackAnnotator'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.label_annotator`, `self.last_ts`, `self.tracker`, `self.vis_annotators`
- Key calls: `sv.BoxAnnotator`, `sv.MaskAnnotator`, `sv.TraceAnnotator`, `sv.RichLabelAnnotator`, `ByteTrackTracker`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ByteTrackAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/byte_track_annotator.py:L67-L154`](../../../../../../robokudo/src/robokudo/annotators/byte_track_annotator.py#L67-L154) (88 LOC)

```python
def update(self) -> Status
```

**Explanation:** Fetches the `CameraObservation` and all `ObjectHypothesis` annotations from the CAS, resetting `self.tracker` whenever `timestamp_nanoseconds` moves backward (such as during looped playback). Builds a `supervision.Detections` payload from ROI corner boxes (`xyxy`), full-frame restored boolean masks if all hypotheses carry masks, and `Classification` class IDs/confidences/names when uniformly present; runs `self.tracker.update(detections)`, invokes `self.visualize`, and returns `Status.SUCCESS` (or `Status.FAILURE` if hypotheses lack ROIs).

**Inherited Contract (`robokudo.annotators.core.BaseAnnotator.update`):** Update the annotator state.

Called every time the behavior is ticked.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.last_ts`
- Key calls: `self.visualize`, `self.tracker.update`, `sv.Detections`, `len`, `np.zeros`, `np.full`, `enumerate`, `zip`, `logger.debug`, `cas.filter_by_type` (+12 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `ByteTrackAnnotator.visualize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/byte_track_annotator.py:L156-L187`](../../../../../../robokudo/src/robokudo/annotators/byte_track_annotator.py#L156-L187) (32 LOC)

```python
def visualize(self, *, tracked_detections: sv.Detections) -> None
```

**Explanation:** Deep-copies `CASViews.COLOR_IMAGE` and, when `tracked_detections.tracker_id` is non-empty, sequentially applies `self.vis_annotators` (boxes, masks, traces) followed by `self.label_annotator` with formatted `"<track_id>: <class_name|unknown> (<confidence>)"` labels. Stores the resulting annotated image in `self.get_annotator_output_struct()` for downstream display.

**Contract (Docstring):** Visualize the tracked detections and set the resulting image in the annotator output struct.

**Parameters:**
- `tracked_detections`: `sv.Detections` — The tracked detections to visualize.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `len`, `annotator.annotate`, `enumerate`, `labels.append`, `self.label_annotator.annotate`, `copy.deepcopy`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/byte_track_annotator.py:152 (ByteTrackAnnotator.update)`
