[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.rules`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py) (699 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 8 classes, 0 top-level functions, 47 total functions/methods (44 active, 0 test-only, 3 unreferenced)

## Overview

Defines the rule node hierarchy backing RDR decision trees using `anytree.Node`: abstract `Rule`, edge mixins `HasAlternativeRule` and `HasRefinementRule`, `SingleClassRule` (mutually exclusive refinement/alternative branches), and the multi-class family (`MultiClassTopRule`, `MultiClassRefinementRule`, `MultiClassStopRule`, `MultiClassFilterRule`). Handles rule evaluation, corner-case tracking, incremental `fit_rule` attachment, evaluation-state coloring, and Python source-code emission for conditions and conclusions.

## Contents

- **Classes:** [`Rule`](#class-rule) (30 methods), [`HasAlternativeRule`](#class-hasalternativerule) (2 methods), [`HasRefinementRule`](#class-hasrefinementrule) (2 methods), [`SingleClassRule`](#class-singleclassrule) (3 methods), [`MultiClassRefinementRule`](#class-multiclassrefinementrule) (1 methods), [`MultiClassStopRule`](#class-multiclassstoprule) (2 methods), [`MultiClassFilterRule`](#class-multiclassfilterrule) (3 methods), [`MultiClassTopRule`](#class-multiclasstoprule) (4 methods)

## Classes

### Class `Rule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L24-L419`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L24-L419) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 38 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditions` | `CallableExpression \| None` | `field(default=None)` | The conditions of the rule, which is a callable expression that takes a case and returns a boolean. |
| `conclusion` | `CallableExpression \| None` | `field(default=None)` | The conclusion of the rule, which is a callable expression that takes a case and returns a value. |
| `_parent` | `Rule \| None` | `field(default=None)` | The parent rule of this rule in the ripple down rules tree. |
| `corner_case` | `Any \| None` | `field(default=None)` | The corner case for which this rule was created. |
| `_weight` | `RDREdge \| None` | `field(default=None)` | The weight of the rule, which is the type of edge connecting the rule to its parent. |
| `conclusion_name` | `str \| None` | `field(default=None)` | The name of the conclusion of the rule, which is used to identify the conclusion |
| `uid` | `str` | `field(default_factory=lambda: str(uuid4().int))` | A unique id for the rule using uuid4 |
| `_name` | `str \| None` | `field(init=False, default=None)` | The name of the rule, which is the names of the conditions and the conclusion |
| `evaluated` | `bool` | `field(init=False, default=False)` | Whether the rule has been evaluated or not (i.e. whether the rule has been reached during evaluation of the ripple  down rules tree and the conditions have been checked). |
| `last_conclusion` | `Any \| None` | `field(init=False, default=None)` | The last conclusion of the rule, which is the conclusion of the rule when it was last evaluated. |
| `contributed` | `bool` | `field(init=False, default=False)` | Whether the rule has contributed by a value, meaning that it has fired and the conclusion has been added to the case. |
| `contributed_to_case_query` | `bool` | `field(init=False, default=False)` | Whether the rule has contributed to the case query, meaning that it has fired and the conclusion is relevant to the case query. |
| `fired` | `bool \| None` | `field(init=False, default=None)` | Whether the rule has fired or not. |
| `mutually_exclusive` | `bool` | `field(init=False, default=True)` | Whether the rule is mutually exclusive with other rules. |
| `node` | `Node \| None` | `field(init=False, default=None)` |  |

#### `Rule.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L85-L88`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L85-L88) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that creates the mirrored `anytree.Node` (`self.node`) attached to `self.parent.node` (if present), assigns its edge label `self.node.weight = self.weight.value`, and binds the back-reference `self.node._rdr_rule = self` for tree rendering and traversal.

**Implementation Details:**
- Mutates state: `self.node`
- Key calls: `Node`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Rule.descendants`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L91-L96`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L91-L96) (6 LOC)

```python
@property
def descendants(self) -> list[Rule]
```

**Explanation:** Read-only property returning `[child._rdr_rule for child in self.node.descendants]`.

