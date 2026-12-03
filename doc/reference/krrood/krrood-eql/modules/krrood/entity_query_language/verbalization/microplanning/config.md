[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.microplanning.config`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py) (57 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `RenderConfiguration`, holding dynamic traversal flags controlled by context managers (`query_depth_scope` tracking top-level vs nested query depth and `possessive_aggregate_scope` suppressing determiners inside fronted `'whose <aggregate>'` group filters).

## Contents

- **Classes:** [`RenderConfiguration`](#class-renderconfiguration) (2 methods)

## Classes

### Class `RenderConfiguration`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py:L10-L57`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py#L10-L57) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Mutable render-mode flags for the current verbalization pass — the small set that
switch how a clause is realised, independent of *what* is said:

* `query_depth` selects the imperative *"Find …"* form for a top-level query versus a
  nested noun phrase for a sub-query used as a value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query_depth` | `int` | `0` | Number of enclosing query/noun renderings on the stack.  `0` ⇒ the next Entity is the top-level request (imperative *"Find … such that …"*); `> 0` ⇒ a nested Entity rendered as a noun phrase. |
| `possessive_aggregate` | `bool` | `False` | When `True`, an aggregate value noun drops its determiner so it reads as a possession (*"sum of salaries"* rather than *"the sum of salaries"*) — used by a fronted *"whose <aggregate> is …"* group filter. |

#### `RenderConfiguration.query_depth_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py:L35-L44`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py#L35-L44) (10 LOC)

```python
@contextlib.contextmanager
def query_depth_scope(self) -> Iterator[None]
```

**Explanation:** Increment `query_depth` for the duration of a `with` block, restoring it on
exit.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.query_depth`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:114 (fold)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:130 (test_query_depth_scope_increments_and_restores)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:128 (test_query_depth_scope_increments_and_restores)`

#### `RenderConfiguration.possessive_aggregate_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py:L47-L57`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/config.py#L47-L57) (11 LOC)

```python
@contextlib.contextmanager
def possessive_aggregate_scope(self) -> Iterator[None]
```

**Explanation:** Set `possessive_aggregate` `True` for a `with` block, restoring it on
exit.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.possessive_aggregate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:594 (QueryAssembler._for_each_header)`
