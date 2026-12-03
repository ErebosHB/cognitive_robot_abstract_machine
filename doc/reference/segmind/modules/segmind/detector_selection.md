[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.detector_selection`

- **Source:** [`segmind/src/segmind/detector_selection.py`](../../../../../segmind/src/segmind/detector_selection.py) (85 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `DetectorSelection`, a frozen dependency-resolving selector that computes a topologically ordered tuple of `AbstractDetector` subclasses for a segmentation run. It imports all five detector modules at module load time so `krrood.utils.recursive_subclasses(AbstractDetector)` discovers every concrete detector for `of_every_kind()`, while `of(*asked_for)` recursively resolves `get_required_detector_types()` so upstream detectors (e.g., `ContactDetector`, `SupportDetector`, `TranslationDetector`) are always scheduled before downstream consumers (`GraspDetector`, `ContainmentDetector`, `InsertionDetector`, `PickUpDetector`, `PlacingDetector`).

> **Module docstring:** Choosing the detectors a run uses from what it is asked to detect.

Every kind of detector has to be defined before the kinds are searched, which is what
the imports of the detector modules below are for.

## Contents

- **Classes:** [`DetectorSelection`](#class-detectorselection) (3 methods)

## Classes

### Class `DetectorSelection`

**Source:** [`segmind/src/segmind/detector_selection.py:L27-L85`](../../../../../segmind/src/segmind/detector_selection.py#L27-L85) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 17 test

The kinds of detector a run uses: those asked for and every kind they are read from.

Asking for what is to be detected is enough. A pick-up is read from supports and
translations, so asking for pick-ups brings their detectors along; a detector that
can use grasps as well, but does not need them, does not bring grasps along.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `detector_types` | `tuple[type[AbstractDetector], ...]` | *(required)* | Every kind chosen, each after the kinds it is read from. |

#### `DetectorSelection.of_every_kind`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detector_selection.py:L42-L61`](../../../../../segmind/src/segmind/detector_selection.py#L42-L61) (20 LOC)

```python
@classmethod
def of_every_kind(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — Every concrete kind of detector SegMind defines, each after the kinds it is read from.

**Implementation Details:**
- Key calls: `cls.of`, `recursive_subclasses`, `inspect.isabstract`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:117 (Segmind.create_for_bodies)`
- Test references: `test/segmind_test/test_detectors/test_detector_selection.py:128 (test_everything_holds_every_kind_of_detector_segmind_defines)`, `test/segmind_test/test_detectors/test_detector_selection.py:141 (test_everything_holds_no_kind_that_is_abstract_or_defined_elsewhere)`, `test/segmind_test/test_detectors/test_detector_selection.py:149 (test_everything_ticks_each_kind_after_what_it_is_read_from)`, `test/segmind_test/test_event_segmentation.py:444 (test_watching_bodies_ticks_every_object_detector_for_each_body)`, `test/segmind_test/test_event_segmentation.py:470 (test_watching_bodies_combines_their_events_once_for_all_of_them)`

#### `DetectorSelection.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detector_selection.py:L64-L72`](../../../../../segmind/src/segmind/detector_selection.py#L64-L72) (9 LOC)

```python
@classmethod
def of(cls, *asked_for: type[AbstractDetector]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*asked_for`: `type[AbstractDetector]` — The kinds of detector a run is asked to use.

**Returns:** `Self` — Those kinds and everything they need.

**Implementation Details:**
- Key calls: `cls`, `tuple`, `cls._choose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `segmind/src/segmind/detector_selection.py:54 (DetectorSelection.of_every_kind)`, `segmind/src/segmind/event_segmentation.py:115 (Segmind.create_for_bodies)`
- Test references: `test/segmind_test/test_detectors/test_detector_selection.py:56 (test_asking_for_pick_ups_brings_what_they_are_read_from)`, `test/segmind_test/test_detectors/test_detector_selection.py:66 (test_grasping_is_brought_along_only_when_asked_for)`, `test/segmind_test/test_detectors/test_detector_selection.py:75 (test_asking_for_grasps_brings_the_contacts_they_are_read_from)`, `test/segmind_test/test_detectors/test_detector_selection.py:81 (test_insertions_bring_contact_containment_and_the_supports_it_is_read_from)`, `test/segmind_test/test_detectors/test_detector_selection.py:96 (test_containment_brings_the_supports_it_is_read_from)` (+5 more)

#### `DetectorSelection._choose`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detector_selection.py:L75-L85`](../../../../../segmind/src/segmind/detector_selection.py#L75-L85) (11 LOC)

```python
@classmethod
def _choose(cls, detector_type: type[AbstractDetector], chosen: list[type[AbstractDetector]]) -> None
```

**Explanation:** Add `detector_type` to `chosen` after what it is read from.

**Parameters:**
- `detector_type`: `type[AbstractDetector]`
- `chosen`: `list[type[AbstractDetector]]`

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `chosen.append`, `detector_type.get_required_detector_types`, `cls._choose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detector_selection.py:71 (DetectorSelection.of)`
