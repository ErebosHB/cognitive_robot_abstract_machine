[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.qualities.quality`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py) (358 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 22 total functions/methods (21 active, 1 test-only, 0 unreferenced)

## Overview

Models DUL/SOMA-inspired `Quality` objects (`Ripeness` with `RipenessStage`, `PhysicsQuality`, `MassDensity`, `MaterialElasticity`, `PhysicalThickness`) backed by `krrood.random_events.interval.SimpleInterval` value ranges and validated against per-quality scales via `closed_range` and `_reject_value_outside_scale`.

> **Module docstring:** Qualities of semantic annotations: aspects of a single bearer, such as the ripeness of a
fruit or the mass density of its flesh, that can change while the bearer stays the same.

Follows DUL and SOMA: a quality has a value in a region of its quality space, and named
regions of that space, such as `RipenessStage.RIPE`, classify the value.

## Contents

- **Classes:** [`Quality`](#class-quality) (2 methods), [`RipenessStage`](#class-ripenessstage) (0 methods), [`Ripeness`](#class-ripeness) (4 methods), [`PhysicsQuality`](#class-physicsquality) (0 methods), [`MassDensity`](#class-massdensity) (9 methods), [`MaterialElasticity`](#class-materialelasticity) (5 methods), [`PhysicalThickness`](#class-physicalthickness) (2 methods)

## Classes

### Class `Quality`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L30-L59`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L30-L59) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 9 test

An aspect of exactly one bearer that cannot exist without it and is not a part of it,
such as the ripeness of a fruit. Its value changes while the bearer stays the same.

> **Note:** Dispositions, such as being graspable, are not qualities here; they are
    mixins of the annotations that have them.

#### `Quality._reject_value_outside_scale`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L39-L48`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L39-L48) (10 LOC)

```python
def _reject_value_outside_scale(self, *, value: SimpleInterval, scale: SimpleInterval) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `SimpleInterval` — A value of this quality.
- `scale`: `SimpleInterval` — The scale `value` has to lie within.

**Returns:** `None`

**Implementation Details:**
- Key calls: `scale.intersection_with`, `QualityOutsideScale`
- Raises: `QualityOutsideScale` (If `value` reaches beyond `scale`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:114 (Ripeness.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:178 (MassDensity.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:276 (MaterialElasticity.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:281 (MaterialElasticity.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:349 (PhysicalThickness.__post_init__)`

#### `Quality.closed_range`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L51-L59`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L51-L59) (9 LOC)

```python
@staticmethod
def closed_range(*, lower: float, upper: float) -> SimpleInterval
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `lower`: `float` — The smallest measured value.
- `upper`: `float` — The largest measured value, equal to `lower` for a single one.

**Returns:** `SimpleInterval` — The closed interval the measured values of a quality spread over.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (51 sites) (cross-pkg: 0, intra-pkg: 51, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:195 (MassDensity.steel)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:203 (MassDensity.glass)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:211 (MassDensity.polyurethane_foam)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:219 (MassDensity.paper)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:227 (MassDensity.cardboard)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:235 (MassDensity.bread_crumb)` (+45 more)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:156 (test_a_perceived_quality_replaces_the_default)`

### Class `RipenessStage`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L65-L92`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L65-L92) | **Bases:** `Enum` | **Class references:** 3 prod, 13 test

The named stages of ripening, each the interval of `Ripeness.scale` it covers.

