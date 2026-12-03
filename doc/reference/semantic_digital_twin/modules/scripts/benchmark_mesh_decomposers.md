[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.scripts.benchmark_mesh_decomposers`

- **Source:** [`semantic_digital_twin/scripts/benchmark_mesh_decomposers.py`](../../../../../semantic_digital_twin/scripts/benchmark_mesh_decomposers.py) (93 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Benchmark CLI script comparing convex mesh decomposition backends (`COACDMeshDecomposer`, `VHACDMeshDecomposer`, and `BulletVHACDMeshDecomposer`) on the non-convex `jeroen_cup.stl` mesh. Measures wall-clock runtime, exported OBJ size in kilobytes, hull counts, and per-hull cost using isolated temporary caches.

> **Module docstring:** Compares the mesh decomposers by run time, output size and number of convex hulls on a
non-convex cup mesh.

## Contents

- **Top-Level Functions:** [`load_non_convex_mesh`](#load_non_convex_mesh), [`run`](#run), [`main`](#main)

## Top-Level Functions

### `load_non_convex_mesh`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:L28-L34`](../../../../../semantic_digital_twin/scripts/benchmark_mesh_decomposers.py#L28-L34) (7 LOC)

```python
def load_non_convex_mesh()
```

**Explanation:** Implementation defined in source.

**Returns:** The collision mesh of the jeroen cup.

**Implementation Details:**
- Key calls: `STLParser(stl_path).create_world`, `STLParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:51 (main)`

### `run`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:L37-L46`](../../../../../semantic_digital_twin/scripts/benchmark_mesh_decomposers.py#L37-L46) (10 LOC)

```python
def run(decomposer, mesh, cache_dir)
```

**Explanation:** Benchmarks a single mesh `decomposer` on `mesh` by first clearing `cache_dir`, timing `convert_to_decomposed_obj_and_save_in_tmp` with `time.perf_counter()`, measuring the resulting OBJ file size in kilobytes, and counting convex hulls via lines starting with `"o "`. Returns the `(elapsed, size_kb, n_hulls)` tuple for comparison in `main`.

**Parameters:**
- `decomposer`
- `mesh`
- `cache_dir`

**Implementation Details:**
- Key calls: `sum`, `open`, `line.startswith`, `os.path.getsize`, `time.perf_counter`, `convert_to_decomposed_obj_and_save_in_tmp`, `clear_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:69 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:L49-L89`](../../../../../semantic_digital_twin/scripts/benchmark_mesh_decomposers.py#L49-L89) (41 LOC)

```python
def main()
```

**Explanation:** Entry point for the mesh-decomposer benchmark script. Loads `jeroen_cup.stl` via `load_non_convex_mesh()`, records its raw OBJ size and vertex/face counts, runs `COACDMeshDecomposer`, `VHACDMeshDecomposer`, and `BulletVHACDMeshDecomposer` through `run`, clears the temporary cache, and prints a formatted comparison table of runtime, size, hull count, ms/hull, and KB/hull.

**Implementation Details:**
- Key calls: `print`, `clear_cache`, `run`, `results.append`, `COACDMeshDecomposer`, `VHACDMeshDecomposer`, `BulletVHACDMeshDecomposer`, `len`, `tempfile.TemporaryDirectory`, `os.path.join` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:93 (<module>)`
