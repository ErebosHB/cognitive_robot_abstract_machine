[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.framework.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py) (71 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the generic `Assembler[TSymbolicExpression, TPlan]` base class standardizing the two-step plan-then-realize pattern (`plan` consulting the shared `Microplan` cache, followed by `realize`) across query, match, chain, clause, inference, and instantiated assemblers.

## Contents

- **Classes:** [`Assembler`](#class-assembler) (3 methods)

## Classes

### Class `Assembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py:L23-L71`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py#L23-L71) | **Bases:** `Generic[TSymbolicExpression, TPlan]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 0 test

Realise an EQL *node* into a fragment, planning it first via the paired planner.

An assembler owns its paired planner: `assemble` plans the node, then realises the plan
into a fragment. A realisation-only construct (e.g. an ORDER BY / HAVING clause, which has
nothing to decide) sets `planner = None` and receives `plan=None`.

Reference: :cite:t:`gatt2009simplenlg` — surface realisation as a dedicated stage.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `RuleContext` | *(required)* | The per-node context (recursion entry and microplanning services). |
| `planner` | `ClassVar[type[Planner] \| None]` | `None` | The paired planner (set per family); `None` for realisation-only assemblers. |

#### `Assembler.plan`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py:L44-L52`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py#L44-L52) (9 LOC)

```python
def plan(self, *, node: TSymbolicExpression) -> TPlan | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `TSymbolicExpression` — The node to plan.

**Returns:** `TPlan | None` — The plan from the paired planner via the shared read model (computed once per node), or `None` when there is nothing to plan.

**Implementation Details:**
- Key calls: `self.context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:110 (GroupedByAssembler.clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py:61 (Assembler.assemble)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:156 (QueryAssembler.assemble_nested)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:176 (QueryAssembler.assemble_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:838 (QueryAssembler._as_noun)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:66 (DistributionRule.build)`

#### `Assembler.assemble`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py:L54-L61`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py#L54-L61) (8 LOC)

```python
def assemble(self, *, node: TSymbolicExpression) -> VerbalizationFragment
```

**Explanation:** Plan *node*, then realise the plan.

**Parameters:**
- `node`: `TSymbolicExpression` — The node to assemble.

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `self.realize`, `self.plan`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py:58 (InferenceRuleRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:50 (InstantiatedVariableRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:49 (TopLevelEntityRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:82 (EQLVerbalizer.build)`

#### `Assembler.realize`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py:L64-L71`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py#L64-L71) (8 LOC)

```python
@abstractmethod
def realize(self, *, node: TSymbolicExpression, plan: TPlan) -> VerbalizationFragment
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `TSymbolicExpression` — The node to realise.
- `plan`: `TPlan` — The plan computed for *node* (`None` for realisation-only assemblers).

**Returns:** `VerbalizationFragment` — The fragment for *node* built from its *plan*.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.aggregation.assembler.AggregationValueAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.chain.assembler.ChainAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.clauses.assembler.GroupedByAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.clauses.assembler.OrderedByAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.clauses.assembler.HavingAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.conditions.assembler.ConditionAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.inference.assembler.InferenceAssembler.realize`, `krrood.entity_query_language.verbalization.grammar.instantiated.assembler.InstantiatedAssembler.realize` (+2 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/assembler.py:61 (Assembler.assemble)`
