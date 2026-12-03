[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.annotator_parameters`

- **Source:** [`robokudo/src/robokudo/annotator_parameters.py`](../../../../../robokudo/src/robokudo/annotator_parameters.py) (23 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AnnotatorPredefinedParameters`, a class-level container holding global annotator toggles (`global_with_depth = True` and `global_with_visualization = True`). Accessed transparently through `BaseAnnotator.Descriptor.Parameters.__getattr__` whenever a parameter name begins with `global_`.

> **Module docstring:** Global parameter definitions for RoboKudo annotators.

This module provides predefined global configuration parameters that are used
across different annotators in RoboKudo. These parameters control common
functionality like depth processing and visualization.

## Contents

- **Classes:** [`AnnotatorPredefinedParameters`](#class-annotatorpredefinedparameters) (0 methods)

## Classes

### Class `AnnotatorPredefinedParameters`

**Source:** [`robokudo/src/robokudo/annotator_parameters.py:L10-L23`](../../../../../robokudo/src/robokudo/annotator_parameters.py#L10-L23) | **Class references:** 6 prod, 0 test

Global configuration parameters for annotators.

This class defines predefined parameters that are shared across all annotators.
These parameters control generic functionality and are not specific to any
particular vision method. For annotator-specific parameters, use the
Annotator.Parameters class of the respective annotator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `global_with_depth` | `bool` | `True` | Whether to use depth image and derived data (e.g. point clouds) |
| `global_with_visualization` | `bool` | `True` | Whether annotators should create visualizations of their results |

*No methods defined directly on this class (pure data/enum/marker class).*
