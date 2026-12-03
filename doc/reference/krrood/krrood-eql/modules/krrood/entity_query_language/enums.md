[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.enums`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py) (86 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Declares core enumerations governing EQL behavior: `InferMode`, `EQLMode`, `DomainSource` (distinguishing explicit, symbol-graph, and deduction-backed variables), and `ProbabilisticLibrary` (`StrEnum` listing optional probabilistic packages with `distribution_name` and missing-dependency helpers).

> **Module docstring:** The fixed sets of values the entity query language chooses between.

## Contents

- **Classes:** [`InferMode`](#class-infermode) (0 methods), [`EQLMode`](#class-eqlmode) (0 methods), [`DomainSource`](#class-domainsource) (0 methods), [`ProbabilisticLibrary`](#class-probabilisticlibrary) (2 methods)

## Classes

### Class `InferMode`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py:L11-L27`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py#L11-L27) | **Bases:** `Enum` | **Class references:** 0 prod, 0 test

The infer mode of a predicate, whether to infer new relations or retrieve current relations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EQLMode`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py:L30-L42`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py#L30-L42) | **Bases:** `Enum` | **Class references:** 0 prod, 0 test

The modes of an entity query.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DomainSource`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py:L45-L61`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py#L45-L61) | **Bases:** `Enum` | **Class references:** 8 prod, 0 test

The domain source of a variable.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ProbabilisticLibrary`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py:L64-L86`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py#L64-L86) | **Bases:** `StrEnum` | **Class references:** 4 prod, 4 test

The packages of the libraries only probabilistic queries need.

#### `ProbabilisticLibrary.distribution_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py:L73-L77`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py#L73-L77) (5 LOC)

```python
@property
def distribution_name(self) -> str
```

**Explanation:** Converts a `ProbabilisticLibrary` enum member's dotted Python import path value into its corresponding `pip` distribution package name by replacing `.` and `_` with `-`. Used in error messages and optional-dependency diagnostics when probabilistic query backends are missing.

**Contract (Docstring):** The name the library is installed under with `pip`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `self.value.replace('.', '-').replace`, `self.value.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:169 (WorkspaceMember.from_directory)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:222 (Workspace.members_depending_on)`, `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:1597 (ProbabilisticLibrariesNotInstalled.suggest_correction)`, `scripts/sync_version.py:165 (VersionedPackage.distribution_name)`, `scripts/sync_version.py:448 (Repository.expected_files)`, `scripts/sync_version.py:459 (Repository.expected_files)`
- Test references: `test/krrood_test/test_declared_dependencies.py:60 (test_every_module_loads_with_only_declared_dependencies)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:106 (test_member_dependencies_are_read_by_canonical_name)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:120 (test_path_belongs_to_the_innermost_member)`

#### `ProbabilisticLibrary.missing`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/enums.py:L80-L86`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/enums.py#L80-L86) (7 LOC)

```python
@classmethod
def missing(cls) -> tuple[ProbabilisticLibrary, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[ProbabilisticLibrary, ...]` — The members whose library is not installed.

**Implementation Details:**
- Key calls: `tuple`, `importlib.util.find_spec`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1249 (_require_probabilistic_libraries)`
