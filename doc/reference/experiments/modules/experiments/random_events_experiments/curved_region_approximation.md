[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.random_events_experiments.curved_region_approximation`

- **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py) (305 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 6 classes, 1 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Quantifies how accurately axis-aligned box unions (`CoveringApproximation`) capture curved Euclidean distance regions (`EuclideanDisc` inheriting `Cylinder` and `EuclideanBall` inheriting `Sphere`, under `CurvedRegion`). Subdivides diameters into `1, 2, 4, 8, 16` strips/slabs, makes the resulting `Event` disjoint to measure true algebraic term counts, computes `intersection_over_union = region.volume / event.size`, and renders a Typst figure (`RegionApproximationExperiment`, `main`).

> **Module docstring:** Measures how much of a ball or a disc a covering union of axis-aligned boxes captures,
against the number of simple sets the union spends.

The union always covers the region, so the fidelity it reports is a ratio no greater
than one.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`CurvedRegion`](#class-curvedregion) (3 methods), [`EuclideanDisc`](#class-euclideandisc) (1 methods), [`EuclideanBall`](#class-euclideanball) (1 methods), [`CoveringApproximation`](#class-coveringapproximation) (5 methods), [`RegionApproximationFidelity`](#class-regionapproximationfidelity) (0 methods), [`RegionApproximationExperiment`](#class-regionapproximationexperiment) (2 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L279-L301`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L279-L301) (23 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.random_events_experiments.curved_region_approximation`) that runs `RegionApproximationExperiment` on a unit `EuclideanBall` and unit-radius `EuclideanDisc` across `(1, 2, 4, 8, 16)` subdivisions and prints the resulting simple-set counts and IoU fidelities as a Typst figure.

**Contract (Docstring):** Prints how much of each region its representation captures at each number of terms.

> **Note:** The subdivisions stop at sixteen because of what it costs to *count* the
    terms, not because of what the representation costs: making a ball's union
    disjoint is itself the expensive step, and it is what the reported number is
    taken from.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(ExperimentsTable(experiment.run())).render_figure`, `TypstRenderer`, `ExperimentsTable`, `experiment.run`, `RegionApproximationExperiment`, `EuclideanBall`, `EuclideanDisc`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:305 (<module>)`

## Classes

### Class `CurvedRegion`

**Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L33-L72`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L33-L72) | **Bases:** `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 2 test

A region a threshold on a Euclidean distance describes, which no single box
captures.

The shape the region has is the one it inherits, so a region is placed and drawn
like any other shape, its volume is the one that shape states, and the boxes
covering it are ordinary bounding boxes.

#### `CurvedRegion.covering_boxes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L44-L48`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L44-L48) (5 LOC)

```python
@abstractmethod
def covering_boxes(self, subdivisions: int) -> tuple[VolumetricBoundingBox, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `subdivisions`: `int` — Number of parts each subdivided axis is cut into.

**Returns:** `tuple[VolumetricBoundingBox, ...]` — Boxes whose union covers the region.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.random_events_experiments.curved_region_approximation.EuclideanDisc.covering_boxes`, `experiments.random_events_experiments.curved_region_approximation.EuclideanBall.covering_boxes`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:167 (CoveringApproximation.boxes)`

#### `CurvedRegion.half_width_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L50-L60`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L50-L60) (11 LOC)

```python
def half_width_at(self, radius: float, lower: float, upper: float) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `radius`: `float` — Radius of the circle being cut into strips.
- `lower`: `float` — Lower bound of the strip.
- `upper`: `float` — Upper bound of the strip.

**Returns:** `float` — Half the width of the narrowest box covering the circle across that strip, which is taken at whichever end of the strip lies closest to the centre.

**Implementation Details:**
- Key calls: `math.sqrt`, `max`, `min`, `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:103 (EuclideanDisc.covering_boxes)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:137 (EuclideanBall.covering_boxes)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:134 (EuclideanBall.covering_boxes)`

#### `CurvedRegion.strips`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L62-L72`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L62-L72) (11 LOC)

```python
def strips(self, radius: float, subdivisions: int) -> list[tuple[float, float]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `radius`: `float` — Radius the strips span.
- `subdivisions`: `int` — Number of strips.

**Returns:** `list[tuple[float, float]]` — The bounds of each strip, spanning the whole diameter.

**Implementation Details:**
- Key calls: `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:102 (EuclideanDisc.covering_boxes)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:135 (EuclideanBall.covering_boxes)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:133 (EuclideanBall.covering_boxes)`

### Class `EuclideanDisc`

**Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L76-L104`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L76-L104) | **Bases:** `CurvedRegion`, `Cylinder` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 10 test