**Returns:** `list[Rule]` — the descendants of this rule, which are the rules that are children of this rule in the ripple down rules tree.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:239 (RippleDownRules.get_evaluated_rule_tree)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:389 (RippleDownRules.fit)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:388 (RippleDownRules.fit)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:432 (RippleDownRules.classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1002 (RDRWithCodeWriter.all_rules)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1235 (RDRWithCodeWriter._get_types_to_import)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:106 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:148 (TestRDR.test_read_mcrdr_tree)`

#### `Rule.children`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L99-L104`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L99-L104) (6 LOC)

```python
@property
def children(self) -> list[Rule]
```

**Explanation:** Read-only property returning `[child._rdr_rule for child in self.node.children]`.

**Returns:** `list[Rule]` — the children of this rule, which are the rules that are direct children of this rule in the ripple down rules tree.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Rule.parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L107-L111`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L107-L111) (5 LOC)

```python
@property
def parent(self)
```

**Explanation:** Read-only property returning `self._parent`.

**Returns:** The parent rule of this rule.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:86 (Rule.__post_init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:456 (HasAlternativeRule.alternative)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:486 (HasRefinementRule.refinement)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:622 (MultiClassFilterRule.get_parent_to_filter)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:629 (MultiClassFilterRule.get_parent_to_filter)`

#### `Rule.parent[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L114-L121`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L114-L121) (8 LOC)

```python
@parent.setter
def parent(self, new_parent: Rule | None)
```

**Explanation:** Set the parent rule of this rule.

**Parameters:**
- `new_parent`: `Rule | None` — The new parent rule to set.

**Implementation Details:**
- Mutates state: `self._parent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:86 (Rule.__post_init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:456 (HasAlternativeRule.alternative)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:486 (HasRefinementRule.refinement)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:622 (MultiClassFilterRule.get_parent_to_filter)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:629 (MultiClassFilterRule.get_parent_to_filter)`

#### `Rule.weight`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L124-L125`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L124-L125) (2 LOC)

```python
@property
def weight(self) -> RDREdge
```

**Explanation:** Property returning the incoming `RDREdge` label (`self._weight`) connecting this rule to its parent (`Refinement`, `Alternative`, `Next`, `Filter`, or `Empty`).

