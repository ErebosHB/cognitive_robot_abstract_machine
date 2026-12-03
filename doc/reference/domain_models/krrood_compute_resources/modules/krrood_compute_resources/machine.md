[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.machine`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py) (235 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 5 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Models the compute resources visible to a Linux process (`Machine`) and partitions them into isolated per-process allocations (`MachineShare` via `MachineDivision`). Handles CPU affinity introspection and enforcement via `os.sched_getaffinity` / `os.sched_setaffinity`, numeric-library thread-cap environment variables (`ThreadVariable`), and GPU visibility/preallocation flags (`GraphicsProcessorVariable`), actively driving concurrent benchmark scheduling in `experiments/circuit_learning/runner.py`.

> **Module docstring:** The machine a process runs on, and its division into shares that processes running side
by side each keep to.

## Contents

- **Classes:** [`ThreadVariable`](#class-threadvariable) (0 methods), [`GraphicsProcessorVariable`](#class-graphicsprocessorvariable) (0 methods), [`Machine`](#class-machine) (1 methods), [`MachineShare`](#class-machineshare) (2 methods), [`MachineDivision`](#class-machinedivision) (3 methods)

## Classes

### Class `ThreadVariable`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L23-L30`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L23-L30) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

The environment variables that cap the threads of the numeric libraries.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphicsProcessorVariable`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L33-L46`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L33-L46) | **Bases:** `StrEnum` | **Class references:** 2 prod, 4 test

The environment variables that configure how a process uses the GPU.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Machine`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L53-L86`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L53-L86) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 9 test

The processor cores and memory of the machine a process runs on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `processor_cores` | `set[int]` | *(required)* | The processor cores the process may run on. |
| `host_memory` | `DeviceMemory` | *(required)* | The main memory of the machine. |
| `graphics_processor_memory` | `DeviceMemory \| None` | `None` | The memory of the GPU, `None` on a machine without one. |

#### `Machine.from_current_process`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L74-L86`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L74-L86) (13 LOC)

```python
@classmethod
def from_current_process(cls, *, graphics_processor_memory: DeviceMemory | None=None) -> Machine
```

**Explanation:** Classmethod constructor that inspects the host environment visible to the current Linux process and returns a `Machine` instance. It reads allowed CPU core indices via `os.sched_getaffinity(0)`, attaches a fresh `HostMemory()` for cgroup-aware host RAM reporting, and stores the optional `graphics_processor_memory` (`DeviceMemory | None`). Used by `experiments/circuit_learning/runner.py` (`BenchmarkRunner.machine`) to discover hardware capacity before partitioning into concurrent worker shares.

**Parameters:**
- `graphics_processor_memory`: `DeviceMemory | None` = `None` — The memory of the GPU, `None` without one.

**Returns:** `Machine` — The machine as the current process sees it: the cores it may run on and the memory of the host within its control group.

**Implementation Details:**
- Key calls: `cls`, `os.sched_getaffinity`, `HostMemory`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/circuit_learning/runner.py:397 (BenchmarkRunner.machine)`

### Class `MachineShare`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L93-L138`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L93-L138) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

A share of a machine that one process uses at a time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `device` | `Device` | *(required)* | The device the process computes on. |
| `processor_cores` | `set[int]` | *(required)* | The processor cores of the share. |
| `memory_budget_bytes` | `int` | *(required)* | The memory of its device the process may allocate. |
| `host_memory_limit_bytes` | `int` | *(required)* | The resident host memory above which the process is stopped. |

#### `MachineShare.process_environment`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L118-L132`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L118-L132) (15 LOC)

```python
def process_environment(self, *, environment: dict[str, str]) -> dict[str, str]
```

**Explanation:** Builds a shallow copy of the provided `environment` mapping configured to isolate a child process to this `MachineShare`. It sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, and `MKL_NUM_THREADS` (all members of `ThreadVariable`) to `str(len(self.processor_cores))`, and either disables JAX GPU preallocation (`XLA_PYTHON_CLIENT_PREALLOCATE="false"`) for `Device.GRAPHICS_PROCESSOR` shares or hides GPUs (`CUDA_VISIBLE_DEVICES=""`) for CPU shares. Called by `BenchmarkRunner.run_environment` in `experiments/circuit_learning/runner.py` when launching benchmark subprocesses.

**Parameters:**
- `environment`: `dict[str, str]` — The environment the process would otherwise get.

**Returns:** `dict[str, str]` — That environment, with the threads of the numeric libraries capped at the cores of the share, and with the GPU hidden from a share on the CPU and shared without preallocation on a share of the GPU.

**Implementation Details:**
- Key calls: `str`, `len`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/circuit_learning/runner.py:441 (BenchmarkRunner.run_environment)`
- Test references: `test/krrood_compute_resources_test/test_machine.py:153 (test_a_processor_core_share_hides_the_graphics_processor)`, `test/krrood_compute_resources_test/test_machine.py:170 (test_a_graphics_processor_share_does_not_preallocate)`

#### `MachineShare.confine_current_process`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L134-L138`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L134-L138) (5 LOC)

