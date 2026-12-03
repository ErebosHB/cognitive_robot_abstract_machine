[Master Index](../../README.md) / [Domain Models](../README.md)

# `krrood_compute_resources` — Hardware Introspection, Memory Budgeting & Parallel Workers

## 1. Overview & Role in CRAM

`krrood_compute_resources` models the Linux processor cores, host/cgroup RAM, and GPU memory available to Python computations, and provides two operational mechanisms built on those primitives:
1. **Static machine partitioning & process confinement** (`Machine`, `MachineDivision`, `MachineShare`) so multiple concurrent benchmark or training subprocesses can share a Linux workstation or GPU node without oversubscribing CPU threads, colliding on cores, or exhausting VRAM/RAM.
2. **Memory-bounded multi-process execution** (`ParallelJob`, `WorkerPool`) so batch trial campaigns run as many spawned worker processes as fit into available memory and stop cooperatively on `SIGINT`/`SIGTERM`.

The package enforces a strict **`[tool.krrood.core-boundary]`** in `pyproject.toml`: its core modules (`devices`, `exceptions`, `machine`, `memory`) depend solely on `krrood-core` and `typing_extensions` (no JAX, PyTorch, or psutil). Framework-specific GPU memory adapters live behind optional extras: `krrood_compute_resources[jax]` (`jax_memory.py`) and `krrood_compute_resources[torch]` (`torch_memory.py`).

## 2. Architecture & Subsystems

The package comprises seven substantive modules organized into four subsystems:

1. **Device Classification (`devices.py`)**: `Device` `StrEnum` with members `CENTRAL_PROCESSOR = "cpu"` and `GRAPHICS_PROCESSOR = "gpu"`, matching JAX platform names.
2. **Device & Peak Memory Accounting (`memory.py`, `jax_memory.py`, `torch_memory.py`)**:
   - `DeviceMemory` (ABC) defines `free_bytes() -> int`; `PeakTrackingMemory` extends it with `in_use_bytes()`, `peak_bytes()`, and `reset_peak()`.
   - `HostMemory` (Linux-only `PeakTrackingMemory`) reads `MemAvailable` from `/proc/meminfo`, `VmRSS`/`VmHWM` from `/proc/self/status`, resets `VmHWM` by writing `"5"` to `/proc/self/clear_refs`, and enforces cgroup v2 ceilings by taking `min(MemAvailable, memory.max - memory.current)` whenever `/sys/fs/cgroup/memory.max` is present and not `"max"`.
   - `BudgetedMemory` decorates any `DeviceMemory` with a fixed ceiling (`min(memory.free_bytes(), budget_bytes)`).
   - `JaxDeviceMemory` (`[jax]`) computes `bytes_limit - bytes_in_use` from `jax.Device.memory_stats()`.
   - `TorchDeviceMemory` (`[torch]`) wraps `torch.cuda.mem_get_info`, `memory_allocated`, `max_memory_allocated`, and `reset_peak_memory_stats`.
