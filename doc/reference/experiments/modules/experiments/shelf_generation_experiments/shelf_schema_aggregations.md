[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.shelf_generation_experiments.shelf_schema_aggregations`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py) (64 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (0 active, 2 test-only, 0 unreferenced)

## Overview

Defines KRROOD `AggregationStatistic` classes (`RelationalCircuitExperimentShelfLayerAggregations.total_count`, `RelationalCircuitExperimentShelfAggregations.layer_count`) over `RelationalCircuitExperimentShelfLayer.objects` and `RelationalCircuitExperimentShelf.layers` so `RelationalProbabilisticCircuit` can discover, fit, and ground hierarchical shelf collections.

## Contents

- **Classes:** [`RelationalCircuitExperimentShelfLayerAggregations`](#class-relationalcircuitexperimentshelflayeraggregations) (1 methods), [`RelationalCircuitExperimentShelfAggregations`](#class-relationalcircuitexperimentshelfaggregations) (1 methods)

## Classes

### Class `RelationalCircuitExperimentShelfLayerAggregations`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:L21-L41`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py#L21-L41) | **Bases:** `AggregationStatistic[RelationalCircuitExperimentShelfLayer]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

Aggregation statistics over the objects on an RelationalCircuitExperimentShelfLayer.

#### `RelationalCircuitExperimentShelfLayerAggregations.total_count`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:L29-L41`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py#L29-L41) (13 LOC)

```python
@aggregation_statistic(variable(RelationalCircuitExperimentShelfLayer).objects)
def total_count(self) -> int
```

**Explanation:** Number of objects placed on the shelf layer.

> **Note:** The variable is declared over the *element* type. Naming the
    owning type instead matches nothing and counts zero, which is silent:
    the statistic still appears in the fitted model, so the layer and its
    objects merely end up independent.

**Returns:** `int` — Returns `object_count`.

**Implementation Details:**
- Key calls: `count(variable(RelationalCircuitExperimentObject2D, self.objects)).tolist`, `count`, `variable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema_aggregations.py:48 (test_a_layer_counts_the_objects_it_holds)`

### Class `RelationalCircuitExperimentShelfAggregations`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:L45-L64`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py#L45-L64) | **Bases:** `AggregationStatistic[RelationalCircuitExperimentShelf]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

Aggregation statistics over the layers of an RelationalCircuitExperimentShelf.

Declaring these is what makes a shelf's layers visible to fitting at all: a
collection with no aggregation statistic is skipped, leaving a shelf-rooted circuit
that models the shelf's own dimensions but nothing about what it holds.

#### `RelationalCircuitExperimentShelfAggregations.layer_count`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:L57-L64`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py#L57-L64) (8 LOC)

```python
@aggregation_statistic(variable(RelationalCircuitExperimentShelf).layers)
def layer_count(self) -> int
```

**Explanation:** Number of layers the shelf has.

**Returns:** `int` — Returns `count_of_layers`.

**Implementation Details:**
- Key calls: `count(variable(RelationalCircuitExperimentShelfLayer, self.layers)).tolist`, `count`, `variable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema_aggregations.py:68 (test_a_shelf_counts_the_layers_it_holds)`
