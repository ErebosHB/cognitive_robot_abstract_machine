[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.memory`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py) (181 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 7 classes, 0 top-level functions, 11 total functions/methods (7 active, 1 test-only, 3 unreferenced)

## Overview

Provides the abstract memory accounting interfaces (`DeviceMemory`, `PeakTrackingMemory`), Linux host memory implementation (`HostMemory`), and budget-capping decorator (`BudgetedMemory`), together with structured path/field enums (`LinuxMemoryFile`, `LinuxMemoryField`, `LinuxMemoryValue`). `HostMemory` parses `/proc/meminfo`, `/proc/self/status`, `/proc/self/clear_refs`, and cgroup v2 files (`/sys/fs/cgroup/memory.max`, `memory.current`) so memory-aware batching and worker pools respect both host and container limits.

> **Module docstring:** The memory of the devices arrays are stored on: how much is free, how much is in use, and
the most that was in use at once.

## Contents

- **Classes:** [`LinuxMemoryFile`](#class-linuxmemoryfile) (0 methods), [`LinuxMemoryField`](#class-linuxmemoryfield) (0 methods), [`LinuxMemoryValue`](#class-linuxmemoryvalue) (0 methods), [`DeviceMemory`](#class-devicememory) (1 methods), [`PeakTrackingMemory`](#class-peaktrackingmemory) (3 methods), [`HostMemory`](#class-hostmemory) (6 methods), [`BudgetedMemory`](#class-budgetedmemory) (1 methods)

## Classes

### Class `LinuxMemoryFile`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L21-L30`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L21-L30) | **Bases:** `PathEnumeration` | **Class references:** 8 prod, 0 test

The files Linux reports memory in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LinuxMemoryField`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L33-L41`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L33-L41) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The fields of `LinuxMemoryFile.MEMORY_INFORMATION` and
`LinuxMemoryFile.PROCESS_STATUS` that are read, each in kibibytes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LinuxMemoryValue`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L44-L57`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L44-L57) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

Fixed values of the Linux memory files.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DeviceMemory`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L63-L72`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L63-L72) | **Bases:** `ABC` | **Class references:** 19 prod, 2 test

The memory of a device that arrays are stored on.

#### `DeviceMemory.free_bytes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L69-L72`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L69-L72) (4 LOC)

```python
@abstractmethod
def free_bytes(self) -> int
```

**Explanation:** Abstract method defining the contract for querying how many bytes can still be allocated on a compute device. Concrete subclasses implement this for Linux host/cgroup RAM (`HostMemory`), JAX accelerators (`JaxDeviceMemory`), PyTorch CUDA devices (`TorchDeviceMemory`), and fixed-cap budgets (`BudgetedMemory`). Called polymorphically by `MiniBatches.fitting_in_memory` in `krrood-probabilistic-models`, `MachineDivision.shares`, and `WorkerPool.workers_that_fit`.

**Returns:** `int` — The number of bytes that can still be allocated on the device.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 0, tests: 2)
- Overridden by: `krrood_compute_resources.jax_memory.JaxDeviceMemory.free_bytes`, `krrood_compute_resources.memory.HostMemory.free_bytes`, `krrood_compute_resources.memory.BudgetedMemory.free_bytes`, `krrood_compute_resources.torch_memory.TorchDeviceMemory.free_bytes`
- Cross-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:311 (MiniBatches.fitting_in_memory)`
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:206 (MachineDivision.shares)`, `domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:211 (MachineDivision.shares)`, `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:181 (BudgetedMemory.free_bytes)`, `domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:94 (WorkerPool.workers_that_fit)`
- Test references: `test/krrood_compute_resources_test/test_machine.py:92 (test_memory_budgets_divide_the_free_memory_of_each_device)`, `test/krrood_compute_resources_test/test_machine.py:97 (test_memory_budgets_divide_the_free_memory_of_each_device)`

### Class `PeakTrackingMemory`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L75-L96`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L75-L96) | **Bases:** `DeviceMemory`, `ABC` | **Class references:** 5 prod, 0 test

Device memory that records the most memory in use since its peak was last reset.

