[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.torch_memory`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py) (39 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Optional `[torch]` extra module implementing `TorchDeviceMemory` (a `PeakTrackingMemory` subclass) over a `torch.device`. Wraps `torch.cuda.mem_get_info`, `memory_allocated`, `max_memory_allocated`, and `reset_peak_memory_stats` to support memory probing in `krrood-probabilistic-models` (`TorchCircuitParameterLearning.probe_step_bytes`) and GPU budgeting in `experiments/circuit_learning/runner.py`.

> **Module docstring:** The memory of the CUDA devices torch stores tensors on.

## Contents

- **Classes:** [`TorchDeviceMemory`](#class-torchdevicememory) (4 methods)

## Classes

### Class `TorchDeviceMemory`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py:L18-L39`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py#L18-L39) | **Bases:** `PeakTrackingMemory` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The memory of a CUDA device torch stores tensors on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `device` | `torch.device` | *(required)* | The CUDA device. |

#### `TorchDeviceMemory.free_bytes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py:L28-L30`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py#L28-L30) (3 LOC)

```python
def free_bytes(self) -> int
```

**Explanation:** Queries `torch.cuda.mem_get_info(self.device)` and returns the first tuple element (`free` bytes currently unallocated on the CUDA device). Implements `DeviceMemory.free_bytes` for PyTorch CUDA backends.

**Returns:** `int` — The number of bytes that can still be allocated on the device.

**Implementation Details:**
- Key calls: `torch.cuda.mem_get_info`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_compute_resources.memory.DeviceMemory.free_bytes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.memory.DeviceMemory.free_bytes`

#### `TorchDeviceMemory.in_use_bytes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py:L32-L33`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py#L32-L33) (2 LOC)

```python
def in_use_bytes(self) -> int
```

**Explanation:** Returns the current GPU memory occupied by PyTorch tensors on `self.device` in bytes by delegating directly to `torch.cuda.memory_allocated(self.device)`. Implements `PeakTrackingMemory.in_use_bytes` for CUDA devices. Used by `TorchCircuitParameterLearning.probe_step_bytes` in `krrood-probabilistic-models` to measure baseline memory before a probing step.

**Returns:** `int` — The number of bytes in use now.

**Implementation Details:**
- Key calls: `torch.cuda.memory_allocated`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.memory.PeakTrackingMemory.in_use_bytes`
- Cross-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:108 (TorchCircuitParameterLearning.probe_step_bytes)`

#### `TorchDeviceMemory.peak_bytes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py:L35-L36`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py#L35-L36) (2 LOC)

```python
def peak_bytes(self) -> int
```

**Explanation:** Returns the peak GPU memory allocated by PyTorch tensors on `self.device` since the last peak reset by calling `torch.cuda.max_memory_allocated(self.device)`. Implements `PeakTrackingMemory.peak_bytes` for CUDA memory accounting. Used together with `in_use_bytes` and `reset_peak` in `TorchCircuitParameterLearning.probe_step_bytes` to estimate peak memory per training step.

**Returns:** `int` — The most bytes in use at once since `reset_peak`.

**Implementation Details:**
- Key calls: `torch.cuda.max_memory_allocated`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.memory.PeakTrackingMemory.peak_bytes`
- Cross-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:110 (TorchCircuitParameterLearning.probe_step_bytes)`

#### `TorchDeviceMemory.reset_peak`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py:L38-L39`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py#L38-L39) (2 LOC)

```python
def reset_peak(self) -> None
```

**Explanation:** Resets PyTorch's CUDA peak memory tracking counters on `self.device` via `torch.cuda.reset_peak_memory_stats(self.device)`. Implements `PeakTrackingMemory.reset_peak` so subsequent calls to `peak_bytes` reflect only allocations after this point. Called before executing a probe forward/backward pass in `TorchCircuitParameterLearning.probe_step_bytes`.

**Inherited Contract (`krrood_compute_resources.memory.PeakTrackingMemory.reset_peak`):** Start recording the peak anew from the memory in use now.

**Returns:** `None`

**Implementation Details:**
- Key calls: `torch.cuda.reset_peak_memory_stats`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood_compute_resources.memory.PeakTrackingMemory.reset_peak`
- Cross-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:107 (TorchCircuitParameterLearning.probe_step_bytes)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:813 (test_telling_a_file_textured_does_not_merge_the_textures_of_its_parts)`