> **Note:** The boundaries between the stages are a convention of this model; no
    ontology or horticultural source fixes them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Ripeness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L96-L142`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L96-L142) | **Bases:** `Quality` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 16 test

How far a fruit has ripened, on one `scale` shared by every fruit.

Ripening is a gradient: each `RipenessStage` is an interval of the scale, and
`stage` classifies the value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `SimpleInterval` | *(required)* | The position of the ripeness on `scale`: a single point when it was measured, or the interval of a `RipenessStage` when only the stage is known. |

#### `Ripeness.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L110-L114`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L110-L114) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._reject_value_outside_scale`
- Raises: `QualityOutsideScale` (If the value reaches beyond `scale`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Ripeness.scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L117-L123`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L117-L123) (7 LOC)

```python
@classproperty
def scale(cls) -> SimpleInterval
```

**Explanation:** Class-level property returning `SimpleInterval.from_data(lower=0.0, upper=1.0, left=Bound.CLOSED, right=Bound.CLOSED)`.

**Returns:** `SimpleInterval` — The ripeness scale, from 0 at the start of ripening to 1 at its end.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:114 (Ripeness.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:110 (test_ripeness_beyond_the_scale_is_rejected)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:109 (test_ripeness_beyond_the_scale_is_rejected)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:127 (test_stages_cover_the_ripeness_scale_without_overlap)`

#### `Ripeness.from_stage`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L126-L131`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L126-L131) (6 LOC)

```python
@classmethod
def from_stage(cls, *, stage: RipenessStage) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stage`: `RipenessStage` — The stage the ripeness is known to lie in.

**Returns:** `Self` — A ripeness whose value is the whole interval of `stage`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_orm/test_fruit_persistence.py:60 (test_apple_keeps_its_ripeness_stage)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:67 (test_ripeness_known_only_by_its_stage_lies_in_that_stage)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:164 (test_ripeness_of_a_fruit_is_its_quality)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:223 (test_setting_a_quality_two_fields_accept_is_rejected)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:233 (test_field_name_chooses_between_quality_fields_that_accept_a_quality)`

#### `Ripeness.stage`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L134-L142`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L134-L142) (9 LOC)

```python
@property
def stage(self) -> RipenessStage
```

**Explanation:** Read-only property returning `stage`.

**Returns:** `RipenessStage` — The stage whose interval holds the whole value.

**Implementation Details:**
- Key calls: `RipenessInNoSingleStage`, `stage.value.intersection_with`
- Raises: `RipenessInNoSingleStage` (If no single stage holds the whole value.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 4)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:543 (USDStageParser.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:577 (USDStageParser.source_description)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:587 (USDStageParser._root_prim)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:609 (USDStageParser._top_level_prims)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:618 (USDStageParser._physics_joint_prims)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:916 (USDStageParser._link_prim)` (+3 more)
- Test references: `test/semantic_digital_twin_test/test_orm/test_fruit_persistence.py:64 (test_apple_keeps_its_ripeness_stage)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:67 (test_ripeness_known_only_by_its_stage_lies_in_that_stage)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:82 (test_measured_ripeness_lies_in_the_stage_containing_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:99 (test_ripeness_straddling_two_stages_has_no_single_stage)`

### Class `PhysicsQuality`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L149-L155`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L149-L155) | **Bases:** `Quality`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

A quality of its bearer's matter that physics acts on, such as its mass density or
its elasticity, which a physics simulation of the bearer reads.

> **Note:** Not every quality is one: the ripeness of a fruit is not.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MassDensity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L162-L242`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L162-L242) | **Bases:** `PhysicsQuality` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 33 prod, 13 test

The mass per volume of its bearer's material, in kilograms per cubic metre
:cite:`wikipedia_density`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `SimpleInterval` | *(required)* | The mass density on `scale`: a single point when it was measured, or the range its measurements spread over. |

#### `MassDensity.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L174-L178`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L174-L178) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._reject_value_outside_scale`
- Raises: `QualityOutsideScale` (If the value reaches beyond `scale`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MassDensity.scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L181-L187`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L181-L187) (7 LOC)

```python
@classproperty
def scale(cls) -> SimpleInterval
```

**Explanation:** Class-level property returning `SimpleInterval.from_data(lower=0.0, upper=float('inf'), left=Bound.OPEN, right=Bound.OPEN)`.

**Returns:** `SimpleInterval` — The mass density scale: every positive mass density.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:178 (MassDensity.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_material_qualities.py:85 (test_density_at_the_lower_end_of_its_scale_is_rejected)`

#### `MassDensity.steel`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L190-L195`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L190-L195) (6 LOC)

```python
@classproperty
def steel(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=7820.0, upper=7820.0))`.

**Returns:** `MassDensity` — The mass density of steel, from a handbook compilation :cite:`engineeringtoolbox_density_solids`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2303 (Cutlery)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2839 (CuttingKnife)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:197 (test_a_material_gives_a_new_quality_on_each_access)`

#### `MassDensity.glass`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L198-L203`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L198-L203) (6 LOC)

```python
@classproperty
def glass(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=2400.0, upper=2800.0))`.

**Returns:** `MassDensity` — The mass density of glass, from a handbook compilation :cite:`engineeringtoolbox_density_solids`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1058 (WineBottle)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:198 (test_a_material_gives_a_new_quality_on_each_access)`

#### `MassDensity.polyurethane_foam`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L206-L211`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L206-L211) (6 LOC)