3. **Machine Division & Process Confinement (`machine.py`)**:
   - `Machine.from_current_process` discovers the calling process's allowed CPU cores via `os.sched_getaffinity(0)` alongside `HostMemory()` and an optional GPU `DeviceMemory`.
   - `MachineDivision` (default: 3 GPU shares, 7 CPU shares, 80% host RAM fraction, 90% GPU VRAM fraction, 2.0x host RSS kill threshold) slices sorted CPU cores into disjoint equal sets and computes per-share device budgets and host RSS limits via `shares(machine=...)`.
   - `MachineShare.process_environment` caps `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, and `MKL_NUM_THREADS` to `len(processor_cores)`, sets `XLA_PYTHON_CLIENT_PREALLOCATE="false"` on GPU shares, and sets `CUDA_VISIBLE_DEVICES=""` on CPU shares; `confine_current_process()` pins CPU affinity via `os.sched_setaffinity(0, self.processor_cores)`.
4. **Memory-Sized Worker Pools (`workers.py`, `exceptions.py`)**:
   - `ParallelJob[ItemTypeVar, ResultTypeVar]` defines the picklable abstract `work_through_items(*, items, stop)` unit of work.
   - `WorkerPool` computes `workers_that_fit() = min(number_of_workers, free_bytes // memory_per_worker)` (raising `NotEnoughMemoryForWorkers` if 0), runs in-process when concurrency is 1, or spawns a `multiprocessing.get_context("spawn")` `ProcessPoolExecutor` with `initializer=ignore_interrupts` and round-robin slicing `items[worker::number_of_workers]`, while `stopping_on_signals` converts `SIGINT`/`SIGTERM` in the main thread into setting a shared `manager.Event()`.

```mermaid
flowchart TB
    subgraph Core["Core Boundary (krrood-core only)"]
        DEV["Device (StrEnum: cpu, gpu)"]
        DM["DeviceMemory (ABC: free_bytes)"]
        PTM["PeakTrackingMemory (in_use, peak, reset_peak)"]
        HM["HostMemory (/proc/meminfo, /proc/self/status, clear_refs, cgroup v2)"]
        BM["BudgetedMemory (min of free_bytes and budget_bytes)"]
        MACH["Machine (sched_getaffinity + HostMemory + optional GPU)"]
        DIV["MachineDivision (GPU/CPU share partitioning)"]
        SH["MachineShare (env thread/GPU caps + sched_setaffinity)"]
        JOB["ParallelJob (Generic ABC)"]
        POOL["WorkerPool (spawn ProcessPoolExecutor + SIGINT/SIGTERM stop)"]
        DM --> PTM
        PTM --> HM
        DM --> BM
        HM --> MACH
        MACH --> DIV
        DIV --> SH
        DEV --> SH
        DM --> POOL
        JOB --> POOL
    end

    subgraph Extras["Optional Extras"]
        JAX["JaxDeviceMemory ([jax]: device.memory_stats)"]
        TORCH["TorchDeviceMemory ([torch]: torch.cuda memory APIs)"]
        DM --> JAX
        PTM --> TORCH
    end

    subgraph Consumers["Active CRAM Consumers"]
        BENCH["experiments/circuit_learning (BenchmarkRunner, TrainingMeasurement, methods.py)"]
        KPM["krrood-probabilistic-models (MiniBatches, Torch/JaxCircuitParameterLearning)"]
        KP["krrood-probabilistic (TrialCampaign, StartingStateRecipe)"]
    end

    SH --> BENCH
    HM --> BENCH
    BM --> BENCH
    TORCH --> BENCH
    JAX --> BENCH
    DM --> KPM
    JAX --> KPM
    TORCH --> KPM
    POOL --> KP
    JOB --> KP
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **36 total callables** across 7 substantive modules:
- **13** `ACTIVE_CROSS_PACKAGE` (18 exact cross-package production call hits across 6 files; 11 production files import package types across `experiments` and `krrood`)
- **6** `ACTIVE_INTRA_PACKAGE`
- **12** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **1** `ACTIVE_FRAMEWORK_HOOK` (`MachineDivision.__post_init__`)
- **1** `TEST_ONLY` (`PeakTrackingMemory.reset_peak` abstract declaration)
- **3** `UNREFERENCED` (`PeakTrackingMemory.in_use_bytes`, `PeakTrackingMemory.peak_bytes`, `HostMemory.in_use_bytes`)

### Cross-Package Active Callables

| Callable | Exact X-Pkg Hits | Test Hits | Production Consumers |
|---|---:|---:|---|
| `MachineDivision.shares_device` | 3 | 1 | `experiments/circuit_learning/runner.py` (`BenchmarkRunner.runs`, `run_pending`) |
| `WorkerPool.run` | 3 | 4 | `krrood-probabilistic` (`TrialCampaign.run`, `StartingStateRecipe.reach_and_store`) |
| `WorkerPool.workers_that_fit` | 2 | 2 | `krrood-probabilistic` (`TrialCampaign.run`, `StartingStateRecipe.reach_and_store`) |
| `Machine.from_current_process` | 1 | 0 | `experiments/circuit_learning/runner.py` (`BenchmarkRunner.machine`) |
| `MachineDivision.shares` | 1 | 6 | `experiments/circuit_learning/runner.py` (`BenchmarkRunner.run_pending`) |
| `MachineShare.process_environment` | 1 | 2 | `experiments/circuit_learning/runner.py` (`BenchmarkRunner.run_environment`) |
| `MachineShare.confine_current_process` | 1 | 0 | `experiments/circuit_learning/runner.py` (`BenchmarkRunner.start` as `preexec_fn`) |
| `DeviceMemory.free_bytes` | 1 | 2 | `krrood-probabilistic-models` (`MiniBatches.fitting_in_memory`) |
| `HostMemory.reset_peak` / `peak_bytes` | 1 / 1 | 2 / 2 | `experiments/circuit_learning/measurements.py` (`TrainingMeasurement.run`) |
| `TorchDeviceMemory.reset_peak` / `in_use_bytes` / `peak_bytes` | 1 / 1 / 1 | 1 / 0 / 0 | `krrood-probabilistic-models` (`TorchCircuitParameterLearning.probe_step_bytes`) |

### Live Production Workflows

1. **Multi-Share GPU & CPU Benchmark Orchestration (`experiments/circuit_learning/`)**:
   - `BenchmarkRunner.machine()` calls `Machine.from_current_process(graphics_processor_memory=TorchDeviceMemory(...))`, and `run_pending()` partitions it with `MachineDivision.shares()`.
   - Each pending benchmark run is dispatched to a free `MachineShare` via `subprocess.Popen(..., env=share.process_environment(...), preexec_fn=share.confine_current_process)`, passing `share.memory_budget_bytes` to the child process (which wraps `HostMemory`/`JaxDeviceMemory`/`TorchDeviceMemory` in `BudgetedMemory`) while the parent polls `psutil.Process.memory_info().rss > share.host_memory_limit_bytes` to kill runaway jobs cleanly.
   - Inside each benchmarked training run, `TrainingMeasurement.run` calls `HostMemory.reset_peak()` before training and `HostMemory.peak_bytes()` afterward to record exact kernel `VmHWM` peak RAM.
2. **Adaptive Mini-Batch Sizing & CUDA Probing (`krrood-probabilistic-models`)**:
   - `MiniBatches.fitting_in_memory` (`training_schedule.py`) queries `DeviceMemory.free_bytes()` polymorphically across `HostMemory`, `JaxDeviceMemory`, `TorchDeviceMemory`, and `BudgetedMemory` to choose the largest batch size that fits in memory.
   - `TorchCircuitParameterLearning.probe_step_bytes` calls `TorchDeviceMemory.reset_peak()`, records baseline `in_use_bytes()`, runs a single optimization probe step, and reads `peak_bytes()` to estimate marginal memory per sample.
3. **Memory-Bounded Parallel Trial Campaigns (`krrood-probabilistic`)**:
   - `TrialCampaign.run` (`campaigns.py`) and `StartingStateRecipe.reach_and_store` (`starting_states.py`) subclass `ParallelJob`, inspect `WorkerPool.workers_that_fit()`, and execute trials via `WorkerPool.run(job=..., items=...)` so pressing `Ctrl+C` (`SIGINT`) or sending `SIGTERM` lets active workers finish their current trial and preserve partial outputs.

### Test-Only & Unreferenced Callables

- **Test-Only (1)**: `PeakTrackingMemory.reset_peak` (the abstract method itself; concrete implementations `HostMemory.reset_peak` and `TorchDeviceMemory.reset_peak` are `ACTIVE_CROSS_PACKAGE`).
- **Unreferenced (3)**: `PeakTrackingMemory.in_use_bytes` and `PeakTrackingMemory.peak_bytes` (abstract declarations; `TorchDeviceMemory` and `HostMemory` concrete overrides are called directly via concrete/typed variables) and `HostMemory.in_use_bytes` (concrete `VmRSS` reader not yet invoked outside `PeakTrackingMemory` interface completeness).

## 4. Key Classes & Abstractions

| Class | Module | Purpose & Key Details |
|---|---|---|
| `Device` | `devices.py` | `StrEnum` (`CENTRAL_PROCESSOR = "cpu"`, `GRAPHICS_PROCESSOR = "gpu"`). |
| `DeviceMemory` / `PeakTrackingMemory` | `memory.py` | Abstract memory interfaces for querying `free_bytes()` and tracking `in_use_bytes()`, `peak_bytes()`, and `reset_peak()`. |
| `HostMemory` | `memory.py` | Linux host + cgroup v2 `PeakTrackingMemory` backed by `/proc/meminfo`, `/proc/self/status`, `/proc/self/clear_refs`, and `/sys/fs/cgroup/memory.{max,current}`. |
| `BudgetedMemory` | `memory.py` | `DeviceMemory` wrapper capping reported `free_bytes()` at `budget_bytes`. |
| `JaxDeviceMemory` | `jax_memory.py` | `[jax]` `DeviceMemory` reading `bytes_limit - bytes_in_use` from `jax.Device.memory_stats()`. |
| `TorchDeviceMemory` | `torch_memory.py` | `[torch]` `PeakTrackingMemory` wrapping `torch.cuda` free/allocated/max-allocated/reset-peak APIs. |
| `Machine` / `MachineDivision` / `MachineShare` | `machine.py` | Introspects process CPU affinity and memory, partitions hardware into GPU and CPU shares, generates confined env dicts (`OMP/OPENBLAS/MKL_NUM_THREADS`, `CUDA_VISIBLE_DEVICES`, `XLA_PYTHON_CLIENT_PREALLOCATE`), and pins cores via `os.sched_setaffinity`. |
| `ParallelJob` / `WorkerPool` | `workers.py` | Generic picklable parallel workload interface and memory-bounded `spawn` `ProcessPoolExecutor` with round-robin work distribution and cooperative `SIGINT`/`SIGTERM` stopping. |
| `MissingMemoryFieldError`, `EmptyMachineDivisionError`, `MissingGraphicsProcessorError`, `NotEnoughMemoryForWorkers` | `exceptions.py` | Structured `DataclassException` classes for Linux procfile parsing, invalid machine divisions, missing GPUs, and insufficient worker memory. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **9 Python files** and **36 functions/methods** (32 active, 1 test-only, 3 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood_compute_resources` *(exports/metadata only)* | [`__init__.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood_compute_resources._version` *(exports/metadata only)* | [`_version.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood_compute_resources.devices`](modules/krrood_compute_resources/devices.md) | [`devices.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/devices.py) | 1 | 0 | 0 | 0 | 0 | Defines the `Device` `StrEnum` classifying computation targets (`CENTRAL_PROCESSOR = "cpu"` and `GRAPHICS_PROCESSOR = "gpu"`) u... |
| [`krrood_compute_resources.exceptions`](modules/krrood_compute_resources/exceptions.md) | [`exceptions.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py) | 4 | 8 | 8 | 0 | 0 | Defines the structured `DataclassException` hierarchy for `krrood_compute_resources`: `MissingMemoryFieldError` (`LookupError`)... |
| [`krrood_compute_resources.jax_memory`](modules/krrood_compute_resources/jax_memory.md) | [`jax_memory.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/jax_memory.py) | 2 | 1 | 1 | 0 | 0 | Optional `[jax]` extra module implementing `JaxDeviceMemory` (a `DeviceMemory` subclass) and the `JaxMemoryStatistic` `StrEnum`... |
| [`krrood_compute_resources.machine`](modules/krrood_compute_resources/machine.md) | [`machine.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/machine.py) | 5 | 6 | 6 | 0 | 0 | Models the compute resources visible to a Linux process (`Machine`) and partitions them into isolated per-process allocations (... |
| [`krrood_compute_resources.memory`](modules/krrood_compute_resources/memory.md) | [`memory.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py) | 7 | 11 | 7 | 1 | 3 | Provides the abstract memory accounting interfaces (`DeviceMemory`, `PeakTrackingMemory`), Linux host memory implementation (`H... |
| [`krrood_compute_resources.torch_memory`](modules/krrood_compute_resources/torch_memory.md) | [`torch_memory.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/torch_memory.py) | 1 | 4 | 4 | 0 | 0 | Optional `[torch]` extra module implementing `TorchDeviceMemory` (a `PeakTrackingMemory` subclass) over a `torch.device`. Wraps... |
| [`krrood_compute_resources.workers`](modules/krrood_compute_resources/workers.md) | [`workers.py`](../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py) | 2 | 6 | 6 | 0 | 0 | Implements memory-bounded multi-process execution through the generic `ParallelJob[ItemTypeVar, ResultTypeVar]` interface and `... |
<!-- END_MODULE_INDEX -->