```python
def confine_current_process(self) -> None
```

**Explanation:** Applies Linux CPU scheduling affinity to the calling process by invoking `os.sched_setaffinity(0, self.processor_cores)`. This prevents a worker process from migrating onto CPU cores assigned to sibling shares running in parallel on the same host. Invoked at subprocess startup by `BenchmarkRunner.start` in `experiments/circuit_learning/runner.py`.

**Contract (Docstring):** Restrict the current process to the processor cores of the share.

**Returns:** `None`

**Implementation Details:**
- Key calls: `os.sched_setaffinity`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/circuit_learning/runner.py:485 (BenchmarkRunner.start)`

### Class `MachineDivision`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L142-L235`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L142-L235) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 13 test

The division of a machine into shares of the GPU and shares of the processor cores
alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graphics_processor_shares` | `int` | `3` | The number of shares that compute on the GPU. |
| `processor_core_shares` | `int` | `7` | The number of shares that compute on the processor cores alone. |
| `host_memory_fraction` | `float` | `0.8` | The fraction of the free host memory that is divided among the shares. |
| `host_memory_limit_shares` | `float` | `2.0` | The number of host memory shares a process may hold before it is stopped. |
| `graphics_processor_memory_fraction` | `float` | `0.9` | The fraction of the free GPU memory that is divided among the GPU shares, the rest kept free since the memory a process needs is often only estimated. |

#### `MachineDivision.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L174-L179`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L174-L179) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `EmptyMachineDivisionError`
- Raises: `EmptyMachineDivisionError` (If the division has no shares.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MachineDivision.shares_device`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L181-L188`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L181-L188) (8 LOC)

```python
def shares_device(self, *, device: Device) -> bool
```

**Explanation:** Checks whether this `MachineDivision` allocates at least one share targeting the requested `device`. Returns `self.graphics_processor_shares > 0` when `device is Device.GRAPHICS_PROCESSOR` and `self.processor_core_shares > 0` otherwise. Used by `BenchmarkRunner` in `experiments/circuit_learning/runner.py` to filter benchmark runs and decide whether GPU or CPU queues should be dispatched.

**Parameters:**
- `device`: `Device` — A kind of device.

**Returns:** `bool` — Whether the division has a share that computes on it.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/circuit_learning/runner.py:333 (BenchmarkRunner.runs)`, `experiments/src/experiments/circuit_learning/runner.py:343 (BenchmarkRunner.runs)`, `experiments/src/experiments/circuit_learning/runner.py:536 (BenchmarkRunner.run_pending)`
- Test references: `test/krrood_compute_resources_test/test_machine.py:135 (test_a_division_shares_only_devices_it_has_shares_of)`

#### `MachineDivision.shares`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py:L190-L235`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py#L190-L235) (46 LOC)

```python
def shares(self, *, machine: Machine) -> list[MachineShare]
```

**Explanation:** Partitions a `Machine` into an ordered list of `MachineShare` objects: `graphics_processor_shares` GPU shares first, followed by `processor_core_shares` CPU shares. Raises `MissingGraphicsProcessorError` if GPU shares are requested when `machine.graphics_processor_memory is None`; otherwise it sorts `machine.processor_cores`, slices disjoint equal core chunks of size `len(cores) // count`, computes `host_share = int(host_memory_fraction * host_free / count)` and `graphics_processor_share` from `graphics_processor_memory_fraction`, and sets each share's `host_memory_limit_bytes` to `int(host_memory_limit_shares * host_share)`. Called by `BenchmarkRunner.run_pending` in `experiments/circuit_learning/runner.py`.

**Parameters:**
- `machine`: `Machine` — The machine to divide.

**Returns:** `list[MachineShare]` — The shares of the GPU, then the shares of the processor cores, each with its own equal part of the cores and of the free memory of its device.

**Implementation Details:**
- Key calls: `MachineShare`, `set`, `int`, `range`, `machine.graphics_processor_memory.free_bytes`, `machine.host_memory.free_bytes`, `len`, `sorted`, `MissingGraphicsProcessorError`
- Raises: `MissingGraphicsProcessorError` (If shares of the GPU are asked of a machine without one.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `experiments/src/experiments/circuit_learning/runner.py:544 (BenchmarkRunner.run_pending)`
- Test references: `test/krrood_compute_resources_test/test_machine.py:56 (test_shares_of_the_graphics_processor_come_first)`, `test/krrood_compute_resources_test/test_machine.py:72 (test_every_share_has_cores_of_its_own)`, `test/krrood_compute_resources_test/test_machine.py:89 (test_memory_budgets_divide_the_free_memory_of_each_device)`, `test/krrood_compute_resources_test/test_machine.py:118 (test_shares_of_a_missing_graphics_processor_fail)`, `test/krrood_compute_resources_test/test_machine.py:151 (test_a_processor_core_share_hides_the_graphics_processor)` (+1 more)
