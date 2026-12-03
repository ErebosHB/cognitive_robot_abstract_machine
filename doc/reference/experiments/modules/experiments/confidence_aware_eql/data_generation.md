[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.confidence_aware_eql.data_generation`

- **Source:** [`experiments/src/experiments/confidence_aware_eql/data_generation.py`](../../../../../../experiments/src/experiments/confidence_aware_eql/data_generation.py) (81 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 1 top-level functions, 2 total functions/methods (1 active, 1 test-only, 0 unreferenced)

## Overview

Generates synthetic Semantic Digital Twin (`Cup`, `Pot`, etc.) object populations with Gaussian-distributed inertial masses (`MassDistribution`, `generate_familiar_objects`) by driving KRROOD's `ProbabilisticBackend` and `DictRegistry` with a nested EQL query (`a(cls)(root=a(Body)(inertial=an(Inertial)(mass=...)))`) and a `fully_factorized` circuit.

> **Module docstring:** Generate real SDT objects with sampled masses for the confidence-aware pipeline.

The confidence model needs a population of "familiar" objects to fit on. Rather than
hand-authoring them, this module drives EQL's `ProbabilisticBackend` with a
nested query on a class' root body inertial mass, so it constructs real objects
(`Cup`, `Pot`, ...) whose mass is drawn from a chosen Gaussian.

## Contents

- **Top-Level Functions:** [`generate_familiar_objects`](#generate_familiar_objects)
- **Classes:** [`MassDistribution`](#class-massdistribution) (1 methods)

## Top-Level Functions

### `generate_familiar_objects`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/confidence_aware_eql/data_generation.py:L71-L81`](../../../../../../experiments/src/experiments/confidence_aware_eql/data_generation.py#L71-L81) (11 LOC)

```python
def generate_familiar_objects(mass_distributions: list[MassDistribution]) -> list[Any]
```

**Explanation:** Generate real SDT objects with sampled masses via EQL's probabilistic backend.

**Parameters:**
- `mass_distributions`: `list[MassDistribution]` — The per-class distributions to sample objects from.

**Returns:** `list[Any]` — The generated objects, grouped by distribution in the given order.

**Implementation Details:**
- Key calls: `generated_objects.extend`, `distribution.generate_objects`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/experiments_test/confidence_aware_eql/test_data_generation.py:64 (test_generate_familiar_objects_returns_the_requested_count_per_class)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:73 (test_generated_masses_are_sampled_within_a_plausible_range)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:98 (test_generated_objects_flow_into_the_feature_pipeline_unchanged)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:109 (test_generated_objects_flow_into_the_confidence_model_unchanged)`

## Classes

### Class `MassDistribution`

**Source:** [`experiments/src/experiments/confidence_aware_eql/data_generation.py:L25-L68`](../../../../../../experiments/src/experiments/confidence_aware_eql/data_generation.py#L25-L68) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

The familiar mass distribution to sample one class' objects from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_class` | `type` | *(required)* | The semantic-annotation class to generate, e.g. `Cup` or `Pot`. |
| `mean` | `float` | *(required)* | The mean mass, in kilograms, familiar objects of this class are sampled around. |
| `standard_deviation` | `float` | *(required)* | The standard deviation of the mass, in kilograms, familiar objects are sampled with. |
| `number_of_samples` | `int` | *(required)* | How many objects of this class to generate. |

#### `MassDistribution.generate_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/confidence_aware_eql/data_generation.py:L46-L68`](../../../../../../experiments/src/experiments/confidence_aware_eql/data_generation.py#L46-L68) (23 LOC)

```python
def generate_objects(self) -> list[Any]
```

**Explanation:** Sample `number_of_samples` objects of `object_class`.

The mass leaf comes directly from the query's single underspecified variable,
rather than a name reconstructed by hand, so it can never drift from what EQL
actually produces.

**Returns:** `list[Any]` — The generated objects.

**Implementation Details:**
- Key calls: `list`, `backend.evaluate`, `ProbabilisticBackend`, `DictRegistry`, `fully_factorized`, `parameters.variables.values`, `UnderspecifiedParameters`, `query.limit`, `a(self.object_class)`, `a` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/confidence_aware_eql/data_generation.py:80 (generate_familiar_objects)`
