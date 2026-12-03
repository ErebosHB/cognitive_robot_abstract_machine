[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.match.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py) (206 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AttributeAssignment`, `AttributeGroup`, `MatchPlan`, and `MatchPlanner`. Resolves a `Match` pattern and uses `group_by_owner` to partition single-hop attribute equalities by immediate owner object—splitting concrete values from `Ellipsis`-predicted fields—while separating non-attribute conditions and free `.where(...)` clauses.

## Contents

- **Classes:** [`AttributeAssignment`](#class-attributeassignment) (0 methods), [`AttributeGroup`](#class-attributegroup) (2 methods), [`MatchPlan`](#class-matchplan) (0 methods), [`MatchPlanner`](#class-matchplanner) (2 methods)

## Classes

### Class `AttributeAssignment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L20-L46`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L20-L46) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 5 prod, 0 test

One `object.attribute == value` equality from a match's construction pattern.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute` | `Attribute` | *(required)* | The matched attribute (`position.x`). |
| `value` | `SymbolicExpression` | *(required)* | The value the attribute is equated to. |
| `is_predicted` | `bool` | *(required)* | `True` when the value is `...` (Ellipsis) — the attribute is to be generated, verbalised as *"predict …"* rather than an equality. |
| `comparator` | `Comparator` | *(required)* | The source `attribute == value` equality, so an ungrouped concrete assignment can be said through the shared comparator-predicate path (and pronominalised by coreference) rather than a hand-built genitive. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AttributeGroup`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L50-L88`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L50-L88) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 9 prod, 0 test

The equality assignments that share one object — e.g. the *x*, *y*, *z* of one
position — so they can be aggregated into *"x, y, and z of the position are 1, 2,
and 3 respectively"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object` | `SymbolicExpression` | *(required)* | The object whose attributes these are — the selection itself for a direct attribute, or a sub-object chain (`pose.position`) for a nested match's attributes. |
| `assignments` | `list[AttributeAssignment]` | *(required)* | The attribute assignments on *object*, in construction order. |

#### `AttributeGroup.concrete`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L69-L77`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L69-L77) (9 LOC)

```python
@property
def concrete(self) -> list[AttributeAssignment]
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.grammar.match.planner import MatchPlanner
>>> plan = MatchPlanner(node=a(Robot)(name="R2", battery=...)).plan()
>>> len(plan.groups[0].concrete)
1

**Returns:** `list[AttributeAssignment]` — The assignments with a concrete value (the *"given that …"* part).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:205 (MatchAssembler._concrete_points)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:206 (MatchAssembler._concrete_points)`

#### `AttributeGroup.predicted`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L80-L88`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L80-L88) (9 LOC)

```python
@property
def predicted(self) -> list[AttributeAssignment]
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.grammar.match.planner import MatchPlanner
>>> plan = MatchPlanner(node=a(Robot)(name="R2", battery=...)).plan()
>>> len(plan.groups[0].predicted)
1

**Returns:** `list[AttributeAssignment]` — The Ellipsis assignments (the *"predict …"* part).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:161 (MatchAssembler._predict_point)`

### Class `MatchPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L92-L127`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L92-L127) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 0 test

The *what to say* decomposition of a match: what it selects, the grouped
construction-pattern equalities, and the free `where` conditions.

A match carries no selective/generative distinction of its own — a domain-less match can
still resolve selectively via the `SymbolGraph` (see `krrood.entity_query_language.factories.variable`)
— so the opening verb is decided solely by the backend given to `verbalize_expression`
(`krrood.entity_query_language.verbalization.context.MicroplanningServices.performative_override`),
defaulting to *"Generate"* when none is given. See `MatchAssembler`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `selection` | `SymbolicExpression` | *(required)* | The variable the match constructs/selects. |
| `groups` | `list[AttributeGroup]` | *(required)* | Single-hop construction equalities, grouped by their object. |
| `other_conditions` | `list[SymbolicExpression]` | *(required)* | Construction conditions that don't group (multi-hop chains, type filters); rendered as individual *"given that"* points. |
| `where_conditions` | `list[SymbolicExpression]` | *(required)* | The conditions added via `.where(...)`.  The plan only classifies them as the `where` part; deciding how to say a list of conditions (including folding bound pairs into a *between*) belongs to the condition verbalizer, not here. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MatchPlanner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L131-L206`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L131-L206) | **Bases:** `Planner[Match, MatchPlan]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Decompose a `Match` into a `MatchPlan`: split the construction-pattern
equalities (which become *"given that"*) from the `where` conditions, and
aggregate the single-hop equalities by their object so related attributes
(a position's x/y/z) verbalise together.

Reference: :cite:t:`reiter2000building` — content determination + aggregation (microplanning).

>>> plan = MatchPlanner(node=a(Robot)(name="R2", battery=80)).plan()
>>> len(plan.groups), len(plan.groups[0].assignments)
(1, 2)

#### `MatchPlanner.plan`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L145-L169`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L145-L169) (25 LOC)

```python
def plan(self) -> MatchPlan
```

**Explanation:** Plans the verbalization structure of a `Match` node by first resolving it (`match.resolve()`) and partitioning `match._conditions_` via `group_by_owner(..., self._as_assignment)` into per-object `AttributeGroup`s and remaining `other_conditions`. Packages `selection`, `groups`, `other_conditions`, and `match._where_conditions_` into a `MatchPlan`.

**Contract (Docstring):** >>> plan = MatchPlanner(node=a(Robot)(name="R2", battery=80)).plan()
>>> (type(plan.selection).__name__, len(plan.groups))
('Variable', 1)

**Returns:** `MatchPlan` — The match plan.

**Implementation Details:**
- Key calls: `MatchPlan`, `list`, `AttributeGroup`, `group_by_owner`, `self._as_assignment`, `match.resolve`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan`

#### `MatchPlanner._as_assignment`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:L172-L206`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py#L172-L206) (35 LOC)

```python
@staticmethod
def _as_assignment(*, condition: SymbolicExpression) -> tuple[SymbolicExpression, AttributeAssignment] | None
```

**Explanation:** Recognizes whether a `Match` pattern `condition` is a single-hop attribute equality (`owner.attr == value`). Walks `condition.left` with `walk_chain`, identifies the immediate owner (`chain[-2]` for nested chains or `root` for direct attributes), flags `Ellipsis` literals as `is_predicted=True`, and returns `(owner, AttributeAssignment(...))` or `None` for non-equality or non-attribute conditions.

**Contract (Docstring):** >>> MatchPlanner._as_assignment(condition=variable(Robot, []).battery > 50) is None
True
>>> owner, assignment = MatchPlanner._as_assignment(condition=variable(Robot, []).name == "R2")
>>> assignment.is_predicted
False

**Parameters:**
- `condition`: `SymbolicExpression` — A construction-pattern condition.

**Returns:** `tuple[SymbolicExpression, AttributeAssignment] | None` — `(object, assignment)` when *condition* is an attribute equality (`object.attr == value`) — grouping by the attribute's immediate owner so a nested match's attributes aggregate per sub-object (`pose.position.x/y/z` group under `pose.position`) — else `None` (a non-equality or non-attribute condition).

**Implementation Details:**
- Key calls: `AttributeAssignment`, `isinstance`, `len`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:158 (MatchPlanner.plan)`