The region a threshold on a distance taken in a plane describes.

Such a region drawn in space is the disc extruded along the axis the distance leaves
out, which is a cylinder. That extrusion is a factor of both the region and its
covering, so it cancels out of the fidelity and what is measured is the disc's.

#### `EuclideanDisc.covering_boxes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L85-L104`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L85-L104) (20 LOC)

```python
def covering_boxes(self, subdivisions: int) -> tuple[VolumetricBoundingBox, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `subdivisions`: `int` — Number of strips the disc is cut into.

**Returns:** `tuple[VolumetricBoundingBox, ...]` — Boxes whose union covers the cylinder, one per strip, each spanning its whole height.

**Implementation Details:**
- Key calls: `tuple`, `VolumetricBoundingBox`, `self.strips`, `self.half_width_at`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.curved_region_approximation.CurvedRegion.covering_boxes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.curved_region_approximation.CurvedRegion.covering_boxes`

### Class `EuclideanBall`

**Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L108-L139`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L108-L139) | **Bases:** `CurvedRegion`, `Sphere` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 9 test

The region a threshold on a distance taken in space describes.

#### `EuclideanBall.covering_boxes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L113-L139`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L113-L139) (27 LOC)

```python
def covering_boxes(self, subdivisions: int) -> tuple[VolumetricBoundingBox, ...]
```

**Explanation:** Constructs a tuple of `subdivisions ** 2` axis-aligned `VolumetricBoundingBox` prisms covering a 3D `EuclideanBall`. Slices the sphere into `subdivisions` z-slabs via `self.strips`, computes each slab's enclosing circular cross-section radius `slab_radius` via `self.half_width_at`, and subdivides each slab's y-axis into `subdivisions` strips with enclosing x half-widths.

**Contract (Docstring):** A ball cut into slabs alone is not captured any better than one box captures a
disc, because each slab still holds a circular cross-section. Two axes therefore
have to be subdivided, which is why the cost grows as the square.

**Parameters:**
- `subdivisions`: `int` — Number of parts each of the two subdivided axes is cut into.

**Returns:** `tuple[VolumetricBoundingBox, ...]` — Boxes whose union covers the ball, one per slab and strip within it.

**Implementation Details:**
- Key calls: `tuple`, `VolumetricBoundingBox`, `self.strips`, `self.half_width_at`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.curved_region_approximation.CurvedRegion.covering_boxes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.curved_region_approximation.CurvedRegion.covering_boxes`

### Class `CoveringApproximation`

**Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L146-L197`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L146-L197) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

A covering union of boxes representing one curved region, and how much of it that
union captures.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `region` | `CurvedRegion` | *(required)* | The region being represented. |
| `subdivisions` | `int` | *(required)* | Number of parts each subdivided axis is cut into. |

#### `CoveringApproximation.boxes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L163-L167`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L163-L167) (5 LOC)

```python
@cached_property
def boxes(self) -> tuple[VolumetricBoundingBox, ...]
```

**Explanation:** Cached property returning `self.region.covering_boxes(self.subdivisions)`.

**Returns:** `tuple[VolumetricBoundingBox, ...]` — The boxes covering the region.

**Implementation Details:**
- Key calls: `self.region.covering_boxes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:176 (CoveringApproximation.event)`
- Test references: `test/experiments_test/test_curved_region_approximation.py:52 (test_single_box_costs_a_single_term)`, `test/experiments_test/test_curved_region_approximation.py:53 (test_single_box_costs_a_single_term)`, `test/experiments_test/test_curved_region_approximation.py:115 (test_a_disc_takes_one_box_per_strip_and_a_ball_one_per_strip_and_slab)`, `test/experiments_test/test_curved_region_approximation.py:116 (test_a_disc_takes_one_box_per_strip_and_a_ball_one_per_strip_and_slab)`, `test/experiments_test/test_curved_region_approximation.py:128 (test_representation_covers_the_whole_region)` (+1 more)

#### `CoveringApproximation.event`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L170-L177`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L170-L177) (8 LOC)

```python
@cached_property
def event(self) -> Event
```

**Explanation:** Cached property returning `Event.from_simple_sets(*[box.simple_event for box in self.boxes]).make_disjoint()`.

**Returns:** `Event` — The event representing the region, as a union of boxes made disjoint so that its terms are the terms a representation actually costs.