```python
@classproperty
def polyurethane_foam(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=30.0, upper=30.0))`.

**Returns:** `MassDensity` — The mass density of polyurethane foam, from a handbook compilation :cite:`engineeringtoolbox_density_solids`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2896 (Sponge)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:199 (test_a_material_gives_a_new_quality_on_each_access)`

#### `MassDensity.paper`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L214-L219`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L214-L219) (6 LOC)

```python
@classproperty
def paper(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=700.0, upper=1150.0))`.

**Returns:** `MassDensity` — The mass density of paper, from a handbook compilation :cite:`engineeringtoolbox_density_solids`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2270 (Book)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:200 (test_a_material_gives_a_new_quality_on_each_access)`

#### `MassDensity.cardboard`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L222-L227`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L222-L227) (6 LOC)

```python
@classproperty
def cardboard(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=700.0, upper=700.0))`.

**Returns:** `MassDensity` — The mass density of cardboard, from a handbook compilation :cite:`engineeringtoolbox_density_solids`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2588 (Parcel)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:201 (test_a_material_gives_a_new_quality_on_each_access)`

#### `MassDensity.bread_crumb`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L230-L235`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L230-L235) (6 LOC)

```python
@classproperty
def bread_crumb(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=130.0, upper=340.0))`.

**Returns:** `MassDensity` — The apparent mass density of the crumb of five commercial breads :cite:`nussinovitch1990bread`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1187 (Bread)`

#### `MassDensity.milk`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L238-L242`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L238-L242) (5 LOC)

```python
@classproperty
def milk(cls) -> MassDensity
```

**Explanation:** Class-level property returning `cls(value=Quality.closed_range(lower=1027.0, upper=1033.0))`.

