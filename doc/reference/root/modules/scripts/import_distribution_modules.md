[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `scripts.import_distribution_modules`

- **Source:** [`scripts/import_distribution_modules.py`](../../../../../scripts/import_distribution_modules.py) (73 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

CI verification script (invoked by `.github/workflows/krrood-distributions.yml`) that validates each standalone `krrood` distribution's declared dependency boundary inside an isolated install environment. It discovers every `.py` module under a distribution's `src` directory—restricting to `[tool.krrood.core-boundary].core` when declared (`core_packages`, `module_names`)—imports each module via `importlib.import_module`, and fails with exit status 1 if any import resolves back to the source checkout instead of the installed package or raises due to an undeclared dependency.

> **Module docstring:** Import every module a plain install of one distribution loads from where it is
installed, so a module that needs a distribution it does not declare fails where only
its declared dependencies are.

A distribution that declares a core boundary loads only its core.

## Contents

- **Top-Level Functions:** [`core_packages`](#core_packages), [`module_names`](#module_names), [`main`](#main)

## Top-Level Functions

### `core_packages`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/import_distribution_modules.py:L18-L32`](../../../../../scripts/import_distribution_modules.py#L18-L32) (15 LOC)

```python
def core_packages(*, source_directory: Path) -> list[str] | None
```

**Explanation:** Reads `<source_directory.parent>/pyproject.toml` with `tomllib` and extracts the optional `[tool.krrood.core-boundary].core` list of package/module prefixes. Returns `None` when a distribution declares no core boundary, allowing `module_names` to decide whether to test all modules or only the lightweight core boundary.

**Parameters:**
- `source_directory`: `Path` — The `src` directory of a distribution.

**Returns:** `list[str] | None` — The packages and modules of the core its `pyproject.toml` declares in `[tool.krrood.core-boundary]`, or none if it declares no core.

**Implementation Details:**
- Key calls: `declaration.get('tool', {}).get('krrood', {}).get('core-boundary', {}).get`, `declaration.get('tool', {}).get('krrood', {}).get`, `declaration.get('tool', {}).get`, `declaration.get`, `tomllib.loads`, `(source_directory.parent / 'pyproject.toml').read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/import_distribution_modules.py:41 (module_names)`

### `module_names`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/import_distribution_modules.py:L35-L52`](../../../../../scripts/import_distribution_modules.py#L35-L52) (18 LOC)

```python
def module_names(*, source_directory: Path) -> list[str]
```

**Explanation:** Recursively discovers all `.py` files under `source_directory`, converts each relative path into its importable dotted module name (stripping trailing `__init__`), and returns them sorted. When `core_packages` returns a core-boundary list, filters the result to modules matching or nested under one of those declared core packages so plain-install import tests do not fail on optional extra modules.

**Parameters:**
- `source_directory`: `Path` — The `src` directory of a distribution.

**Returns:** `list[str]` — The dotted name of every module below it that a plain install loads: every one, or those of its core if the distribution declares one.

**Implementation Details:**
- Key calls: `sorted`, `source_directory.rglob`, `path.relative_to(source_directory).with_suffix`, `path.relative_to`, `'.'.join`, `any`, `name.startswith`, `names.append`, `core_packages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/import_distribution_modules.py:64 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/import_distribution_modules.py:L55-L69`](../../../../../scripts/import_distribution_modules.py#L55-L69) (15 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point run in `.github/workflows/krrood-distributions.yml` to verify that a standalone distribution (such as `krrood-core` or `krrood-eql`) imports cleanly using only its declared dependencies. Resolves the supplied `source_directory`, iterates over every dotted module name returned by `module_names` (limited to `[tool.krrood.core-boundary].core` when present), imports each with `importlib.import_module`, and exits with status `1` if any imported module's `__file__` resolves inside the checkout `source_directory` rather than the installed site-packages environment.

**Contract (Docstring):** Import the modules of the distribution whose `src` directory is given.

**Returns:** `None`

**Implementation Details:**
- Key calls: `module_names`, `importlib.import_module`, `Path(module.__file__).resolve`, `Path`, `print`, `sys.exit`, `parser.parse_args().source_directory.resolve`, `parser.parse_args`, `parser.add_argument`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block; Repository utility script entry point (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/import_distribution_modules.py:73 (<module>)`