#### `PeakTrackingMemory.in_use_bytes`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L81-L84`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L81-L84) (4 LOC)

```python
@abstractmethod
def in_use_bytes(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of bytes in use now.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood_compute_resources.memory.HostMemory.in_use_bytes`, `krrood_compute_resources.torch_memory.TorchDeviceMemory.in_use_bytes`

#### `PeakTrackingMemory.peak_bytes`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L87-L90`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L87-L90) (4 LOC)

```python
@abstractmethod
def peak_bytes(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The most bytes in use at once since `reset_peak`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood_compute_resources.memory.HostMemory.peak_bytes`, `krrood_compute_resources.torch_memory.TorchDeviceMemory.peak_bytes`

#### `PeakTrackingMemory.reset_peak`

- **Kind:** `abstractmethod` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L93-L96`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L93-L96) (4 LOC)

```python
@abstractmethod
def reset_peak(self) -> None
```

**Explanation:** Start recording the peak anew from the memory in use now.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `krrood_compute_resources.memory.HostMemory.reset_peak`, `krrood_compute_resources.torch_memory.TorchDeviceMemory.reset_peak`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:813 (test_telling_a_file_textured_does_not_merge_the_textures_of_its_parts)`

### Class `HostMemory`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L100-L157`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L100-L157) | **Bases:** `PeakTrackingMemory` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 5 test

The main memory of a Linux host, as seen by this process and its control group.

#### `HostMemory.bytes_per_kibibyte`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L106-L110`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L106-L110) (5 LOC)

```python
@classproperty
def bytes_per_kibibyte(cls) -> int
```

**Explanation:** Class-level property returning `1024`.

**Returns:** `int` — The unit the Linux memory fields are given in, in bytes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:154 (HostMemory.field_bytes)`

#### `HostMemory.free_bytes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L112-L123`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L112-L123) (12 LOC)

```python
def free_bytes(self) -> int
```

**Explanation:** Reads host `MemAvailable` in bytes from `/proc/meminfo` via `field_bytes` and, if `/sys/fs/cgroup/memory.max` exists and is not `"max"`, also reads `/sys/fs/cgroup/memory.current` and returns `min(available, limit - usage)`. Ensures cgroup-confined containers and benchmark runners never overestimate allocatable host RAM.

**Returns:** `int` — The number of bytes that can still be allocated on the device.

**Implementation Details:**
- Key calls: `min`, `int`, `LinuxMemoryFile.CONTROL_GROUP_USAGE.read_text`, `LinuxMemoryFile.CONTROL_GROUP_LIMIT.read_text().strip`, `LinuxMemoryFile.CONTROL_GROUP_LIMIT.read_text`, `LinuxMemoryFile.CONTROL_GROUP_LIMIT.exists`, `self.field_bytes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_compute_resources.memory.DeviceMemory.free_bytes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood_compute_resources.memory.DeviceMemory.free_bytes`
- Test references: `test/krrood_compute_resources_test/test_memory.py:25 (test_the_free_host_memory_is_at_most_the_physical_memory)`

#### `HostMemory.in_use_bytes`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L125-L129`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L125-L129) (5 LOC)

```python
def in_use_bytes(self) -> int
```

**Explanation:** Implementation defined in source.

**Returns:** `int` — The number of bytes in use now.

**Implementation Details:**
- Key calls: `self.field_bytes`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.memory.PeakTrackingMemory.in_use_bytes`

#### `HostMemory.peak_bytes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L131-L135`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L131-L135) (5 LOC)

```python
def peak_bytes(self) -> int
```

**Explanation:** Returns the peak resident set size (`VmHWM`) of the current process in bytes by delegating to `field_bytes` on `LinuxMemoryFile.PROCESS_STATUS` (`/proc/self/status`) with `LinuxMemoryField.PEAK_RESIDENT` and scaling kibibytes by `1024`. Raises `MissingMemoryFieldError` if the kernel procfile omits `VmHWM`. Used by `TrainingMeasurement.run` in `experiments/circuit_learning/measurements.py` to record peak host memory usage during benchmarked training.

**Returns:** `int` — The most bytes in use at once since `reset_peak`.

**Implementation Details:**
- Key calls: `self.field_bytes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_compute_resources.memory.PeakTrackingMemory.peak_bytes`
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:117 (TrainingMeasurement.run)`
- Test references: `test/krrood_compute_resources_test/test_memory.py:34 (test_the_peak_host_memory_records_an_allocation)`, `test/krrood_compute_resources_test/test_memory.py:38 (test_the_peak_host_memory_records_an_allocation)`

