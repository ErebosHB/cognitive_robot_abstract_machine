[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.microplanning.microplan`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py) (50 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `Microplan`, the shared per-verbalization memoization read model (`plan_for(node, factory)`) ensuring expensive structural plans (such as `QueryPlan`) are computed once per node and shared consistently between grammar assemblers and `DiscourseModel`.

## Contents

- **Classes:** [`Microplan`](#class-microplan) (1 methods)

## Classes

### Class `Microplan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py:L14-L50`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py#L14-L50) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 0 test

A read model over the planners: each node's plan is computed once and cached.

Plans are pure information — the *what to say* decisions, not an action plan — so they are
computed once here and shared by every consumer (assemblers building fragments, and the
rendering passes that read provenance) rather than rebuilt on demand. The store has no
behaviour of its own: it neither builds fragments nor mutates the EQL; it only memoises.

This removes the current double-compute (the chain planner runs in both a rule's `when` and
its `build`) and gives later stages a single source of truth to consult.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_cache` | `dict[tuple[int, type], object]` | `field(default_factory=dict)` | Memoised plans keyed by `(id(node), planner)` — node *identity* (not equality, which EQL overrides to build comparators) paired with the planner that produced the plan. |

#### `Microplan.plan_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py:L34-L50`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/microplan.py#L34-L50) (17 LOC)

```python
def plan_for(self, *, node: TSymbolicExpression, planner: type[Planner[TSymbolicExpression, TPlan]]) -> TPlan
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `TSymbolicExpression` — The EQL node to plan.
- `planner`: `type[Planner[TSymbolicExpression, TPlan]]` — The planner class that analyses *node*.

**Returns:** `TPlan` — *node*'s plan, computed once and cached. The key is `(node, planner)` because one node may be analysed by several planners (a query has both a `QueryPlan` and a `GroupPlan`).

**Implementation Details:**
- Key calls: `planner(node=node).plan`, `planner`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:50 (PluralChainAttributeRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:62 (PluralChainAttributeRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:87 (BooleanAttributeChainRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:101 (BooleanAttributeChainRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:128 (PossessiveChainRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:307 (BooleanPolarityTransform.render)` (+4 more)