**Returns:** `RDREdge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 43, tests: 6)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:87 (Rule.__post_init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:196 (Rule._post_detach)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:458 (HasAlternativeRule.alternative)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:457 (HasAlternativeRule.alternative)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:490 (HasRefinementRule.refinement)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:487 (HasRefinementRule.refinement)` (+2 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1849 (test_moving_an_arm_or_looking_holds_the_base_of_a_robot_that_stands_still)`, `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:103 (test_default_weight_survives_a_json_round_trip)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1457 (TestArticulateGraspedMechanism.test_the_mechanism_yields_to_collision_avoidance_but_not_the_grasp_by_default)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1458 (TestArticulateGraspedMechanism.test_the_mechanism_yields_to_collision_avoidance_but_not_the_grasp_by_default)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1481 (TestArticulateGraspedMechanism.test_mechanism_and_grasp_are_weighed_separately)` (+1 more)

#### `Rule.weight[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L128-L135`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L128-L135) (8 LOC)

```python
@weight.setter
def weight(self, new_weight: RDREdge)
```

**Explanation:** Set the weight of the rule, which is the type of edge connecting the rule to its parent.

**Parameters:**
- `new_weight`: `RDREdge` — The new weight to set.

**Implementation Details:**
- Mutates state: `self._weight`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 42, tests: 6)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:87 (Rule.__post_init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:196 (Rule._post_detach)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:458 (HasAlternativeRule.alternative)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:457 (HasAlternativeRule.alternative)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:490 (HasRefinementRule.refinement)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:487 (HasRefinementRule.refinement)` (+2 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1849 (test_moving_an_arm_or_looking_holds_the_base_of_a_robot_that_stands_still)`, `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:103 (test_default_weight_survives_a_json_round_trip)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1457 (TestArticulateGraspedMechanism.test_the_mechanism_yields_to_collision_avoidance_but_not_the_grasp_by_default)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1458 (TestArticulateGraspedMechanism.test_the_mechanism_yields_to_collision_avoidance_but_not_the_grasp_by_default)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1481 (TestArticulateGraspedMechanism.test_mechanism_and_grasp_are_weighed_separately)` (+1 more)

#### `Rule.get_an_updated_case_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L137-L148`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L137-L148) (12 LOC)

```python
def get_an_updated_case_copy(self, *, case: Case) -> Case
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `case`: `Case` — The case to copy and update.

**Returns:** `Case` — A copy of the case updated with this rule conclusion.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_an_updated_case_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:591 (MultiClassFilterRule.evaluate_next_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:647 (MultiClassTopRule.evaluate_next_rule)`

#### `Rule.reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L150-L155`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L150-L155) (6 LOC)

```python
def reset(self)
```

**Explanation:** Clears per-classification runtime tracking flags (`evaluated`, `fired`, `contributed`, `contributed_to_case_query`) to `False` and resets `last_conclusion = None` before each `RippleDownRules.classify` pass.

**Implementation Details:**
- Mutates state: `self.contributed`, `self.contributed_to_case_query`, `self.evaluated`, `self.fired`, `self.last_conclusion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_interfaces.py:158 (BuildProgress.advance)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:252 (apply_monitoring_level)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:398 (EvaluationContext.as_current)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:433 (RippleDownRules.classify)`

#### `Rule.color`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L158-L169`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L158-L169) (12 LOC)

```python
@property
def color(self) -> str
```

**Explanation:** Property computing the Graphviz node fill color reflecting the rule's outcome on the last classification: `'green'` if `contributed_to_case_query`, `'yellow'` if `contributed`, `'orange'` if `fired` without contributing, `'red'` if `evaluated` without firing, and `'white'` if never evaluated. Read dynamically via `getattr(node, 'color', 'white')` in `render_tree`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Rule.from_case_query`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L172-L188`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L172-L188) (17 LOC)

```python
@classmethod
def from_case_query(cls, *, case_query: CaseQuery, parent: Rule | None=None) -> Rule
```

**Explanation:** Create a SingleClassRule from a CaseQuery.

**Parameters:**
- `case_query`: `CaseQuery` — The CaseQuery to create the rule from.
- `parent`: `Rule | None` = `None` — The parent rule of this rule.

**Returns:** `Rule` — A SingleClassRule instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1351 (SingleClassRDR.update_start_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1677 (MultiClassRDR.update_start_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1802 (MultiClassRDR.add_top_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:675 (MultiClassTopRule.fit_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:667 (MultiClassTopRule.fit_rule)`

#### `Rule._post_detach`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L190-L196`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L190-L196) (7 LOC)

```python
def _post_detach(self, *, parent)
```

**Explanation:** Called after this node is detached from the tree, useful when drawing the tree.

**Parameters:**
- `parent` — The parent node from which this node was detached.

**Implementation Details:**
- Mutates state: `self.weight`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Rule.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L198-L199`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L198-L199) (2 LOC)

```python
def __call__(self, x: Case) -> Self
```

**Explanation:** Makes a `Rule` node directly callable as `rule(case)` by delegating to `self.evaluate(x=x)` and returning the next `Rule` to evaluate.

**Parameters:**
- `x`: `Case`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Rule.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L201-L213`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L201-L213) (13 LOC)

```python
def evaluate(self, *, x: Case) -> Rule
```

**Explanation:** Check if the rule or its refinement or its alternative match the case,
by checking if the conditions are met, then return the rule that matches the case.

**Parameters:**
- `x`: `Case` — The case to evaluate the rule on.

**Returns:** `Rule` — The rule that fired or the last evaluated rule if no rule fired.

**Implementation Details:**
- Mutates state: `self.evaluated`, `self.fired`
- Key calls: `self.evaluate_next_rule`, `self.conditions`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:199 (Rule.__call__)`

#### `Rule.evaluate_next_rule`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L216-L220`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L216-L220) (5 LOC)

```python
@abstractmethod
def evaluate_next_rule(self, *, x: Case)
```

**Explanation:** Evaluate the next rule after this rule is evaluated.

**Parameters:**
- `x`: `Case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rules.SingleClassRule.evaluate_next_rule`, `krrood.ripple_down_rules.rules.MultiClassStopRule.evaluate_next_rule`, `krrood.ripple_down_rules.rules.MultiClassFilterRule.evaluate_next_rule`, `krrood.ripple_down_rules.rules.MultiClassTopRule.evaluate_next_rule`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:213 (Rule.evaluate)`

#### `Rule.write_conclusion_as_source_code`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L222-L242`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L222-L242) (21 LOC)

```python
def write_conclusion_as_source_code(self, *, parent_indent: str='', defs_file: str | None=None) -> str
```

**Explanation:** Get the source code representation of the conclusion of the rule.

**Parameters:**
- `parent_indent`: `str` = `''` — The indentation of the parent rule.
- `defs_file`: `str | None` = `None` — The file to write the conclusion to if it is a definition.

**Returns:** `str` — The source code representation of the conclusion of the rule.

**Implementation Details:**
- Key calls: `open`, `f.write`, `conclusion_func.strip`, `self.get_conclusion_as_source_code`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1419 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1625 (MultiClassRDR.write_rules_as_source_code_to_file)`

#### `Rule.generated_conclusion_function_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L245-L246`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L245-L246) (2 LOC)

```python
@property
def generated_conclusion_function_name(self) -> str
```

**Explanation:** Property returning the unique Python function identifier `f'conclusion_{self.uid}'` used when writing and reloading rule conclusions in generated `_defs.py` files.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:266 (Rule.get_conclusion_as_source_code)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:611 (MultiClassFilterRule.get_conclusion_as_source_code)`

#### `Rule.generated_conditions_function_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L249-L250`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L249-L250) (2 LOC)

```python
@property
def generated_conditions_function_name(self) -> str
```

**Explanation:** Property returning the unique Python function identifier `f'conditions_{self.uid}'` used when writing and parsing `if`/`elif` conditions in generated classifier files.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:325 (Rule.write_condition_as_source_code)`

#### `Rule.get_conclusion_as_source_code`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L252-L305`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L252-L305) (54 LOC)

```python
def get_conclusion_as_source_code(self, *, conclusion: Any, parent_indent: str='') -> tuple[str | None, str]
```

**Explanation:** Rewrites a rule's conclusion function source string into a uniquely named, return-type-annotated definition for `_defs.py` paired with its indented `return conclusion_<uid>(case)` call line. Substitutes the function name with `generated_conclusion_function_name`, formats the return hint (`List[...]`, `Optional[...]`, `Union[...]`, or single type) using `stringify_type_hint` and `self.conclusion.mutually_exclusive`, and raises `ValueError` if `conclusion` does not contain a `def ` definition.

**Contract (Docstring):** Convert the conclusion of a rule to source code.

**Parameters:**
- `conclusion`: `Any` — The conclusion to convert to source code.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.

**Returns:** `tuple[str | None, str]` — The source code of the conclusion as a tuple of strings, one for the function and one for the call.

**Implementation Details:**
- Key calls: `conclusion.split`, `re.sub`, `stringify_type_hint`, `len`, `', '.join`, `conclusion_lines[0].replace`, `new_function_name.replace`, `'\n'.join(conclusion_lines).strip`, `'\n'.join`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rules.MultiClassStopRule.get_conclusion_as_source_code`, `krrood.ripple_down_rules.rules.MultiClassFilterRule.get_conclusion_as_source_code`, `krrood.ripple_down_rules.rules.MultiClassTopRule.get_conclusion_as_source_code`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:236 (Rule.write_conclusion_as_source_code)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:603 (MultiClassFilterRule.get_conclusion_as_source_code)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:682 (MultiClassTopRule.get_conclusion_as_source_code)`

#### `Rule.write_condition_as_source_code`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L307-L339`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L307-L339) (33 LOC)

```python
def write_condition_as_source_code(self, *, parent_indent: str='', defs_file: str | None=None) -> str
```

**Explanation:** Appends this rule's condition function definition (renamed to `generated_conditions_function_name` and annotated `-> bool`) to `defs_file` and returns the formatted `{parent_indent}{if_clause} conditions_<uid>(case):` header line using `_if_statement_source_code_clause()`. Raises `ValueError` if `defs_file is None` or `self.conditions.user_input` lacks a `def ` statement.

**Contract (Docstring):** Get the source code representation of the conditions of the rule.

**Parameters:**
- `parent_indent`: `str` = `''` — The indentation of the parent rule.
- `defs_file`: `str | None` = `None` — The file to write the conditions to if they are a definition.

**Returns:** `str`

**Implementation Details:**
- Key calls: `ValueError`, `self.conditions.user_input.split`, `re.sub`, `conditions_lines[0].replace`, `'\n'.join`, `open`, `f.write`, `def_code.strip`, `new_function_name.replace`, `self._if_statement_source_code_clause`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1405 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1607 (MultiClassRDR.write_rules_as_source_code_to_file)`

#### `Rule._if_statement_source_code_clause`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L342-L343`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L342-L343) (2 LOC)

```python
@abstractmethod
def _if_statement_source_code_clause(self) -> str
```

**Explanation:** Abstract method implemented by concrete rule subclasses to return the Python conditional keyword (`'if'` or `'elif'`) emitted before this rule's condition call in generated classifier source code.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rules.SingleClassRule._if_statement_source_code_clause`, `krrood.ripple_down_rules.rules.MultiClassRefinementRule._if_statement_source_code_clause`, `krrood.ripple_down_rules.rules.MultiClassTopRule._if_statement_source_code_clause`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:316 (Rule.write_condition_as_source_code)`

#### `Rule.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L346-L350`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L346-L350) (5 LOC)

```python
@property
def name(self)
```

**Explanation:** Get the name of the rule, which is the conditions and the conclusion.

**Returns:** Returns `self._name if self._name is not None else self.__str__()`.

**Implementation Details:**
- Key calls: `self.__str__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 12, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:86 (Rule.__post_init__)`

#### `Rule.name[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L353-L358`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L353-L358) (6 LOC)

```python
@name.setter
def name(self, new_name: str)
```

**Explanation:** Set the name of the rule.

**Parameters:**
- `new_name`: `str`

**Implementation Details:**
- Mutates state: `self._name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 11, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:86 (Rule.__post_init__)`

#### `Rule.semantic_condition_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L361-L367`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L361-L367) (7 LOC)

```python
@property
def semantic_condition_name(self) -> str | None
```

**Explanation:** Get the name of the conditions of the rule, which is the user input of the conditions.

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `isinstance`, `self.expression_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:408 (Rule.__str__)`

#### `Rule.semantic_conclusion_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L370-L376`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L370-L376) (7 LOC)

```python
@property
def semantic_conclusion_name(self) -> str | None
```

**Explanation:** Get the name of the conclusion of the rule, which is the user input of the conclusion.

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `isinstance`, `self.expression_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:408 (Rule.__str__)`

#### `Rule.expression_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L379-L402`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L379-L402) (24 LOC)

```python
@staticmethod
def expression_name(*, expression: CallableExpression) -> str
```

**Explanation:** Get the name of the expression, which is the user input of the expression if it exists,
otherwise it is the conclusion or conditions of the rule.

**Parameters:**
- `expression`: `CallableExpression`

**Returns:** `str`

**Implementation Details:**
- Key calls: `expression.user_input.strip`, `str`, `expression.user_input.split('(')[0].replace('def ', '').strip`, `expression.user_input.split('(')[0].replace`, `expression.user_input.split`, `expression.user_defined_name.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:366 (Rule.semantic_condition_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:375 (Rule.semantic_conclusion_name)`

#### `Rule.__str__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L404-L408`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L404-L408) (5 LOC)

```python
def __str__(self, sep='\n')
```

**Explanation:** Get the string representation of the rule, which is the conditions and the conclusion.

**Parameters:**
- `sep` = `'\n'`

**Returns:** Returns `f'{self.semantic_condition_name}{sep}=> {self.semantic_conclusion_name}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:350 (Rule.name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:411 (Rule.__repr__)`

#### `Rule.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L410-L411`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L410-L411) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Delegates `repr(rule)` directly to `self.__str__()` for readable display in debugger output and rule logs.

**Implementation Details:**
- Key calls: `self.__str__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Rule.__eq__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L413-L416`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L413-L416) (4 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `Rule` nodes for equality by checking `isinstance(other, Rule)` and comparing their unique string identifiers `other.uid == self.uid`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:201 (CaseAttribute.__eq__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:202 (CaseAttribute.__eq__)`

#### `Rule.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L418-L419`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L418-L419) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `Rule` by `hash(self.uid)` so rules can be stored in sets and dictionaries consistently with `__eq__`.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `HasAlternativeRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L423-L461`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L423-L461) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A mixin class for rules that have an alternative rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_alternative` | `Rule \| None` | `field(init=False, default=None)` | The alternative rule of the rule, which is evaluated when the rule doesn't fire. |
| `furthest_alternative` | `list[Rule] \| None` | `field(init=False, default=None)` | The furthest alternative rule of the rule, which is the last alternative rule in the chain of alternative rules. |
| `all_alternatives` | `list[Rule] \| None` | `field(init=False, default=None)` | All alternative rules of the rule, which is all the alternative rules in the chain of alternative rules. |

#### `HasAlternativeRule.alternative`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L442-L443`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L442-L443) (2 LOC)

```python
@property
def alternative(self) -> Rule | None
```

**Explanation:** Property returning the alternative sibling `Rule` (`self._alternative`) evaluated when this rule does not fire (or next in a multi-class top-rule chain), or `None` if unset.

**Returns:** `Rule | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (17 sites) (cross-pkg: 0, intra-pkg: 17, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1427 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1425 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1633 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1631 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:507 (SingleClassRule.evaluate_next_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:520 (SingleClassRule.fit_rule)` (+11 more)

#### `HasAlternativeRule.alternative[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L446-L461`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L446-L461) (16 LOC)

```python
@alternative.setter
def alternative(self, new_rule: Rule)
```

**Explanation:** Set the alternative rule of the rule. It is important that no rules should be retracted or changed,
only new rules should be added.

**Parameters:**
- `new_rule`: `Rule`

**Implementation Details:**
- Mutates state: `self._alternative`, `self.furthest_alternative`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (17 sites) (cross-pkg: 0, intra-pkg: 17, dynamic: 6, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1427 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1425 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1633 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1631 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:507 (SingleClassRule.evaluate_next_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:520 (SingleClassRule.fit_rule)` (+11 more)

### Class `HasRefinementRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L465-L492`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L465-L492) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_refinement` | `HasAlternativeRule \| None` | `field(init=False, default=None)` | The refinement rule of the rule, which is evaluated when the rule fires. |

#### `HasRefinementRule.refinement`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L472-L473`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L472-L473) (2 LOC)

```python
@property
def refinement(self) -> Rule | None
```

**Explanation:** Property returning the child exception/refinement `Rule` (`self._refinement`) evaluated when this rule fires, or `None` if no refinement exists.

**Returns:** `Rule | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (15 sites) (cross-pkg: 0, intra-pkg: 15, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1412 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1410 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1615 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1613 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:484 (HasRefinementRule.refinement)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:483 (HasRefinementRule.refinement)` (+9 more)

#### `HasRefinementRule.refinement[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L476-L492`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L476-L492) (17 LOC)

```python
@refinement.setter
def refinement(self, new_rule: Rule)
```

**Explanation:** Set the refinement rule of the rule. It is important that no rules should be retracted or changed,
only new rules should be added.

**Parameters:**
- `new_rule`: `Rule`

**Implementation Details:**
- Mutates state: `self._refinement`
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1412 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1410 (SingleClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1615 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1613 (MultiClassRDR.write_rules_as_source_code_to_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:505 (SingleClassRule.evaluate_next_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:518 (SingleClassRule.fit_rule)` (+7 more)

### Class `SingleClassRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L496-L523`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L496-L523) | **Bases:** `Rule`, `HasAlternativeRule`, `HasRefinementRule` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 8 prod, 0 test

A rule in the SingleClassRDR classifier, it can have a refinement or an alternative rule or both.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mutually_exclusive` | `bool` | `field(init=False, default=True)` |  |

#### `SingleClassRule.evaluate_next_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L503-L508`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L503-L508) (6 LOC)

```python
def evaluate_next_rule(self, *, x: Case) -> SingleClassRule
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`):** Evaluate the next rule after this rule is evaluated.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `Case`

**Returns:** `SingleClassRule` — Returns `returned_rule if returned_rule.fired else self`.

**Implementation Details:**
- Key calls: `self.refinement`, `self.alternative`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.evaluate_next_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`

#### `SingleClassRule.fit_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L510-L520`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L510-L520) (11 LOC)

```python
def fit_rule(self, *, case_query: CaseQuery)
```

**Explanation:** Creates a new `SingleClassRule` from `case_query.conditions`, `case_query.target`, and `case_query.case` (stored as its `corner_case`) with `_parent=self`, and attaches it as `self.refinement` if `self.fired` is `True` or as `self.alternative` otherwise.

**Parameters:**
- `case_query`: `CaseQuery`

**Implementation Details:**
- Mutates state: `self.alternative`, `self.refinement`
- Key calls: `SingleClassRule`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1338 (SingleClassRDR._fit_case)`

#### `SingleClassRule._if_statement_source_code_clause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L522-L523`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L522-L523) (2 LOC)

```python
def _if_statement_source_code_clause(self) -> str
```

**Explanation:** Overrides `Rule._if_statement_source_code_clause` to emit `'elif'` when this `SingleClassRule` hangs off an `RDREdge.Alternative` branch and `'if'` when it is the root or a nested refinement rule.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule._if_statement_source_code_clause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule._if_statement_source_code_clause`

### Class `MultiClassRefinementRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L527-L539`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L527-L539) | **Bases:** `Rule`, `HasAlternativeRule`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 10 prod, 0 test

A rule in the MultiClassRDR classifier, it can have an alternative rule and a top rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `top_rule` | `MultiClassTopRule \| None` | `field(init=False, default=None)` | The top rule of the rule, which is the nearest ancestor that fired and this rule is a refinement of. |
| `mutually_exclusive` | `bool` | `field(init=False, default=False)` |  |

#### `MultiClassRefinementRule._if_statement_source_code_clause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L538-L539`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L538-L539) (2 LOC)

```python
def _if_statement_source_code_clause(self) -> str
```

**Explanation:** Overrides `Rule._if_statement_source_code_clause` for multi-class stopping and filtering refinement rules, emitting `'elif'` on `RDREdge.Alternative` siblings and `'if'` for the first refinement child.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule._if_statement_source_code_clause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule._if_statement_source_code_clause`

### Class `MultiClassStopRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L543-L572`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L543-L572) | **Bases:** `MultiClassRefinementRule` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 13 prod, 3 test

A rule in the MultiClassRDR classifier, it can have an alternative rule and a top rule,
the conclusion of the rule is a Stop category meant to stop the parent conclusion from being made.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conclusion` | `CallableExpression` | `field(default_factory=lambda: CallableExpression(conclusion_type=(Stop,), conclusion=Stop.stop))` | The conclusion of the rule, which is a CallableExpression that returns a Stop category. |

#### `MultiClassStopRule.evaluate_next_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L558-L567`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L558-L567) (10 LOC)

```python
def evaluate_next_rule(self, *, x: Case) -> MultiClassRefinementRule | MultiClassTopRule | None
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`):** Evaluate the next rule after this rule is evaluated.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `Case`

**Returns:** `MultiClassRefinementRule | MultiClassTopRule | None`

**Implementation Details:**
- Key calls: `self.alternative`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.evaluate_next_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`

#### `MultiClassStopRule.get_conclusion_as_source_code`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L569-L572`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L569-L572) (4 LOC)

```python
def get_conclusion_as_source_code(self, *, conclusion: Any, parent_indent: str='') -> tuple[None, str]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code`):** Convert the conclusion of a rule to source code.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `conclusion`: `Any` — The conclusion to convert to source code.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.

**Returns:** `tuple[None, str]` — The source code of the conclusion as a tuple of strings, one for the function and one for the call.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code`

### Class `MultiClassFilterRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L576-L629`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L576-L629) | **Bases:** `MultiClassRefinementRule`, `HasRefinementRule` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 9 prod, 0 test

A rule in the MultiClassRDR classifier, it can have an alternative rule and a top rule,
the conclusion of the rule is a Filter category meant to filter the parent conclusion.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `RDREdge` | `field(init=False, default_factory=lambda: RDREdge.Filter)` |  |

#### `MultiClassFilterRule.evaluate_next_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L584-L598`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L584-L598) (15 LOC)

```python
def evaluate_next_rule(self, *, x: Case) -> MultiClassRefinementRule | MultiClassTopRule | None
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`):** Evaluate the next rule after this rule is evaluated.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `Case`

**Returns:** `MultiClassRefinementRule | MultiClassTopRule | None`

**Implementation Details:**
- Key calls: `isinstance`, `self.get_an_updated_case_copy`, `self.refinement`, `self.alternative`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.evaluate_next_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`

#### `MultiClassFilterRule.get_conclusion_as_source_code`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L600-L617`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L600-L617) (18 LOC)

```python
def get_conclusion_as_source_code(self, *, conclusion: Any, parent_indent: str='') -> tuple[None, str]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code`):** Convert the conclusion of a rule to source code.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `conclusion`: `Any` — The conclusion to convert to source code.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.

**Returns:** `tuple[None, str]` — The source code of the conclusion as a tuple of strings, one for the function and one for the call.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.get_parent_to_filter`, `conclusion_str.replace`, `func_call.replace('return ', '').strip`, `func_call.replace`, `super().get_conclusion_as_source_code`, `super`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code`

#### `MultiClassFilterRule.get_parent_to_filter`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L619-L629`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L619-L629) (11 LOC)

```python
def get_parent_to_filter(self, *, parent: None | MultiClassRefinementRule | MultiClassTopRule=None) -> MultiClassFilterRule | MultiClassTopRule
```

**Explanation:** Locates the firing ancestor `MultiClassFilterRule` or `MultiClassTopRule` whose conclusion this filter rule narrows: inspects `parent` (defaulting to `self.parent`), returns it directly if it is a firing filter/top rule, and otherwise steps up to `parent.parent`.

**Parameters:**
- `parent`: `None | MultiClassRefinementRule | MultiClassTopRule` = `None`

**Returns:** `MultiClassFilterRule | MultiClassTopRule`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:609 (MultiClassFilterRule.get_conclusion_as_source_code)`

### Class `MultiClassTopRule`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L633-L699`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L633-L699) | **Bases:** `Rule`, `HasRefinementRule`, `HasAlternativeRule` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 22 prod, 0 test

A rule in the MultiClassRDR classifier, it can have a refinement and a next rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mutually_exclusive` | `bool` | `field(init=False, default=False)` |  |
| `weight` | `RDREdge` | `field(init=False, default_factory=lambda: RDREdge.Next)` |  |

#### `MultiClassTopRule.evaluate_next_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L641-L651`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L641-L651) (11 LOC)

```python
def evaluate_next_rule(self, *, x: Case) -> MultiClassStopRule | MultiClassTopRule | None
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`):** Evaluate the next rule after this rule is evaluated.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `Case`

**Returns:** `MultiClassStopRule | MultiClassTopRule | None`

**Implementation Details:**
- Key calls: `isinstance`, `self.get_an_updated_case_copy`, `self.refinement`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.evaluate_next_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.evaluate_next_rule`

#### `MultiClassTopRule.fit_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L653-L677`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L653-L677) (25 LOC)

```python
def fit_rule(self, *, case_query: CaseQuery, refinement_type: type[MultiClassRefinementRule] | None=None)
```

**Explanation:** Attaches a new rule to this `MultiClassTopRule` during MCRDR fitting. When `self.fired` and `case_query.target != self.conclusion`, instantiates either a `MultiClassStopRule` (default) or `MultiClassFilterRule` (raising `ValueError` for unknown `refinement_type`), binds `new_rule.top_rule = self`, and assigns `self.refinement`; when `not self.fired`, attaches a new `MultiClassTopRule.from_case_query` as `self.alternative`.

**Parameters:**
- `case_query`: `CaseQuery`
- `refinement_type`: `type[MultiClassRefinementRule] | None` = `None`

**Implementation Details:**
- Mutates state: `self.alternative`, `self.refinement`
- Key calls: `MultiClassStopRule`, `MultiClassFilterRule.from_case_query`, `ValueError`, `MultiClassTopRule.from_case_query`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1745 (MultiClassRDR.stop_or_filter_conclusion)`

#### `MultiClassTopRule.get_conclusion_as_source_code`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L679-L696`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L679-L696) (18 LOC)

```python
def get_conclusion_as_source_code(self, *, conclusion: Any, parent_indent: str='') -> tuple[str, str]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code`):** Convert the conclusion of a rule to source code.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `conclusion`: `Any` — The conclusion to convert to source code.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.

**Returns:** `tuple[str, str]` — The source code of the conclusion as a tuple of strings, one for the function and one for the call.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `func_call.replace('return ', '').strip`, `func_call.replace`, `super().get_conclusion_as_source_code`, `super`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule.get_conclusion_as_source_code`

#### `MultiClassTopRule._if_statement_source_code_clause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L698-L699`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py#L698-L699) (2 LOC)

```python
def _if_statement_source_code_clause(self) -> str
```

**Explanation:** Overrides `Rule._if_statement_source_code_clause` to always return `'if'`, because every `MultiClassTopRule` in an MCRDR chain is evaluated independently rather than mutually exclusively with preceding top rules.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rules.Rule._if_statement_source_code_clause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rules.Rule._if_statement_source_code_clause`