#### `HostMemory.reset_peak`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L137-L140`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L137-L140) (4 LOC)

```python
def reset_peak(self) -> None
```

**Explanation:** Resets the Linux kernel's per-process high-water mark (`VmHWM`) to the current resident memory by writing `LinuxMemoryValue.RESET_PEAK_RESIDENT` (`"5"`) to `/proc/self/clear_refs`. This enables accurate per-phase or per-measurement peak RSS profiling within a long-lived process. Paired with `HostMemory.peak_bytes` in `experiments/circuit_learning/measurements.py` (`TrainingMeasurement.run`).

**Inherited Contract (`krrood_compute_resources.memory.PeakTrackingMemory.reset_peak`):** Start recording the peak anew from the memory in use now.

**Returns:** `None`

**Implementation Details:**
- Key calls: `LinuxMemoryFile.CLEAR_REFERENCES.write_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_compute_resources.memory.PeakTrackingMemory.reset_peak`
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:108 (TrainingMeasurement.run)`
- Test references: `test/krrood_compute_resources_test/test_memory.py:33 (test_the_peak_host_memory_records_an_allocation)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:813 (test_telling_a_file_textured_does_not_merge_the_textures_of_its_parts)`

#### `HostMemory.field_bytes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L142-L157`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L142-L157) (16 LOC)

```python
def field_bytes(self, *, memory_file: LinuxMemoryFile, memory_field: LinuxMemoryField) -> int
```

**Explanation:** Parses a Linux `name: value kB` status file (`LinuxMemoryFile.MEMORY_INFORMATION` or `PROCESS_STATUS`) line by line for `memory_field`, converts the numeric kibibyte token by multiplying by `bytes_per_kibibyte` (`1024`), and raises `MissingMemoryFieldError` if the field is absent.

**Parameters:**
- `memory_file`: `LinuxMemoryFile` — The file that holds the field, one `name: value kB` line per field.
- `memory_field`: `LinuxMemoryField` — The field to read.

**Returns:** `int` — The value of the field, in bytes.

**Implementation Details:**
- Key calls: `MissingMemoryFieldError`, `str`, `memory_file.read_text().splitlines`, `memory_file.read_text`, `line.split`, `int`, `value.split`
- Raises: `MissingMemoryFieldError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:113 (HostMemory.free_bytes)`, `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:126 (HostMemory.in_use_bytes)`, `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:132 (HostMemory.peak_bytes)`

### Class `BudgetedMemory`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L164-L181`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L164-L181) | **Bases:** `DeviceMemory` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

The memory of a device of which a process may use at most a fixed amount, since other
processes share the device.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `memory` | `DeviceMemory` | *(required)* | The memory of the device. |
| `budget_bytes` | `int` | *(required)* | The most bytes the process may allocate. |

#### `BudgetedMemory.free_bytes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L180-L181`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py#L180-L181) (2 LOC)

```python
def free_bytes(self) -> int
```

**Explanation:** Caps the underlying `self.memory.free_bytes()` at `self.budget_bytes` by returning `min(self.memory.free_bytes(), self.budget_bytes)`. Allows multiple co-resident processes sharing a host or GPU to size mini-batches or workers strictly within their assigned `MachineShare` budget.

**Returns:** `int` — The number of bytes that can still be allocated on the device.

**Implementation Details:**
- Key calls: `min`, `self.memory.free_bytes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_compute_resources.memory.DeviceMemory.free_bytes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_compute_resources.memory.DeviceMemory.free_bytes`
- Test references: `test/krrood_compute_resources_test/test_memory.py:50 (test_a_budget_below_the_free_memory_caps_it)`, `test/krrood_compute_resources_test/test_memory.py:59 (test_a_budget_above_the_free_memory_leaves_it)`
