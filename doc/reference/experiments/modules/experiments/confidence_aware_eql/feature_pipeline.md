[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.confidence_aware_eql.feature_pipeline`

- **Source:** [`experiments/src/experiments/confidence_aware_eql/feature_pipeline.py`](../../../../../../experiments/src/experiments/confidence_aware_eql/feature_pipeline.py) (78 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 1 top-level functions, 1 total functions/methods (0 active, 1 test-only, 0 unreferenced)

## Overview

Bridges Semantic Digital Twin objects to a tabular pandas DataFrame (`extract_feature_dataframe`) containing stable `mass` and `class` (`ObjectClass`, `Feature` enums) columns by running KRROOD's `FeatureExtractor.from_instances`, `create_dataframe`, and `preprocess_dataframe`.

> **Module docstring:** Turn semantic objects into a feature dataframe for confidence-aware evaluation.

The out-of-distribution check needs the features of an object as a row of a dataframe.
This module bridges the semantic objects of a world to that dataframe: it hands the
objects to the `FeatureExtractor` and keeps the mass and the object class as the
features the confidence model is learned on.

## Contents

- **Top-Level Functions:** [`extract_feature_dataframe`](#extract_feature_dataframe)
- **Classes:** [`ObjectClass`](#class-objectclass) (0 methods), [`Feature`](#class-feature) (0 methods)

## Top-Level Functions

### `extract_feature_dataframe`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:L51-L78`](../../../../../../experiments/src/experiments/confidence_aware_eql/feature_pipeline.py#L51-L78) (28 LOC)

```python
def extract_feature_dataframe(objects: list[Any]) -> pd.DataFrame
```

**Explanation:** Converts a list of Semantic Digital Twin objects into a two-column pandas DataFrame (`Feature.MASS`, `Feature.CLASS`) for confidence-aware EQL experiments. Instantiates `FeatureExtractor.from_instances`, runs `create_dataframe` and `preprocess_dataframe` for JPT compatibility, locates the extracted column ending in `.mass`, and pairs its NumPy values with `ObjectClass(type(instance).__name__)` labels.

**Contract (Docstring):** Extract the mass and class of each object as a feature dataframe.

The `FeatureExtractor` reads the mapped attributes of each object, and its
own `preprocess_dataframe` is run on that extracted dataframe before any column is
selected, converting any boolean or enum-typed extracted attribute into a JPT-
compatible column. The mass is kept under a stable column name and the object class
is added as an `ObjectClass` column, while the remaining extracted attributes
are dropped.

**Parameters:**
- `objects`: `list[Any]` — The semantic objects whose features are extracted.

**Returns:** `pd.DataFrame` — One row per object with a mass and a class column.

**Implementation Details:**
- Key calls: `pd.DataFrame`, `extracted[mass_column].to_numpy`, `ObjectClass`, `type`, `next`, `name.endswith`, `extractor.preprocess_dataframe`, `extractor.create_dataframe`, `FeatureExtractor.from_instances`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/experiments_test/confidence_aware_eql/test_data_generation.py:99 (test_generated_objects_flow_into_the_feature_pipeline_unchanged)`

## Classes

### Class `ObjectClass`

**Source:** [`experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:L19-L29`](../../../../../../experiments/src/experiments/confidence_aware_eql/feature_pipeline.py#L19-L29) | **Bases:** `enum.StrEnum` | **Class references:** 1 prod, 2 test

The semantic-annotation classes the confidence model distinguishes.

A `enum.StrEnum`, so a member equals and hashes like its string value.
Enum members carry the class name as their value, so an instance's class is
looked up with `ObjectClass(type(instance).__name__)`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Feature`

**Source:** [`experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:L32-L48`](../../../../../../experiments/src/experiments/confidence_aware_eql/feature_pipeline.py#L32-L48) | **Bases:** `enum.StrEnum` | **Class references:** 2 prod, 0 test

The columns of the feature dataframe `extract_feature_dataframe` produces.

A `enum.StrEnum`, so a member equals and hashes like its string value: existing
code that indexes a column by its plain string name keeps working unchanged.

*No methods defined directly on this class (pure data/enum/marker class).*