**Implementation Details:**
- Key calls: `Event.from_simple_sets(*[box.simple_event for box in self.boxes]).make_disjoint`, `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:184 (CoveringApproximation.simple_set_count)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:191 (CoveringApproximation.volume)`
- Test references: `test/experiments_test/test_curved_region_approximation.py:170 (test_reported_cost_is_the_number_of_terms_the_algebra_holds)`

#### `CoveringApproximation.simple_set_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L179-L184`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L179-L184) (6 LOC)

```python
def simple_set_count(self) -> int
```

**Explanation:** Implementation defined in source.

**Returns:** `int` — Number of terms the representation costs, which is what the algebra holds after the union is made disjoint and not how many boxes it was given.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:271 (RegionApproximationExperiment.measure)`

#### `CoveringApproximation.volume`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L186-L191`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L186-L191) (6 LOC)

```python
def volume(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — The volume the covering union encloses, which is the volume of the event the algebra holds rather than the sum over the boxes it was given.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:197 (CoveringApproximation.intersection_over_union)`
- Test references: `test/experiments_test/test_curved_region_approximation.py:148 (test_representation_never_claims_more_than_it_covers)`, `test/experiments_test/test_curved_region_approximation.py:182 (test_volume_of_the_representation_survives_being_made_disjoint)`

#### `CoveringApproximation.intersection_over_union`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L193-L197`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L193-L197) (5 LOC)

```python
def intersection_over_union(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — The fraction of the covering union that the region itself fills.

**Implementation Details:**
- Key calls: `self.volume`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:272 (RegionApproximationExperiment.measure)`
- Test references: `test/experiments_test/test_curved_region_approximation.py:44 (test_single_box_reproduces_the_fidelity_a_bounding_box_gives)`, `test/experiments_test/test_curved_region_approximation.py:45 (test_single_box_reproduces_the_fidelity_a_bounding_box_gives)`, `test/experiments_test/test_curved_region_approximation.py:65 (test_subdividing_captures_more_of_the_region)`, `test/experiments_test/test_curved_region_approximation.py:81 (test_what_is_not_captured_halves_when_the_subdivisions_double)`, `test/experiments_test/test_curved_region_approximation.py:102 (test_an_even_split_through_the_centre_buys_nothing)` (+1 more)

### Class `RegionApproximationFidelity`

**Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L204-L227`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L204-L227) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

How much of one curved region a covering union captures, and what it costs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `region` | `str` | *(required)* | The region being represented. |
| `subdivisions` | `int` | *(required)* | Number of parts each subdivided axis is cut into. |
| `simple_sets` | `int` | *(required)* | Number of terms the representation needs. |
| `intersection_over_union` | `float` | *(required)* | Fraction of the representation that the region itself fills. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RegionApproximationExperiment`

**Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L231-L273`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L231-L273) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Measures, for each region and each number of subdivisions, how much of the region
its representation captures and how many terms that takes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `regions` | `dict[str, CurvedRegion]` | *(required)* | The regions to represent, keyed by the name they are reported under. |
| `subdivision_counts` | `tuple[int, ...]` | *(required)* | Numbers of parts to cut each subdivided axis into. |

#### `RegionApproximationExperiment.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L247-L255`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L247-L255) (9 LOC)

```python
def run(self) -> list[RegionApproximationFidelity]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[RegionApproximationFidelity]` — One entry per region and number of subdivisions.

**Implementation Details:**
- Key calls: `self.measure`, `self.regions.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:296 (main)`
- Test references: `test/experiments_test/test_curved_region_approximation.py:165 (test_reported_cost_is_the_number_of_terms_the_algebra_holds)`, `test/experiments_test/test_curved_region_approximation.py:193 (test_every_region_is_reported_at_every_subdivision)`

#### `RegionApproximationExperiment.measure`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L258-L273`](../../../../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py#L258-L273) (16 LOC)

```python
@staticmethod
def measure(name: str, region: CurvedRegion, subdivisions: int) -> RegionApproximationFidelity
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — Name the region is reported under.
- `region`: `CurvedRegion` — The region being represented.
- `subdivisions`: `int` — Number of parts each subdivided axis is cut into.

**Returns:** `RegionApproximationFidelity` — What that representation captures and costs.

**Implementation Details:**
- Key calls: `RegionApproximationFidelity`, `approximation.simple_set_count`, `approximation.intersection_over_union`, `CoveringApproximation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:252 (RegionApproximationExperiment.run)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:28 (test_every_query_is_measured_once_in_order)`