**Returns:** `MassDensity` — The mass density of milk at 20 °C :cite:`goff_milk_physical`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1267 (Milk)`
- Test references: `test/coraplex_test/test_bullet_world_demo_place_setting.py:48 (test_the_place_setting_rests_where_it_starts_and_where_it_is_laid)`

### Class `MaterialElasticity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L246-L326`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L246-L326) | **Bases:** `PhysicsQuality` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 16 test

How its bearer's material deforms under load and springs back, given by the two
constants that describe an isotropic linear elastic material
:cite:`wikipedia_linear_elasticity`.

> **Note:** Plant tissue is neither isotropic nor linear; the constants approximate it.

.. seealso:: :cite:t:`mohsenin1971physical`, §4.5 on ideal elastic behaviour, §4.9
    on viscoelasticity and §5.4 on Poisson's ratio.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `youngs_modulus` | `SimpleInterval` | *(required)* | The stiffness of the material when stretched or compressed along one axis, in pascals, on `youngs_modulus_scale`: a single point when measured, or a range :cite:`wikipedia_youngs_modulus`. |
| `poissons_ratio` | `SimpleInterval \| None` | `None` | How much the material narrows across a stretch relative to how much it lengthens, on `poissons_ratio_scale`: a single point when measured, a range, or `None` when it was not measured :cite:`wikipedia_poissons_ratio`. |

#### `MaterialElasticity.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L272-L283`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L272-L283) (12 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._reject_value_outside_scale`
- Raises: `QualityOutsideScale` (If a constant reaches beyond its scale.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MaterialElasticity.youngs_modulus_scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L286-L292`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L286-L292) (7 LOC)

```python
@classproperty
def youngs_modulus_scale(cls) -> SimpleInterval
```

**Explanation:** Class-level property returning `SimpleInterval.from_data(lower=0.0, upper=float('inf'), left=Bound.OPEN, right=Bound.OPEN)`.

**Returns:** `SimpleInterval` — The scale of Young's modulus: every positive stiffness.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:277 (MaterialElasticity.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_material_qualities.py:94 (test_youngs_modulus_at_the_lower_end_of_its_scale_is_rejected)`

#### `MaterialElasticity.poissons_ratio_scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L295-L302`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L295-L302) (8 LOC)

```python
@classproperty
def poissons_ratio_scale(cls) -> SimpleInterval
```

**Explanation:** Class-level property returning `SimpleInterval.from_data(lower=-1.0, upper=0.5, left=Bound.OPEN, right=Bound.OPEN)`.

**Returns:** `SimpleInterval` — The scale of Poisson's ratio: the range, from -1 to 1/2, in which an isotropic linear elastic material is stable :cite:`mott2009limits`.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:282 (MaterialElasticity.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_material_qualities.py:106 (test_poissons_ratio_at_the_upper_end_of_its_scale_is_rejected)`

#### `MaterialElasticity.steel`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L305-L314`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L305-L314) (10 LOC)

```python
@classproperty
def steel(cls) -> MaterialElasticity
```

**Explanation:** Class-level property returning `cls(youngs_modulus=Quality.closed_range(lower=200000000000.0, upper=200000000000.0), poissons_ratio=Quality.closed_range(lower=0.305, upper=0.305))`.

**Returns:** `MaterialElasticity` — The elastic constants of steel, from handbook compilations; the Poisson's ratio is that of 18-8 stainless steel :cite:`wikipedia_youngs_modulus,engineeringtoolbox_poissons_ratio`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2313 (Cutlery)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2849 (CuttingKnife)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:202 (test_a_material_gives_a_new_quality_on_each_access)`

#### `MaterialElasticity.glass`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L317-L326`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L317-L326) (10 LOC)

```python
@classproperty
def glass(cls) -> MaterialElasticity
```

**Explanation:** Class-level property returning `cls(youngs_modulus=Quality.closed_range(lower=47700000000.0, upper=83600000000.0), poissons_ratio=Quality.closed_range(lower=0.22, upper=0.22))`.

**Returns:** `MaterialElasticity` — The elastic constants of glass, from handbook compilations: the Young's modulus of float glass and the Poisson's ratio of soda glass :cite:`wikipedia_youngs_modulus,engineeringtoolbox_poissons_ratio`.

**Implementation Details:**
- Key calls: `cls`, `Quality.closed_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1068 (WineBottle)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:203 (test_a_material_gives_a_new_quality_on_each_access)`

### Class `PhysicalThickness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L333-L358`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L333-L358) | **Bases:** `PhysicsQuality` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 9 test

How thick its bearer, the outer covering of an object such as the peel of a fruit or
the shell of an egg, is across its surface, in metres.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `SimpleInterval` | *(required)* | The thickness on `scale`: a single point when it was measured, or the range its measurements spread over. |

#### `PhysicalThickness.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L345-L349`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L345-L349) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._reject_value_outside_scale`
- Raises: `QualityOutsideScale` (If the value reaches beyond `scale`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PhysicalThickness.scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L352-L358`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py#L352-L358) (7 LOC)

```python
@classproperty
def scale(cls) -> SimpleInterval
```

**Explanation:** Class-level property returning `SimpleInterval.from_data(lower=0.0, upper=float('inf'), left=Bound.OPEN, right=Bound.OPEN)`.

**Returns:** `SimpleInterval` — The thickness scale: every positive thickness.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:349 (PhysicalThickness.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_material_qualities.py:198 (test_thickness_at_the_lower_end_of_its_scale_is_rejected)`
