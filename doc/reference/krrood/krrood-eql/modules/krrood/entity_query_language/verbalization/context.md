[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.context`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py) (77 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `MicroplanningServices` dataclass bundling all pass-wide state for a single verbalization run (`ReferringExpressions`, `BindingScope`, `RenderConfiguration`, `Microplan`, and optional `performative_override`), instantiated via `from_expression` and shareable across multiple calls for cross-sentence coreference.

## Contents

- **Classes:** [`MicroplanningServices`](#class-microplanningservices) (1 methods)

## Classes

### Class `MicroplanningServices`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py:L26-L77`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py#L26-L77) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 7 test

The three microplanning services for one verbalization pass: the referring-
expression service, the binding scope, and the render configuration.

The split mirrors the microplanning subtasks of :cite:t:`reiter2000building`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `referring` | `ReferringExpressions` | `field(default_factory=ReferringExpressions)` | Coreference / article / disambiguation / pronoun service. |
| `binding` | `BindingScope` | `field(default_factory=BindingScope)` | Deferred-constraint frames and field-reference overrides. |
| `configuration` | `RenderConfiguration` | `field(default_factory=RenderConfiguration)` | Render-mode flags (query depth, compact predicates). |
| `microplan` | `Microplan` | `field(default_factory=Microplan)` | The plan read model — each node's plan computed once and shared (lazy / memoised). |
| `performative_override` | `Directive \| None` | `None` | An explicit opening directive (`Find` / `Generate`) chosen by the caller — typically resolved from the evaluating backend (generative → `Generate`, selective → `Find`).  When set it overrides the query-type default; `None` keeps the default derived from the query. |

#### `MicroplanningServices.from_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py:L65-L77`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py#L65-L77) (13 LOC)

```python
@classmethod
def from_expression(cls, *, expression: SymbolicExpression) -> MicroplanningServices
```

**Explanation:** Create a context with the disambiguation map pre-built for *expression*.

**Parameters:**
- `expression`: `SymbolicExpression` — Root EQL expression or query to scan.

**Returns:** `MicroplanningServices` — A fresh context whose referring service has its disambiguation map populated.

**Implementation Details:**
- Key calls: `cls`, `ReferringExpressions.from_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:74 (EQLVerbalizer.build)`
