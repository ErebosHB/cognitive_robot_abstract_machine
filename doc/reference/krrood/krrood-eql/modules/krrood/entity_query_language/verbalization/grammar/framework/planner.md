[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.framework.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/planner.py) (35 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the minimal generic `Planner[TSymbolicExpression, TPlan]` base class exposing a single `plan() -> TPlan` method so every construct's structural analysis stays decoupled from fragment assembly.

## Contents

- **Classes:** [`Planner`](#class-planner) (1 methods)

## Classes

### Class `Planner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/planner.py:L19-L35`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/planner.py#L19-L35) | **Bases:** `Generic[TSymbolicExpression, TPlan]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 0 test

Pure analysis of a single EQL *node* into a plan of type `P`.

A planner inspects an EQL node and produces a *plan*: a plain, frozen data record of the
decisions about *what to say*. It does not build fragments, touch the verbalization context,
or recurse — the content/structure stage of the Reiter & Dale microplanning model.

Reference: :cite:t:`reiter2000building` — microplanning vs. surface realisation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `TSymbolicExpression` | *(required)* | The EQL expression being analysed. |

#### `Planner.plan`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/planner.py:L34-L35`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/planner.py#L34-L35) (2 LOC)

```python
@abstractmethod
def plan(self) -> TPlan
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `TPlan` — The plan computed from the node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.chain.planner.ChainPlanner.plan`, `krrood.entity_query_language.verbalization.grammar.clauses.planner.GroupedByPlanner.plan`, `krrood.entity_query_language.verbalization.grammar.inference.planner.InferencePlanner.plan`, `krrood.entity_query_language.verbalization.grammar.instantiated.planner.InstantiatedPlanner.plan`, `krrood.entity_query_language.verbalization.grammar.match.planner.MatchPlanner.plan`, `krrood.entity_query_language.verbalization.grammar.query.planner.QueryPlanner.plan`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py:49 (Microplan.plan_for)`
