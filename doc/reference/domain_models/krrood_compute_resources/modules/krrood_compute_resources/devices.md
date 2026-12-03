[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.devices`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/devices.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/devices.py) (19 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Device` `StrEnum` classifying computation targets (`CENTRAL_PROCESSOR = "cpu"` and `GRAPHICS_PROCESSOR = "gpu"`) using JAX platform naming. It belongs to the `krrood_compute_resources` core boundary and has zero heavy dependencies, enabling `machine`, `experiments/circuit_learning`, and `krrood-probabilistic-models` to pass device types across scheduling, memory accounting, and training routines.

> **Module docstring:** The kinds of device a computation runs on.

## Contents

- **Classes:** [`Device`](#class-device) (0 methods)

## Classes

### Class `Device`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/devices.py:L13-L19`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/devices.py#L13-L19) | **Bases:** `StrEnum` | **Class references:** 22 prod, 23 test

The kind of device a computation runs on, valued as jax names its platform.

*No methods defined directly on this class (pure data/enum/marker class).*
