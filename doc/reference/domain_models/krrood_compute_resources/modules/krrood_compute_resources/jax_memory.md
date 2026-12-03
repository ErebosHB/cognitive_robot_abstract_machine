[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.jax_memory`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py) (42 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Optional `[jax]` extra module implementing `JaxDeviceMemory` (a `DeviceMemory` subclass) and the `JaxMemoryStatistic` `StrEnum` (`bytes_limit`, `bytes_in_use`). It queries `jax.Device.memory_stats()` to compute allocatable bytes on a JAX accelerator, used by `krrood-probabilistic-models` (`jax_circuit_parameter_learning`) and `experiments/circuit_learning` (`methods.py`) to size mini-batches.

> **Module docstring:** The memory of the accelerators jax stores arrays on.

## Contents

- **Classes:** [`JaxMemoryStatistic`](#class-jaxmemorystatistic) (0 methods), [`JaxDeviceMemory`](#class-jaxdevicememory) (1 methods)

## Classes

### Class `JaxMemoryStatistic`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py:L18-L24`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py#L18-L24) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The entries of `jax.Device.memory_stats` that are read, each in bytes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JaxDeviceMemory`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py:L28-L42`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py#L28-L42) | **Bases:** `DeviceMemory` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The memory of an accelerator jax stores arrays on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `device` | `jax.Device` | *(required)* | The accelerator. |

#### `JaxDeviceMemory.free_bytes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py:L38-L42`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py#L38-L42) (5 LOC)

```python
def free_bytes(self) -> int
```

**Explanation:** Queries `self.device.memory_stats()` on the JAX accelerator and returns `bytes_limit - bytes_in_use` (indexed via `JaxMemoryStatistic.LIMIT` and `JaxMemoryStatistic.IN_USE`). Implements `DeviceMemory.free_bytes` for JAX GPU/TPU devices used by `jax_circuit_parameter_learning` and `experiments/circuit_learning/methods.py`.

**Returns:** `int` — The number of bytes that can still be allocated on the device.

**Implementation Details:**
- Key calls: `self.device.memory_stats`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_compute_resources.memory.DeviceMemory.free_bytes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.memory.DeviceMemory.free_bytes`
