[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.factories`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py) (1251 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 9 classes, 54 top-level functions, 72 total functions/methods (55 active, 17 test-only, 0 unreferenced)

## Overview

Primary user-facing DSL module (1,251 LOC, 54 factory functions and 9 AST introspection callables) exposing CRAM's declarative query vocabulary: variables (`variable`, `variable_from`, `deduced_variable`, `flat_variable`, `literal`), queries (`entity`, `set_of`), quantifiers/matchers (`a`, `an`, `the`), connectives (`and_`, `or_`, `not_`, `in_`, `contains`, `for_all`, `exists`, `concatenation`, `case_when`), aggregations (`count`, `count_all`, `count_range`, `sum`, `average`, `min`, `max`, `mode`, `multimode`), rules (`inference`, `add`, `refinement`, `alternative`, `next_rule`), causal/probabilistic markers (`cause`, `confounder`, `distribution_of`, `probability_of`), and reflection predicates (`NodeId`, `NodeDescendants`, `IsSubclass`, `type_`).

> **Module docstring:** User interface (grammar & vocabulary) for entity query language.

## Contents

- **Top-Level Functions:** [`entity`](#entity), [`set_of`](#set_of), [`variable`](#variable), [`literal`](#literal), [`deduced_variable`](#deduced_variable), [`variable_from`](#variable_from), [`concatenation`](#concatenation), [`contains`](#contains), [`in_`](#in_), [`flat_variable`](#flat_variable), [`and_`](#and_), [`or_`](#or_), [`not_`](#not_), [`for_all`](#for_all), [`exists`](#exists), [`_quantify_or_build_match`](#_quantify_or_build_match), [`an[overload]`](#anoverload), [`an[overload]`](#anoverload), [`an[overload]`](#anoverload), [`an[overload]`](#anoverload), [`an`](#an), [`a[overload]`](#aoverload), [`a[overload]`](#aoverload), [`a[overload]`](#aoverload), [`a[overload]`](#aoverload), [`a`](#a), [`the[overload]`](#theoverload), [`the[overload]`](#theoverload), [`the[overload]`](#theoverload), [`the[overload]`](#theoverload), [`the`](#the), [`add`](#add), [`inference`](#inference), [`refinement`](#refinement), [`alternative`](#alternative), [`next_rule`](#next_rule), [`case_when`](#case_when), [`max`](#max), [`mode`](#mode), [`multimode`](#multimode), [`min`](#min), [`sum`](#sum), [`average`](#average), [`count`](#count), [`count_all`](#count_all), [`count_range`](#count_range), [`distinct`](#distinct), [`get_false_statements`](#get_false_statements), [`get_true_statements`](#get_true_statements), [`evaluate_condition`](#evaluate_condition), [`type_`](#type_), [`distribution_of`](#distribution_of), [`probability_of`](#probability_of), [`_require_probabilistic_libraries`](#_require_probabilistic_libraries)
- **Classes:** [`NodeId`](#class-nodeid) (2 methods), [`NodeDescendants`](#class-nodedescendants) (2 methods), [`NodeType`](#class-nodetype) (2 methods), [`NodeChildren`](#class-nodechildren) (2 methods), [`AttributeOwnerClass`](#class-attributeownerclass) (2 methods), [`NodeParents`](#class-nodeparents) (2 methods), [`IsSubclass`](#class-issubclass) (2 methods), [`IsClass`](#class-isclass) (2 methods), [`RuntimeType`](#class-runtimetype) (2 methods)

## Top-Level Functions

### `entity`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L113-L120`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L113-L120) (8 LOC)

```python
def entity(selected_variable: T) -> Entity[T]
```

**Explanation:** Primary query factory creating a single-variable `Entity[T]` query descriptor (`Entity(_selected_variables_=(selected_variable,))`). Heavily used across `coraplex`, `semantic_digital_twin`, and `experiments` as the starting point for `.where(...)`, `.grouped_by(...)`, `.distinct()`, and quantifier wrappers (`a`/`an`/`the`).

**Contract (Docstring):** Create an entity descriptor for a selected variable.

**Parameters:**
- `selected_variable`: `T` — The variable to select in the result.

**Returns:** `Entity[T]` — Entity descriptor.

**Implementation Details:**
- Key calls: `Entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (43 sites) (cross-pkg: 43, intra-pkg: 13, dynamic: 0, tests: 596)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:195 (PlaceSettingObject.annotation_in)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:163 (MutagenesisMoleculeAggregations.atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:175 (MutagenesisMoleculeAggregations.chlorine_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:189 (MutagenesisMoleculeAggregations.branching_atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:202 (MutagenesisMoleculeAggregations.double_bond_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:215 (MutagenesisMoleculeAggregations.aromatic_bond_count)` (+37 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:511 (InferenceExplanation.get_satisfied_condition_expressions_for_the_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:536 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:552 (InferenceExplanation.get_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:569 (InferenceExplanation.get_satisfied_comparator_conditions)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:583 (InferenceExplanation.get_satisfied_comparator_conditions_between_attributes)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:614 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)` (+7 more)
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:147 (graspable_annotation)`, `test/krrood_test/dataset/example_classes.py:949 (SceneObjectAggregationBase.chair_count)`, `test/krrood_test/dataset/example_classes.py:962 (SceneObjectAggregationBase.table_count)`, `test/krrood_test/dataset/example_classes.py:1108 (PickingRobotAggregations.success_count)`, `test/krrood_test/dataset/example_classes.py:1165 (StationedPickingRobotAggregations.success_count)` (+591 more)

### `set_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L123-L130`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L123-L130) (8 LOC)

```python
def set_of(*selected_variables: Union[Selectable[T], Any]) -> SetOf
```

**Explanation:** Multi-variable query factory creating a `SetOf` query descriptor selecting a tuple of symbolic expressions (`SetOf(_selected_variables_=selected_variables)`). Evaluating a `SetOf` yields `UnificationDict` mappings from each selected expression to its bound value, widely used in joins, multi-source workloads, and grouped aggregations.

**Contract (Docstring):** Create a set descriptor for the selected variables.

**Parameters:**
- `*selected_variables`: `Union[Selectable[T], Any]` — The variables to select in the result set.

**Returns:** `SetOf` — Set descriptor.

**Implementation Details:**
- Key calls: `SetOf`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 2, dynamic: 0, tests: 108)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)`, `experiments/src/experiments/querying.py:315 (_q_total_duration)`, `experiments/src/experiments/querying.py:365 (_q_how_many_retries)`, `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:125 (goal_surface_of_object)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:269 (EntityQueryLanguageGenerativeBackend._enumerate_bindings)`, `krrood/krrood-planning/src/krrood/planning/effect.py:130 (Effect.get_change_to_state_query)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:137 (test_non_aggregated_selectables_with_aggregated_ones)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:151 (test_non_aggregated_selectables_without_aggregation_and_with_grouped_by)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:167 (test_non_aggregated_conditions_with_aggregated_ones)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:174 (test_non_aggregated_conditions_with_aggregated_ones)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:188 (test_max_grouped_by)` (+103 more)

### `variable`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L136-L162`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L136-L162) (27 LOC)

```python
def variable(type_: type[T], domain: Iterable[T] | None=None) -> Union[T, Selectable[T], Variable[T]]
```

**Explanation:** Most frequently called cross-package EQL factory (71 production cross-package refs across `coraplex`, `semantic_digital_twin`, `experiments`, and `krrood-*`) that declares a typed symbolic `Variable[T]`. It delegates domain normalization to `_resolve_domain(type_, domain)`, wrapping explicit domains in `InstanceFilteredDomain` and defaulting omitted `Symbol` domains to `InstancesOfType` backed by `SymbolGraph` (or leaving non-`Symbol` domains empty for external backends like ORMatic SQL translation).

**Contract (Docstring):** Declare a symbolic variable that can be used inside queries.

Filters the domain to elements that are instances of T.

> **Warning:**

    If no domain is provided, and the type_ is a Symbol type, then the domain is
    every instance of the type in the evaluation: the SymbolGraph's, which may
    contain unnecessarily many elements, or a state's objects when the query is
    evaluated with a state.

**Parameters:**
- `type_`: `type[T]` — The type of variable.
- `domain`: `Iterable[T] | None` = `None` — Iterable of potential values for the variable, or None. If None, the domain is every instance of a Symbol type in the evaluation; for other types the variable should not be evaluated by EQL but by another evaluator (e.g., EQL To SQL converter in Ormatic).

**Returns:** `Union[T, Selectable[T], Variable[T]]` — A Variable that can be queried for.

**Implementation Details:**
- Key calls: `Variable`, `_resolve_domain`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (71 sites) (cross-pkg: 71, intra-pkg: 22, dynamic: 0, tests: 1270)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:196 (PlaceSettingObject.annotation_in)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:565 (GarmiCleanUpDemonstration._grasps_by_closeness)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:120 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:94 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:281 (MoveAndPickUpAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:377 (MoveAndOpenAction.from_handle_by_closest_grasps)` (+65 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:247 (EntityQueryLanguageGenerativeBackend._convert_attribute_match_to_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:253 (EntityQueryLanguageGenerativeBackend._convert_attribute_match_to_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:581 (add)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:686 (max)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:710 (mode)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:726 (multimode)` (+16 more)
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:148 (graspable_annotation)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:591 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:407 (test_underspecified_language)`, `test/coraplex_test/test_plan/test_plan_statechart.py:117 (test_a_plan_grounding_an_action_mid_sequence_runs_as_one_statechart)`, `test/coraplex_test/test_plan/test_plan_statechart.py:153 (test_an_underspecified_action_is_grounded_against_the_world_the_steps_before_left)` (+1265 more)

### `literal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L165-L172`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L165-L172) (8 LOC)

```python
def literal(value: T) -> Union[T, Literal[T]]
```

**Explanation:** Declare an expression whose only value is *value*.

**Parameters:**
- `value`: `T` — The value the expression stands for.

**Returns:** `Union[T, Literal[T]]` — A literal of *value* that can be used inside queries.

**Implementation Details:**
- Key calls: `Literal`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 75)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:109 (AssertiveKnowledgeAction.to_symbolic)`
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:269 (test_a_condition_is_evaluated_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:290 (test_whether_a_condition_holds_is_decided_in_the_given_state)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:53 (is_clear)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:62 (support_in)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:192 (test_rejected_action_names_the_conditions_that_fail_in_the_state)` (+70 more)

### `deduced_variable`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L175-L184`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L175-L184) (10 LOC)

```python
def deduced_variable(type_: type[T] | None=None) -> Union[type[T], ExternallySetVariable[T]]
```

**Explanation:** Create a variable that is inferred through deductive reasoning.

**Parameters:**
- `type_`: `type[T] | None` = `None` — The type of the variable values.

**Returns:** `Union[type[T], ExternallySetVariable[T]]` — An instance of `ExternallySetVariable[T]`.

**Implementation Details:**
- Key calls: `ExternallySetVariable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (37 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 37)
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:46 (_concluding_rule_for)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:613 (test_correlated_exists_in_an_inference_rule_condition)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:630 (test_correlated_exists_in_a_refinement_condition)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:653 (test_correlated_for_all_in_an_alternative_condition)`, `test/krrood_test/test_eql/test_core/test_query_evaluated_during_another_evaluation.py:35 (build_opening_kind_rule_tree)` (+32 more)

### `variable_from`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L187-L201`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L187-L201) (15 LOC)

```python
def variable_from(domain: DomainType | T) -> T | Variable[T]
```

**Explanation:** Factory creating an untyped `Variable[T]` that ranges directly over the elements of `domain` (either a concrete iterable or another symbolic expression whose bound value is a collection, `None`, or scalar). Each invocation creates a distinct `Variable` UUID, allowing multiple variables drawn from the same collection or expression to vary independently in relational predicates and self-joins.

**Contract (Docstring):** Create a variable that ranges over the values of a domain.

Each call creates a variable of its own, so two variables from one domain range over
it independently and a condition can relate one value to another.

**Parameters:**
- `domain`: `DomainType | T` — The values, or an expression whose value, for each of its bindings, holds them; a value declared as a collection, or a collection of undeclared kind, holds its elements, `None` holds none, and any other value itself.

**Returns:** `T | Variable[T]` — A variable that can be queried for.

**Implementation Details:**
- Key calls: `Variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (18 sites) (cross-pkg: 18, intra-pkg: 9, dynamic: 0, tests: 194)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:568 (GarmiCleanUpDemonstration._grasps_by_closeness)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:294 (MoveAndPickUpAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:393 (MoveAndOpenAction.from_handle_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/core/container.py:84 (MovesContainerByItsHandle.from_handle)`, `experiments/src/experiments/circuit_learning/methods.py:883 (LearnSumProductNetworkByValidation.candidates)`, `experiments/src/experiments/circuit_learning/methods.py:881 (LearnSumProductNetworkByValidation.candidates)` (+12 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:599 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:600 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:607 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:610 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:644 (InferenceExplanation.get_conditions_that_relate_variables_of_types)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:645 (InferenceExplanation.get_conditions_that_relate_variables_of_types)` (+3 more)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:353 (test_underspecified_action)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:398 (test_underspecified_language)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:436 (test_isolation_rejected_candidate_never_touches_real_world)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:476 (test_rejected_candidates_are_tried_against_one_copy)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:507 (test_real_failure_keeps_state_and_next_trial_reflects_it)` (+189 more)

### `concatenation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L213-L219`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L213-L219) (7 LOC)

```python
def concatenation(*variables: Union[Iterable[T], Selectable[T]]) -> Union[T, Selectable[T]]
```

**Explanation:** Concatenation of two or more variables.

**Parameters:**
- `*variables`: `Union[Iterable[T], Selectable[T]]`

**Returns:** `Union[T, Selectable[T]]` — Returns `Concatenation(_operation_children_=variables)`.

**Implementation Details:**
- Key calls: `Concatenation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:606 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:609 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)`
- Test references: `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:196 (test_concatenation_evaluated_on_its_own_yields_the_values_it_selected)`, `test/krrood_test/test_eql/test_core/test_queries.py:1262 (test_concatenate)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:148 (test_uncovered_construct_raises_instead_of_degrading)`

### `contains`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L222-L233`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L222-L233) (12 LOC)

```python
def contains(container: Union[Iterable, CanBehaveLikeAVariable[T]], item: Any) -> Comparator
```

**Explanation:** Factory constructing a symbolic membership `Comparator` checking whether `container` contains `item`. Implemented as a thin semantic inversion delegating directly to `in_(item, container)` so queries read naturally either as `contains(container, item)` or `in_(item, container)` across `semantic_digital_twin`, `coraplex`, and `experiments`.

**Contract (Docstring):** Check whether a container contains an item.

**Parameters:**
- `container`: `Union[Iterable, CanBehaveLikeAVariable[T]]` — The container expression.
- `item`: `Any` — The item to look for.

**Returns:** `Comparator` — A comparator expression equivalent to `item in container`.

**Implementation Details:**
- Key calls: `in_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 2, dynamic: 0, tests: 42)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:695 (ConditionExtractor.bound_stated_by)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:187 (annotation_class_by_label)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:402 (AbstractRobotPart._robot)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:514 (InferenceExplanation.get_satisfied_condition_expressions_for_the_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:537 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:55 (test_count)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:380 (test_for_all_over_an_independent_variable_holds_globally)`, `test/krrood_test/test_eql/test_core/test_queries.py:181 (test_generate_with_using_contains)`, `test/krrood_test/test_eql/test_core/test_queries.py:219 (test_generate_with_using_and)`, `test/krrood_test/test_eql/test_core/test_queries.py:236 (test_generate_with_using_or)` (+37 more)

### `in_`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L236-L245`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L236-L245) (10 LOC)

```python
def in_(item: Any, container: Union[Iterable, CanBehaveLikeAVariable[T]])
```

**Explanation:** Factory building a symbolic membership `Comparator(left=container, right=item, operation=operator.contains)` representing `item in container`. Note that `operator.contains` expects the container on the left and the candidate item on the right, which `in_` arranges automatically while preserving Python's `item in container` argument order.

**Contract (Docstring):** Build a comparator for membership: `item in container`.

**Parameters:**
- `item`: `Any` — The candidate item.
- `container`: `Union[Iterable, CanBehaveLikeAVariable[T]]` — The container expression.

**Returns:** Comparator expression for membership.

**Implementation Details:**
- Key calls: `Comparator`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 6)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:693 (ConditionExtractor.bound_stated_by)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:233 (contains)`
- Test references: `test/krrood_test/test_eql/test_core/test_queries.py:201 (test_generate_with_using_in)`, `test/krrood_test/test_eql/test_core/test_queries.py:1191 (test_exists_and_for_all)`, `test/krrood_test/test_eql/test_core/test_queries.py:1203 (test_exists_and_for_all)`, `test/krrood_test/test_eql/test_verbalization/test_rule_doctests.py:61 (<module>)`, `test/krrood_test/test_ormatic/test_eql.py:180 (test_translate_in_operator)` (+1 more)

### `flat_variable`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L249-L258`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L249-L258) (10 LOC)

```python
@deprecated('Use variable_from, which ranges over the elements of a collection.')
def flat_variable(var: Union[CanBehaveLikeAVariable[T], Iterable[T]]) -> Union[Variable[T], T]
```

**Explanation:** Create a variable that ranges over the elements of a collection.

> **Deprecated:**
    Use `variable_from`, which this is now the same as.

**Parameters:**
- `var`: `Union[CanBehaveLikeAVariable[T], Iterable[T]]`

**Returns:** `Union[Variable[T], T]` — Returns `variable_from(var)`.

**Implementation Details:**
- Key calls: `variable_from`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (50 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 50)
- Test references: `test/krrood_test/test_eql/test_backends.py:473 (test_generative_backend_grounds_a_keyword_bound_to_a_flattening_of_a_variable)`, `test/krrood_test/test_eql/test_backends.py:518 (test_probabilistic_backend_grounds_a_keyword_bound_to_a_flattening_of_a_variable)`, `test/krrood_test/test_eql/test_backends.py:561 (test_probabilistic_backend_grounds_a_keyword_bound_to_values_created_on_every_evaluation)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:86 (test_chain_through_a_flattened_attribute_has_no_single_value)`, `test/krrood_test/test_eql/test_core/test_access_path_values.py:104 (test_chain_through_a_flattened_attribute_is_rejected_whatever_the_collection_holds)` (+45 more)

### `and_`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L264-L273`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L264-L273) (10 LOC)

```python
def and_(*conditions: ConditionType) -> ConditionType
```

**Explanation:** Variadic logical conjunction factory that combines one or more `ConditionType` operands (`SymbolicExpression` or `bool`) into a chained `AND` AST via `chained_logic(AND, *conditions)`. Heavily used across packages (23 cross-package production references) to compose multi-clause filter predicates and rule conditions.

**Contract (Docstring):** Logical conjunction of conditions.

**Parameters:**
- `*conditions`: `ConditionType` — One or more conditions to combine.

**Returns:** `ConditionType` — An AND operator joining the conditions.

**Implementation Details:**
- Key calls: `chained_logic`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (23 sites) (cross-pkg: 23, intra-pkg: 5, dynamic: 0, tests: 99)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/network_limits.py:219 (LargeMessageReceiver.unmet_requirements)`, `experiments/src/experiments/network_limits.py:215 (LargeMessageReceiver.unmet_requirements)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:240 (ConditionExtractor)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:367 (ConditionExtractor.condition_of_if)` (+17 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:80 (_build_type_existence_condition)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:838 (Match.causes_effect)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:218 (ConjunctionSourceEmitter.factory)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:334 (UnderspecifiedParameters.__post_init__)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:108 (Probability.condition_and_evidence)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:43 (test_conjunction_of_relations_needs_one_term)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:88 (test_repeated_relation_is_one_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:100 (test_one_relation_of_two_objects_is_two_variables)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:118 (test_unread_condition_is_refused_rather_than_guessed)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:139 (test_first_order_condition_is_refused_wherever_it_is_quantified)` (+94 more)

### `or_`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L276-L285`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L276-L285) (10 LOC)

```python
def or_(*conditions: ConditionType) -> ConditionType
```

**Explanation:** Variadic logical disjunction factory that combines one or more `ConditionType` operands into a chained `OR` expression tree via `chained_logic(OR, *conditions)`. Used across `experiments`, `semantic_digital_twin`, and `coraplex` for disjunctive filters and extracted task conditions.

**Contract (Docstring):** Logical disjunction of conditions.

**Parameters:**
- `*conditions`: `ConditionType` — One or more conditions to combine.

**Returns:** `ConditionType` — An OR operator joining the conditions.

**Implementation Details:**
- Key calls: `chained_logic`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 1, dynamic: 0, tests: 64)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:190 (MutagenesisMoleculeAggregations.branching_atom_count)`, `experiments/src/experiments/network_limits.py:214 (LargeMessageReceiver.unmet_requirements)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:241 (ConditionExtractor)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:367 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:374 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:375 (ConditionExtractor.condition_of_if)` (+8 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:232 (DisjunctionSourceEmitter.factory)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:54 (test_disjunction_of_relations_needs_one_term_per_alternative)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:64 (test_every_term_spans_every_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:168 (test_alternatives_on_private_relation_pairs_multiply_the_terms)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:187 (test_shared_relations_keep_the_representation_small)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:241 (test_average_simple_sets_counts_the_terms_a_representation_needs)` (+59 more)

### `not_`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L288-L294`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L288-L294) (7 LOC)

```python
def not_(operand: ConditionType) -> SymbolicExpression
```

**Explanation:** Symbolic logical negation factory that negates any `ConditionType` `operand`. If `operand` is a raw Python value rather than a `SymbolicExpression`, it promotes it to `Literal(_value_=operand)` first, then delegates to `operand._invert_()` so expressions capable of algebraic inversion (or wrapping in `Not`) return the appropriate negated AST node.

**Contract (Docstring):** A symbolic NOT operation that can be used to negate symbolic expressions.

**Parameters:**
- `operand`: `ConditionType`

**Returns:** `SymbolicExpression`

**Implementation Details:**
- Key calls: `operand._invert_`, `isinstance`, `Literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (23 sites) (cross-pkg: 23, intra-pkg: 2, dynamic: 0, tests: 60)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:367 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:372 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:426 (ConditionExtractor.condition_after_branching)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:523 (ConditionExtractor.condition_of_fallthrough)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:547 (ConditionExtractor.condition_of_expression)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:556 (ConditionExtractor.condition_of_expression)` (+17 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py:77 (GuardCondition.as_expression)`, `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:246 (NegationSourceEmitter.factory)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:76 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:141 (test_first_order_condition_is_refused_wherever_it_is_quantified)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:174 (test_negated_and_nested_propositions_are_all_read)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:214 (test_quantification_buried_under_other_operators_still_counts)`, `test/krrood_test/test_eql/test_causal/test_causes_effect.py:84 (test_causes_effect_negation_still_selects_the_complement)` (+55 more)

### `for_all`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L297-L312`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L297-L312) (16 LOC)

```python
def for_all(universal_variable: Union[CanBehaveLikeAVariable[T], T], condition: ConditionType) -> ForAll
```

**Explanation:** Universal quantifier factory returning `ForAll(left=universal_variable, right=condition)`. During evaluation, it yields outer variable binding combinations for which `condition` holds across every value in `universal_variable`'s domain.

**Contract (Docstring):** A universal on variable that finds all sets of variable bindings (values) that
satisfy the condition for **every** value of the universal_variable.

**Parameters:**
- `universal_variable`: `Union[CanBehaveLikeAVariable[T], T]` — The universal on variable that the condition must satisfy for all its values.
- `condition`: `ConditionType` — A SymbolicExpression or bool representing a condition that must be satisfied.

**Returns:** `ForAll` — A SymbolicExpression that can be evaluated producing every set that satisfies the condition.

**Implementation Details:**
- Key calls: `ForAll`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 33)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:153 (QuantifiedCondition.holds_for_every_object)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:129 (test_first_order_condition_is_refused_rather_than_instantiated)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:151 (test_first_order_condition_has_no_fixed_variable_set)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:322 (test_first_order_conditions_still_count_towards_their_kind)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:147 (test_condition_stating_one_kind_of_proposition_takes_that_kind)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:195 (test_quantifying_over_a_collection_makes_a_condition_first_order)` (+28 more)

### `exists`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L315-L330`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L315-L330) (16 LOC)

```python
def exists(universal_variable: Union[CanBehaveLikeAVariable[T], T], condition: ConditionType) -> Exists
```

**Explanation:** Existential quantifier factory returning `Exists(left=universal_variable, right=condition)`. During evaluation, it yields outer variable binding combinations for which at least one value of `universal_variable` satisfies `condition`.

**Contract (Docstring):** A universal on variable that finds all sets of variable bindings (values) that
satisfy the condition for **any** value of the universal_variable.

**Parameters:**
- `universal_variable`: `Union[CanBehaveLikeAVariable[T], T]` — The universal on variable that the condition must satisfy for any of its values.
- `condition`: `ConditionType` — A SymbolicExpression or bool representing a condition that must be satisfied.

**Returns:** `Exists` — A SymbolicExpression that can be evaluated producing every set that satisfies the condition.

**Implementation Details:**
- Key calls: `Exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 46)
- Cross-package callers: `experiments/src/experiments/querying.py:383 (_q_which_fallback)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:160 (QuantifiedCondition.holds_for_some_object)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:678 (drawers_without_a_handle)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:744 (doors_without_a_handle)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:78 (_build_type_existence_condition)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:141 (test_first_order_condition_is_refused_wherever_it_is_quantified)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:302 (test_first_order_conditions_are_counted_and_left_out_of_the_representation_cost)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:344 (test_kind_stated_only_by_first_order_conditions_reports_no_cost)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:175 (test_negated_and_nested_propositions_are_all_read)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:198 (test_quantifying_over_a_collection_makes_a_condition_first_order)` (+41 more)

### `_quantify_or_build_match`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L336-L382`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L336-L382) (47 LOC)

```python
def _quantify_or_build_match(arg: Union[T, Query, type[T], Callable[..., T]], quantifier_type: type[ResultQuantifier], quantification: ResultQuantificationConstraint | None=None, *, target_type: type[T] | None=None) -> Union[T, Query, Match[T]]
```

**Explanation:** Shared dispatch engine powering `an`, `a`, and `the` based on the runtime type of `arg`. When `arg` is a `SymbolicExpression` or `HasSymbolicOperations`, it converts it via `SymbolicExpression._as_operand_`, wraps non-`Query` selectables in `entity(arg)`, and applies `arg._quantify_(quantifier_type=quantifier_type, quantification_constraint=quantification)`. Otherwise it treats `arg` as a class or factory callable, constructs `Match(_factory_=arg, _declared_type_=target_type)`, attaches `_quantifier_type_ = quantifier_type`, and returns the `Match` builder.

**Contract (Docstring):** Shared implementation for `an` and `the`.

The behaviour is selected by the runtime type of `arg`:

* If `arg` stands for an expression - a
  `krrood.entity_query_language.core.base_expressions.SymbolicExpression` (an
  entity, a set expression, a variable or an attribute), or a
  `krrood.entity_query_language.query.match.Match`, which contributes the
  query carrying its pattern - it is quantified with `quantifier_type`. Raw
  selectables that are not already a
  `krrood.entity_query_language.query.query.Query` are first wrapped with
  `entity`.
* Otherwise `arg` is treated as a type (or a callable factory) and a structural
  `krrood.entity_query_language.query.match.Match` is built — selectable by default
  and generative-ready through a
  `krrood.entity_query_language.backends.GenerativeBackend`. Restrict the search to
  specific instances with `krrood.entity_query_language.query.match.Match.from_`.
  The match reads like an instance of the matched class, both statically (the
  overloads return `Union[T, Match[T]]`, so IDEs offer the class's own attributes)
  and at runtime (attribute access is delegated symbolically, see
  `krrood.entity_query_language.query.match.Match.__getattr__`).

**Parameters:**
- `arg`: `Union[T, Query, type[T], Callable[..., T]]` — An entity/set/variable/attribute to quantify, or a type/callable to match.
- `quantifier_type`: `type[ResultQuantifier]` — The result quantifier to apply (`An` or `The`).
- `quantification`: `ResultQuantificationConstraint | None` = `None` — Optional quantification constraint (quantify path only).
- `target_type`: `type[T] | None` = `None` — Optional explicit type for callable factories (match path only).

**Returns:** `Union[T, Query, Match[T]]` — A quantified query, or a `Match` builder.

**Implementation Details:**
- Key calls: `Match`, `isinstance`, `SymbolicExpression._as_operand_`, `entity`, `arg._quantify_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:457 (an)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:567 (the)`
- Test references: `test/krrood_test/test_eql/test_scope.py:147 (test_eql_factory_namespace_excludes_private_names)`

### `an[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L402-L407`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L402-L407) (6 LOC)

```python
@overload
def an(entity_: type[T], quantification: None=..., *, target_type: None=...) -> Union[T, Match[T]]
```

**Explanation:** Type-checker overload of `an(entity_: type[T], ...)` returning `Union[T, Match[T]]`. Instructs static analyzers and IDEs that passing a class builds a `Match[T]` while still exposing `T`'s attributes directly for fluent symbolic attribute access.

**Parameters:**
- `entity_`: `type[T]`
- `quantification`: `None` = `...`
- `target_type`: `None` = `...`

**Returns:** `Union[T, Match[T]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 3, dynamic: 0, tests: 424)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:194 (PlaceSettingObject.annotation_in)`, `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:56 (MassDistribution.generate_objects)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)` (+13 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:516 (a)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:101 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:38 (test_underspecified_query_has_exactly_one_mass_variable)`, `test/krrood_test/test_eql/test_backends.py:140 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:169 (test_the_collections_of_objects_the_database_backend_returns_stay_readable)`, `test/krrood_test/test_eql/test_backends.py:241 (test_enum_value_as_literal)` (+419 more)

### `an[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L411-L416`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L411-L416) (6 LOC)

```python
@overload
def an(entity_: TSymbolicExpression, quantification: ResultQuantificationConstraint | None=..., *, target_type: None=...) -> TSymbolicExpression
```

**Explanation:** Type-checker overload of `an(entity_: TSymbolicExpression, quantification=...)` returning `TSymbolicExpression`. Preserves the exact symbolic expression subtype when quantifying an existing `Entity`, `SetOf`, `Variable`, or `MappedVariable` with an optional `ResultQuantificationConstraint`.

**Parameters:**
- `entity_`: `TSymbolicExpression`
- `quantification`: `ResultQuantificationConstraint | None` = `...`
- `target_type`: `None` = `...`

**Returns:** `TSymbolicExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 3, dynamic: 0, tests: 424)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:194 (PlaceSettingObject.annotation_in)`, `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:56 (MassDistribution.generate_objects)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)` (+13 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:516 (a)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:101 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:38 (test_underspecified_query_has_exactly_one_mass_variable)`, `test/krrood_test/test_eql/test_backends.py:140 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:169 (test_the_collections_of_objects_the_database_backend_returns_stay_readable)`, `test/krrood_test/test_eql/test_backends.py:241 (test_enum_value_as_literal)` (+419 more)

### `an[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L420-L425`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L420-L425) (6 LOC)

```python
@overload
def an(entity_: Callable[..., T], quantification: None=..., *, target_type: type[T]=...) -> Union[T, Match[T]]
```

**Explanation:** Type-checker overload of `an(entity_: Callable[..., T], *, target_type: type[T] = ...)` returning `Union[T, Match[T]]`. Enables factory functions or constructors to build a typed `Match[T]` whose attributes mirror `T` when an explicit `target_type` is supplied.

**Parameters:**
- `entity_`: `Callable[..., T]`
- `quantification`: `None` = `...`
- `target_type`: `type[T]` = `...`

**Returns:** `Union[T, Match[T]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 3, dynamic: 0, tests: 424)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:194 (PlaceSettingObject.annotation_in)`, `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:56 (MassDistribution.generate_objects)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)` (+13 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:516 (a)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:101 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:38 (test_underspecified_query_has_exactly_one_mass_variable)`, `test/krrood_test/test_eql/test_backends.py:140 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:169 (test_the_collections_of_objects_the_database_backend_returns_stay_readable)`, `test/krrood_test/test_eql/test_backends.py:241 (test_enum_value_as_literal)` (+419 more)

### `an[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L429-L434`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L429-L434) (6 LOC)

```python
@overload
def an(entity_: T, quantification: ResultQuantificationConstraint | None=..., *, target_type: None=...) -> T
```

**Explanation:** Fallback type-checker overload of `an(entity_: T, quantification=...)` returning `T`. Handles statically typed variable references typed as `T` (e.g., variables produced by `variable(SomeClass)`) so quantifying them preserves their domain type `T`.

**Parameters:**
- `entity_`: `T`
- `quantification`: `ResultQuantificationConstraint | None` = `...`
- `target_type`: `None` = `...`

**Returns:** `T`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 3, dynamic: 0, tests: 424)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:194 (PlaceSettingObject.annotation_in)`, `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:56 (MassDistribution.generate_objects)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)` (+13 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:516 (a)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:101 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:38 (test_underspecified_query_has_exactly_one_mass_variable)`, `test/krrood_test/test_eql/test_backends.py:140 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:169 (test_the_collections_of_objects_the_database_backend_returns_stay_readable)`, `test/krrood_test/test_eql/test_backends.py:241 (test_enum_value_as_literal)` (+419 more)

### `an`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L437-L459`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L437-L459) (23 LOC)

```python
def an(entity_, quantification=None, *, target_type=None)
```

**Explanation:** Primary indefinite quantifier and match factory used when the following noun begins with a vowel sound (e.g., `an(entity(x))` or `an(Interval)`). Delegates directly to `_quantify_or_build_match(entity_, An, quantification, target_type=target_type)`, either wrapping an expression in an `An` zero-or-more result quantifier or constructing a `Match` builder.

**Contract (Docstring):** Select all values satisfying the given description.

Depending on `entity_` this either quantifies an existing symbolic expression with the
`An` quantifier (zero or more results), or builds a structural `Match` when `entity_`
is a type or a callable factory. See `_quantify_or_build_match` for details;
restrict a match to specific instances with
`krrood.entity_query_language.query.match.Match.from_`.

**Parameters:**
- `entity_` — An entity/set/variable/attribute to quantify, or a type/callable to match.
- `quantification` = `None` — Optional quantification constraint (quantify path only).
- `target_type` = `None` — Optional explicit type for callable factories (match path only).

**Returns:** The applied quantifier or the constructed match.

**Implementation Details:**
- Key calls: `_quantify_or_build_match`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 3, dynamic: 0, tests: 424)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:194 (PlaceSettingObject.annotation_in)`, `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:56 (MassDistribution.generate_objects)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)` (+13 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:516 (a)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:101 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:38 (test_underspecified_query_has_exactly_one_mass_variable)`, `test/krrood_test/test_eql/test_backends.py:140 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:169 (test_the_collections_of_objects_the_database_backend_returns_stay_readable)`, `test/krrood_test/test_eql/test_backends.py:241 (test_enum_value_as_literal)` (+419 more)

### `a[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L463-L468`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L463-L468) (6 LOC)

```python
@overload
def a(entity_: type[T], quantification: None=..., *, target_type: None=...) -> Union[T, Match[T]]
```

**Explanation:** Type-checker overload of `a(entity_: type[T], ...)` returning `Union[T, Match[T]]`. Provides IDE attribute completion for `T` when `a(SomeClass)` constructs a `Match[T]` pattern.

**Parameters:**
- `entity_`: `type[T]`
- `quantification`: `None` = `...`
- `target_type`: `None` = `...`

**Returns:** `Union[T, Match[T]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (55 sites) (cross-pkg: 55, intra-pkg: 2, dynamic: 0, tests: 599)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:541 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:533 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:119 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:109 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:107 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:106 (TransportAction.from_graspable_by_closest_grasps)` (+49 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:71 (ParameterSpace.underspecified_pattern)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:333 (test_bowl_and_cup_picked_up_as_statements_are_moved_onto_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2328 (test_a_cup_picked_up_by_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2361 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2360 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:590 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)` (+594 more)

### `a[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L472-L477`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L472-L477) (6 LOC)

```python
@overload
def a(entity_: TSymbolicExpression, quantification: ResultQuantificationConstraint | None=..., *, target_type: None=...) -> TSymbolicExpression
```

**Explanation:** Type-checker overload of `a(entity_: TSymbolicExpression, quantification=...)` returning `TSymbolicExpression`. Retains the concrete symbolic expression type when quantifying an existing query or variable with optional cardinality constraints.

**Parameters:**
- `entity_`: `TSymbolicExpression`
- `quantification`: `ResultQuantificationConstraint | None` = `...`
- `target_type`: `None` = `...`

**Returns:** `TSymbolicExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (55 sites) (cross-pkg: 55, intra-pkg: 2, dynamic: 0, tests: 599)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:541 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:533 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:119 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:109 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:107 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:106 (TransportAction.from_graspable_by_closest_grasps)` (+49 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:71 (ParameterSpace.underspecified_pattern)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:333 (test_bowl_and_cup_picked_up_as_statements_are_moved_onto_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2328 (test_a_cup_picked_up_by_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2361 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2360 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:590 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)` (+594 more)

### `a[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L481-L486`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L481-L486) (6 LOC)

```python
@overload
def a(entity_: Callable[..., T], quantification: None=..., *, target_type: type[T]=...) -> Union[T, Match[T]]
```

**Explanation:** Type-checker overload of `a(entity_: Callable[..., T], *, target_type: type[T] = ...)` returning `Union[T, Match[T]]`. Types callable-backed `Match[T]` expressions constructed via `a(factory_fn, target_type=...)`.

**Parameters:**
- `entity_`: `Callable[..., T]`
- `quantification`: `None` = `...`
- `target_type`: `type[T]` = `...`

**Returns:** `Union[T, Match[T]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (55 sites) (cross-pkg: 55, intra-pkg: 2, dynamic: 0, tests: 599)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:541 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:533 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:119 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:109 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:107 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:106 (TransportAction.from_graspable_by_closest_grasps)` (+49 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:71 (ParameterSpace.underspecified_pattern)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:333 (test_bowl_and_cup_picked_up_as_statements_are_moved_onto_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2328 (test_a_cup_picked_up_by_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2361 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2360 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:590 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)` (+594 more)

### `a[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L490-L495`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L490-L495) (6 LOC)

```python
@overload
def a(entity_: T, quantification: ResultQuantificationConstraint | None=..., *, target_type: None=...) -> T
```

**Explanation:** Fallback type-checker overload of `a(entity_: T, quantification=...)` returning `T`. Preserves domain type `T` when quantifying variables whose static type is `T`.

**Parameters:**
- `entity_`: `T`
- `quantification`: `ResultQuantificationConstraint | None` = `...`
- `target_type`: `None` = `...`

**Returns:** `T`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (55 sites) (cross-pkg: 55, intra-pkg: 2, dynamic: 0, tests: 599)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:541 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:533 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:119 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:109 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:107 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:106 (TransportAction.from_graspable_by_closest_grasps)` (+49 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:71 (ParameterSpace.underspecified_pattern)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:333 (test_bowl_and_cup_picked_up_as_statements_are_moved_onto_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2328 (test_a_cup_picked_up_by_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2361 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2360 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:590 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)` (+594 more)

### `a`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L498-L516`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L498-L516) (19 LOC)

```python
def a(entity_, quantification=None, *, target_type=None)
```

**Explanation:** Indefinite quantifier and match factory paired with consonant-initial nouns (e.g., `a(Drawer)` or `a(set_of(...))`), one of the highest-traffic EQL entry points (55 cross-package production calls across `coraplex`, `semantic_digital_twin`, and `experiments`). Defined as a real wrapper function delegating to `an(...)` rather than an alias so its `__name__` remains `'a'` for introspection and doctest namespaces.

**Contract (Docstring):** Select all values satisfying the given description.

This accommodates words not starting with a vowel; it delegates to `an`. It is a real
function (not an `a = an` alias) so its `__name__` is `"a"`, which lets tools that key a
namespace by `__name__` (e.g. the doctest harness) expose it under the name `a`.

**Parameters:**
- `entity_` — An entity/set/variable/attribute to quantify, or a type/callable to match.
- `quantification` = `None` — Optional quantification constraint (quantify path only).
- `target_type` = `None` — Optional explicit type for callable factories (match path only).

**Returns:** The applied quantifier or the constructed match.

**Implementation Details:**
- Key calls: `an`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (55 sites) (cross-pkg: 55, intra-pkg: 2, dynamic: 0, tests: 599)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:541 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:533 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:119 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:109 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:107 (TransportAction.from_graspable_by_closest_grasps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:106 (TransportAction.from_graspable_by_closest_grasps)` (+49 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py:17 (EntityQueryLanguageRules)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:71 (ParameterSpace.underspecified_pattern)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:333 (test_bowl_and_cup_picked_up_as_statements_are_moved_onto_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2328 (test_a_cup_picked_up_by_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2361 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2360 (test_a_carry_grounded_from_a_statement_ends_upright)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:590 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)` (+594 more)

### `the[overload]`

- **Kind:** `overload` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L520-L524`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L520-L524) (5 LOC)

```python
@overload
def the(entity_: type[T], *, target_type: None=...) -> Union[T, Match[T]]
```

**Explanation:** Type-checker overload of `the(entity_: type[T])` returning `Union[T, Match[T]]`. Indicates that passing a class to `the(...)` builds a `Match[T]` expecting a unique matching instance while exposing `T`'s attributes.

**Parameters:**
- `entity_`: `type[T]`
- `target_type`: `None` = `...`

**Returns:** `Union[T, Match[T]]`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (53 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 53)
- Test references: `test/krrood_test/test_eql/test_comparator_operand_order.py:21 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_core/test_queries.py:447 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:453 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:700 (test_select_predicate)`, `test/krrood_test/test_eql/test_core/test_queries.py:722 (test_is_same_entity_predicate_in_query)` (+48 more)

### `the[overload]`

- **Kind:** `overload` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L528-L532`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L528-L532) (5 LOC)

```python
@overload
def the(entity_: TSymbolicExpression, *, target_type: None=...) -> TSymbolicExpression
```

**Explanation:** Type-checker overload of `the(entity_: TSymbolicExpression)` returning `TSymbolicExpression`. Preserves the symbolic expression type when enforcing unique-result (`The`) quantification on an existing query or expression.

**Parameters:**
- `entity_`: `TSymbolicExpression`
- `target_type`: `None` = `...`

**Returns:** `TSymbolicExpression`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (53 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 53)
- Test references: `test/krrood_test/test_eql/test_comparator_operand_order.py:21 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_core/test_queries.py:447 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:453 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:700 (test_select_predicate)`, `test/krrood_test/test_eql/test_core/test_queries.py:722 (test_is_same_entity_predicate_in_query)` (+48 more)

### `the[overload]`

- **Kind:** `overload` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L536-L540`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L536-L540) (5 LOC)

```python
@overload
def the(entity_: Callable[..., T], *, target_type: type[T]=...) -> Union[T, Match[T]]
```

**Explanation:** Type-checker overload of `the(entity_: Callable[..., T], *, target_type: type[T] = ...)` returning `Union[T, Match[T]]`. Types factory-callable unique match expressions built with `the(...)`.

**Parameters:**
- `entity_`: `Callable[..., T]`
- `target_type`: `type[T]` = `...`

**Returns:** `Union[T, Match[T]]`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (53 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 53)
- Test references: `test/krrood_test/test_eql/test_comparator_operand_order.py:21 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_core/test_queries.py:447 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:453 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:700 (test_select_predicate)`, `test/krrood_test/test_eql/test_core/test_queries.py:722 (test_is_same_entity_predicate_in_query)` (+48 more)

### `the[overload]`

- **Kind:** `overload` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L544-L548`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L544-L548) (5 LOC)

```python
@overload
def the(entity_: T, *, target_type: None=...) -> T
```

**Explanation:** Fallback type-checker overload of `the(entity_: T)` returning `T`. Preserves the domain type `T` when wrapping a typed variable in a unique `The` quantifier.

**Parameters:**
- `entity_`: `T`
- `target_type`: `None` = `...`

**Returns:** `T`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (53 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 53)
- Test references: `test/krrood_test/test_eql/test_comparator_operand_order.py:21 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_core/test_queries.py:447 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:453 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:700 (test_select_predicate)`, `test/krrood_test/test_eql/test_core/test_queries.py:722 (test_is_same_entity_predicate_in_query)` (+48 more)

### `the`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L551-L567`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L551-L567) (17 LOC)

```python
def the(entity_, *, target_type=None)
```

**Explanation:** Select the unique value satisfying the given description.

Behaves like `an` but applies the `The` quantifier, which expects exactly one
result when the expression is materialized (raising otherwise). Restrict a match to
specific instances with `krrood.entity_query_language.query.match.Match.from_`.

**Parameters:**
- `entity_` — An entity/set/variable/attribute to quantify, or a type/callable to match.
- `target_type` = `None` — Optional explicit type for callable factories (match path only).

**Returns:** The applied quantifier or the constructed match.

**Implementation Details:**
- Key calls: `_quantify_or_build_match`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (53 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 53)
- Test references: `test/krrood_test/test_eql/test_comparator_operand_order.py:21 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_core/test_queries.py:447 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:453 (test_the)`, `test/krrood_test/test_eql/test_core/test_queries.py:700 (test_select_predicate)`, `test/krrood_test/test_eql/test_core/test_queries.py:722 (test_is_same_entity_predicate_in_query)` (+48 more)

### `add`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L573-L581`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L573-L581) (9 LOC)

```python
def add(variable: Any, value: Any) -> None
```

**Explanation:** Add a value to a variable.

**Parameters:**
- `variable`: `Any` — The variable to which the value will be added.
- `value`: `Any` — The value to be added to the variable.

**Returns:** `None` — None

**Implementation Details:**
- Key calls: `Add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 76)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:102 (RuleTreeSourceEmitter.emit_rule_body)`
- Test references: `test/krrood_test/test_eql/test_core/test_query_evaluated_during_another_evaluation.py:42 (build_opening_kind_rule_tree)`, `test/krrood_test/test_eql/test_core/test_query_evaluated_during_another_evaluation.py:40 (build_opening_kind_rule_tree)`, `test/krrood_test/test_eql/test_core/test_query_evaluated_during_another_evaluation.py:38 (build_opening_kind_rule_tree)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:61 (test_an_else_concludes_for_children_an_earlier_branch_failed_on_the_household)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:59 (test_an_else_concludes_for_children_an_earlier_branch_failed_on_the_household)` (+71 more)

### `inference`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L584-L598`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L584-L598) (15 LOC)

```python
def inference(factory: Callable[..., T]) -> Callable[..., InstantiatedVariable[T]]
```

**Explanation:** Higher-order factory that wraps a domain class or constructor `factory` into a keyword-argument callable returning `InstantiatedVariable(_factory_=factory, _kwargs_=kwargs)`. Actively used across `semantic_digital_twin`'s `world_rdr/rules.py` and `experiments` to infer new semantic annotations (such as handles, drawers, and doors) whenever rule conditions hold.

**Contract (Docstring):** This returns a factory function that creates a new variable whose values *factory*
builds, and takes keyword arguments for *factory*.

**Parameters:**
- `factory`: `Callable[..., T]` — The callable that builds the values, such as a class or a factory method; the variable's type is the type it builds.

**Returns:** `Callable[..., InstantiatedVariable[T]]` — The factory function for creating a new variable.

**Implementation Details:**
- Key calls: `InstantiatedVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 1, dynamic: 0, tests: 155)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:198 (_workload_inference)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:620 (handles)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:650 (drawers_with_a_handle)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:672 (drawers_without_a_handle)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:697 (doors_with_a_handle)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:734 (doors_without_a_handle)` (+2 more)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:101 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/krrood_test/dataset/stacking_blocks.py:236 (BuildBlock.effects)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:620 (test_correlated_exists_in_an_inference_rule_condition)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:637 (test_correlated_exists_in_a_refinement_condition)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:633 (test_correlated_exists_in_a_refinement_condition)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:660 (test_correlated_for_all_in_an_alternative_condition)` (+150 more)

### `refinement`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L601-L612`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L601-L612) (12 LOC)

```python
def refinement(*conditions: ConditionType) -> SymbolicExpression
```

**Explanation:** Add a refinement branch (ExceptIf node with its right the new conditions and its
left the base/parent rule/query) to the current condition tree.

Each provided condition is chained with AND, and the resulting branch is connected
via ExceptIf to the current node, representing a refinement/specialization path.

**Parameters:**
- `*conditions`: `ConditionType` — The refinement conditions. They are chained with AND.

**Returns:** `SymbolicExpression` — The newly created branch node for further chaining.

**Implementation Details:**
- Key calls: `Refinement.create_and_update_rule_tree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 24)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:308 (RefinementBranchSourceEmitter.factory)`
- Test references: `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:634 (test_correlated_exists_in_a_refinement_condition)`, `test/krrood_test/test_eql/test_core/test_query_evaluated_during_another_evaluation.py:39 (build_opening_kind_rule_tree)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:240 (test_every_alternative_in_a_refinement_block_is_an_else_if_of_that_refinement)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:273 (test_an_alternative_after_a_nested_refinement_is_an_else_if_of_the_outer_one)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:271 (test_an_alternative_after_a_nested_refinement_is_an_else_if_of_the_outer_one)` (+19 more)

### `alternative`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L615-L625`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L615-L625) (11 LOC)

```python
def alternative(*conditions: ConditionType) -> SymbolicExpression
```

**Explanation:** Add an alternative branch (logical ElseIf) to the current condition tree.

Each provided condition is chained with AND, and the resulting branch is connected
via ElseIf to the current node, representing an alternative path.

**Parameters:**
- `*conditions`: `ConditionType` — Conditions to chain with AND and attach as an alternative.

**Returns:** `SymbolicExpression` — The newly created branch node for further chaining.

**Implementation Details:**
- Key calls: `Alternative.create_and_update_rule_tree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 35)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:322 (AlternativeBranchSourceEmitter.factory)`
- Test references: `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:657 (test_correlated_for_all_in_an_alternative_condition)`, `test/krrood_test/test_eql/test_core/test_query_evaluated_during_another_evaluation.py:41 (build_opening_kind_rule_tree)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:60 (test_an_else_concludes_for_children_an_earlier_branch_failed_on_the_household)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:58 (test_an_else_concludes_for_children_an_earlier_branch_failed_on_the_household)`, `test/krrood_test/test_eql/test_core/test_rule_tree_alternatives.py:84 (test_a_default_concludes_only_for_voters_no_vote_approves_for)` (+30 more)

### `next_rule`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L628-L638`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L628-L638) (11 LOC)

```python
def next_rule(*conditions: ConditionType) -> SymbolicExpression
```

**Explanation:** Add a consequent rule that gets always executed after the current rule.

Each provided condition is chained with AND, and the resulting branch is connected
via Next to the current node, representing the next path.

**Parameters:**
- `*conditions`: `ConditionType` — Conditions to chain with AND and attach as an alternative.

**Returns:** `SymbolicExpression` — The newly created branch node for further chaining.

**Implementation Details:**
- Key calls: `Next.create_and_update_rule_tree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:336 (NextBranchSourceEmitter.factory)`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:638 (test_rule_tree_with_multiple_alternatives_better_rule_tree_optimized)`, `test/krrood_test/test_eql/test_scope.py:110 (test_eql_factory_namespace_has_core_verbs)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:355 (test_next_branches_are_independent_disjuncts_with_no_cross_guards)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:386 (test_ambiguous_value_produces_one_sufficient_condition_set_per_path)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:470 (test_index_builds_once_and_serves_every_conclusion_value_from_cache)`

### `case_when`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L644-L664`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L644-L664) (21 LOC)

```python
def case_when(condition: SymbolicExpression, then_value: SymbolicExpression, else_value: SymbolicExpression | None=None) -> CaseWhen
```

**Explanation:** Create a CASE WHEN ... THEN ... ELSE ... END expression.

.. code-block:: python

    action = variable(MoveAction, domain=[])
    query = an(set_of(
        min(case_when(action.polymorphic_type == 'PickUpActionDAO', action.database_id))
    ))

**Parameters:**
- `condition`: `SymbolicExpression` — The condition to evaluate
- `then_value`: `SymbolicExpression` — The value if condition is true
- `else_value`: `SymbolicExpression | None` = `None` — The value if condition is false

**Returns:** `CaseWhen` — A CaseWhen expression

**Implementation Details:**
- Key calls: `CaseWhen`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql/test_core/test_expression_graph_rewiring.py:64 (test_replacing_a_child_replaces_every_branch_of_a_case_holding_it)`, `test/krrood_test/test_ormatic/test_eql.py:1413 (test_case_when_with_min)`, `test/krrood_test/test_ormatic/test_eql.py:1448 (test_case_when_direct_in_set_of)`, `test/krrood_test/test_ormatic/test_eql.py:1478 (test_case_when_with_max)`

### `max`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L670-L690`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L670-L690) (21 LOC)

```python
def max(variable: Selectable[T], key: Callable | None=None, default: T | None=None, distinct: bool=False) -> Union[T, Max[T]]
```

**Explanation:** Aggregation factory constructing a `Max` node over `variable` with optional comparison `key`, empty-group `default`, and `distinct` deduplication flag. Evaluates to the maximum bound value per group (or overall) in grouped or bare aggregation queries.

**Contract (Docstring):** Maps the variable values to their maximum value.

**Parameters:**
- `variable`: `Selectable[T]` — The variable for which the maximum value is to be found.
- `key`: `Callable | None` = `None` — A function that extracts a comparison key from each variable value.
- `default`: `T | None` = `None` — The value returned when the iterable is empty.
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, Max[T]]` — A Max object that can be evaluated to find the maximum value.

**Implementation Details:**
- Key calls: `Max`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 58)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)`, `experiments/src/experiments/querying.py:317 (_q_total_duration)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:25 (test_unwrap_result_quantifiers_strips_the_wrapper)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:36 (test_selected_aggregator_present_only_for_an_aggregation_entity)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:42 (test_is_aggregation_subquery_distinguishes_aggregation_from_plain)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:48 (test_is_calculation_value_sees_through_result_quantifiers)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:54 (test_unconstrained_aggregation_subquery_is_collapsible)` (+53 more)

### `mode`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L693-L710`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L693-L710) (18 LOC)

```python
def mode(variable: Selectable[T], default: T | None=None) -> Union[T, Mode[T]]
```

**Explanation:** Calculate and return the first mode from the variable values.

The mode is the most common value in the iterable. It is found by counting the
occurrences of each value and returning the one with the highest count. If there are
multiple values with the same highest count, the first one encountered is returned.
This is an aggregation function, thus the query will be fully evaluated before the
result is returned.

**Parameters:**
- `variable`: `Selectable[T]` — The variable for which the mode value is to be found.
- `default`: `T | None` = `None` — The value returned when the iterable is empty.

**Returns:** `Union[T, Mode[T]]` — A Max object that can be evaluated to find the mode value.

**Implementation Details:**
- Key calls: `Mode`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:714 (test_mode_and_multi_mode)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:718 (test_mode_and_multi_mode)`

### `multimode`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L713-L726`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L713-L726) (14 LOC)

```python
def multimode(variable: Selectable[T], default: T | None=None) -> Union[T, MultiMode[T]]
```

**Explanation:** Calculate and return all mode values from the variable values.

Similar to `krrood.entity_query_language.factories.mode` but returns all values that have the same mode value (i.e., all values that have the same highest count).

**Parameters:**
- `variable`: `Selectable[T]` — The variable for which the mode value is to be found.
- `default`: `T | None` = `None` — The value returned when the iterable is empty.

**Returns:** `Union[T, MultiMode[T]]` — A Max object that can be evaluated to find the mode value.

**Implementation Details:**
- Key calls: `MultiMode`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:715 (test_mode_and_multi_mode)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:719 (test_mode_and_multi_mode)`

### `min`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L729-L749`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L729-L749) (21 LOC)

```python
def min(variable: Selectable[T], key: Callable | None=None, default: T | None=None, distinct: bool=False) -> Union[T, Min[T]]
```

**Explanation:** Aggregation factory constructing a `Min` node over `variable` with optional `key`, `default`, and `distinct` parameters. Evaluates to the minimum bound value within each group or over the whole query result stream.

**Contract (Docstring):** Maps the variable values to their minimum value.

**Parameters:**
- `variable`: `Selectable[T]` — The variable for which the minimum value is to be found.
- `key`: `Callable | None` = `None` — A function that extracts a comparison key from each variable value.
- `default`: `T | None` = `None` — The value returned when the iterable is empty.
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, Min[T]]` — A Min object that can be evaluated to find the minimum value.

**Implementation Details:**
- Key calls: `Min`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 14)
- Cross-package callers: `experiments/src/experiments/querying.py:316 (_q_total_duration)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:411 (test_max_min_on_entity)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:422 (test_max_min_without_entity)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:749 (test_nearest_object_type)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:753 (test_nearest_object_type)`, `test/krrood_test/test_eql/test_core/test_queries.py:1720 (test_empty_data_to_aggregator)` (+9 more)

### `sum`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L752-L772`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L752-L772) (21 LOC)

```python
def sum(variable: Union[T, Selectable[T]], key: Callable | None=None, default: T | None=None, distinct: bool=False) -> Union[T, Sum]
```

**Explanation:** Computes the sum of values produced by the given variable.

**Parameters:**
- `variable`: `Union[T, Selectable[T]]` — The variable for which the sum is calculated.
- `key`: `Callable | None` = `None` — A function that extracts a comparison key from each variable value.
- `default`: `T | None` = `None` — The value returned when the iterable is empty.
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, Sum]` — A Sum object that can be evaluated to find the sum of values.

**Implementation Details:**
- Key calls: `Sum`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (35 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 35)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:63 (test_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:65 (test_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:71 (test_aggregate_distinct)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:92 (test_grouping_already_grouped_by_object_attribute)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:103 (test_distinct_sum)` (+30 more)

### `average`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L775-L801`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L775-L801) (27 LOC)

```python
def average(variable: Union[Selectable[T], Any], key: Callable | None=None, default: T | None=None, distinct: bool=False) -> Union[T, Average]
```

**Explanation:** Aggregation factory constructing an `Average` node over `variable` with optional `key`, `default`, and `distinct` flags. Supports dual execution: row-wise arithmetic averaging under native EQL evaluation, or closed-form first-moment calculation via `ProbabilisticModel.moment` when evaluated bare against `ProbabilisticBackend`.

**Contract (Docstring):** Computes the average of values produced by the given variable.

Evaluated bare (`average(x.A).first(backend=...)`, with no enclosing
`set_of`/`grouped_by`) against a
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend`, this resolves
in closed form via `ProbabilisticModel.moment` instead of sampling and averaging
rows -- the same declarative call reads correctly under either backend.

**Parameters:**
- `variable`: `Union[Selectable[T], Any]` — The variable for which the average is calculated.
- `key`: `Callable | None` = `None` — A function that extracts a comparison key from each variable value.
- `default`: `T | None` = `None` — The value returned when the iterable is empty.
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, Average]` — An Average object that can be evaluated to find the average of values.

**Implementation Details:**
- Key calls: `Average`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (41 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 41)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:73 (test_aggregate_distinct)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:110 (test_average)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:112 (test_average)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:318 (test_non_count_aggregation_of_variable_in_grouped_by_variables)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:453 (test_average_with_condition)` (+36 more)

### `count`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L804-L812`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L804-L812) (9 LOC)

```python
def count(variable: Selectable[T], distinct: bool=False) -> Union[T, Count[T]]
```

**Explanation:** Aggregation factory returning `Count(_child_=variable, _distinct_=distinct)` to count non-null bound values of `variable` (optionally deduplicated). Actively used in `experiments` benchmarking, execution telemetry, and shelf-generation schema aggregations.

**Contract (Docstring):** Count the number of values produced by the given variable.

**Parameters:**
- `variable`: `Selectable[T]` — The variable for which the count is calculated.
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, Count[T]]` — A Count object that can be evaluated to count the number of values.

**Implementation Details:**
- Key calls: `Count`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 2, dynamic: 0, tests: 32)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:191 (_workload_aggregation)`, `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:38 (RelationalCircuitExperimentShelfLayerAggregations.total_count)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:61 (RelationalCircuitExperimentShelfAggregations.layer_count)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:132 (Probability._evaluate_natively_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:134 (Probability._evaluate_natively_)`
- Test references: `test/krrood_test/dataset/example_classes.py:973 (SceneObjectAggregationBase.total_count)`, `test/krrood_test/dataset/example_classes.py:998 (SceneWithExchangeablePartsAggregations.room_count)`, `test/krrood_test/dataset/example_classes.py:1038 (SceneFloorAggregations.room_count)`, `test/krrood_test/dataset/example_classes.py:1053 (SceneBuildingAggregations.floor_count)`, `test/krrood_test/dataset/example_classes.py:1116 (PickingRobotAggregations.total_count)` (+27 more)

### `count_all`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L815-L822`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L815-L822) (8 LOC)

```python
def count_all(distinct: bool=False) -> Union[T, Count[T]]
```

**Explanation:** Aggregation factory returning `CountAll(_distinct_=distinct)` to count all result rows (or distinct rows) per group without targeting a specific child variable, analogous to SQL `COUNT(*)`.

**Contract (Docstring):** Count all results (by group).

**Parameters:**
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, Count[T]]` — A Count object that can be evaluated to count the number of values.

**Implementation Details:**
- Key calls: `CountAll`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 13)
- Cross-package callers: `experiments/src/experiments/querying.py:365 (_q_how_many_retries)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:290 (test_count_all_or_without_a_specific_child)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:351 (test_count_with_duplicates)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:638 (set_of_query_of_number_variable_with_repeated_values)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:662 (test_max_count_all)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:671 (test_reusing_set_of_query_by_selecting_the_count_from_the_selected_variables_as_key_for_max)` (+8 more)

### `count_range`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L825-L840`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L825-L840) (16 LOC)

```python
def count_range(variable: Selectable[T], distinct: bool=False) -> Union[T, CountRange[T]]
```

**Explanation:** Uncertainty-aware counting aggregation factory returning `CountRange(_child_=variable, _distinct_=distinct)`. Counts concrete non-`Ellipsis` values as the lower bound and treats `...` (`Ellipsis`) entries as uncertain items contributing to the upper bound, producing an `int` when certain or a closed `SimpleInterval` when uncertainty exists (used in `experiments` mutagenesis causal reasoning).

**Contract (Docstring):** Count values produced by the given variable and return a closed interval reflecting
uncertainty.

Concrete (non-`...`) values set the lower bound; `...` (Ellipsis) values are
added to the upper bound to represent items whose category is unknown.

**Parameters:**
- `variable`: `Selectable[T]` — The variable whose values are counted.
- `distinct`: `bool` = `False` — Whether to only consider distinct values.

**Returns:** `Union[T, CountRange[T]]` — A CountRange that evaluates to a SimpleInterval ``[concrete_count, concrete_count + ellipsis_count]``.

**Implementation Details:**
- Key calls: `CountRange`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:164 (MutagenesisMoleculeAggregations.atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:175 (MutagenesisMoleculeAggregations.chlorine_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:189 (MutagenesisMoleculeAggregations.branching_atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:202 (MutagenesisMoleculeAggregations.double_bond_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:215 (MutagenesisMoleculeAggregations.aromatic_bond_count)`
- Test references: `test/krrood_test/dataset/example_classes.py:949 (SceneObjectAggregationBase.chair_count)`, `test/krrood_test/dataset/example_classes.py:962 (SceneObjectAggregationBase.table_count)`, `test/krrood_test/dataset/example_classes.py:1108 (PickingRobotAggregations.success_count)`, `test/krrood_test/dataset/example_classes.py:1165 (StationedPickingRobotAggregations.success_count)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:764 (test_count_range)` (+2 more)

### `distinct`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L843-L858`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L843-L858) (16 LOC)

```python
def distinct(expression: T, *on: Any) -> T
```

**Explanation:** Indicate that the result of the expression should be distinct.

**Parameters:**
- `expression`: `T`
- `*on`: `Any`

**Returns:** `T`

**Implementation Details:**
- Key calls: `expression.distinct`, `entity(expression).distinct`, `entity`, `UnsupportedExpressionTypeForDistinct`, `type`
- Raises: `UnsupportedExpressionTypeForDistinct`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:689 (max)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:748 (min)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:771 (sum)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:800 (average)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:812 (count)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:822 (count_all)` (+1 more)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:102 (test_distinct_sum)`, `test/krrood_test/test_eql/test_core/test_queries.py:1305 (test_distinct_on_query_descriptor)`, `test/krrood_test/test_eql/test_core/test_queries.py:1315 (test_distinct_on_quantifier)`, `test/krrood_test/test_eql/test_core/test_queries.py:1325 (test_distinct_on_selectable)`, `test/krrood_test/test_eql/test_core/test_queries.py:1336 (test_unsupported_distinct)` (+1 more)

### `get_false_statements`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L861-L873`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L861-L873) (13 LOC)

```python
def get_false_statements(statement: SymbolicExpression, *, state: TermReader | None=None) -> list[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `SymbolicExpression` — The condition whose statements are checked.
- `state`: `TermReader | None` = `None` — What the evaluation reads ground terms with; their live values when omitted.

**Returns:** `list[SymbolicExpression]` — `krrood.entity_query_language.evaluation.ConditionEvaluation.false_statements` of *statement*.

**Implementation Details:**
- Key calls: `ConditionEvaluation.from_condition`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:31 (test_a_statement_on_its_own_is_a_statement_of_itself)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:83 (test_a_false_first_conjunct_of_nested_conjunctions_is_a_false_statement)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:92 (test_a_negation_that_does_not_hold_is_a_false_statement)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:107 (test_what_a_holding_negation_negates_is_not_a_false_statement)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:131 (test_nothing_inside_a_negation_is_a_statement)` (+4 more)

### `get_true_statements`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L876-L888`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L876-L888) (13 LOC)

```python
def get_true_statements(statement: SymbolicExpression, *, state: TermReader | None=None) -> list[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `SymbolicExpression` — The condition whose statements are checked.
- `state`: `TermReader | None` = `None` — What the evaluation reads ground terms with; their live values when omitted.

**Returns:** `list[SymbolicExpression]` — `krrood.entity_query_language.evaluation.ConditionEvaluation.true_statements` of *statement*.

**Implementation Details:**
- Key calls: `ConditionEvaluation.from_condition`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:39 (test_attributes_a_statement_takes_are_not_statements_of_it)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:47 (test_calculated_operands_of_a_statement_are_not_statements_of_it)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:58 (test_comparisons_a_statement_takes_as_values_are_not_statements_of_it)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:69 (test_statements_of_nested_conjunctions_are_the_conjuncts)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:117 (test_what_a_negation_negates_is_not_a_true_statement)` (+4 more)

### `evaluate_condition`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L891-L903`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L891-L903) (13 LOC)

```python
def evaluate_condition(condition: ConditionType, *, state: TermReader | None=None) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `ConditionType` — The condition to evaluate, which may name variables.
- `state`: `TermReader | None` = `None` — What the evaluation reads ground terms with; their live values when omitted.

**Returns:** `bool` — Whether *condition* holds for some binding of its variables, stopping at the first one.

**Implementation Details:**
- Key calls: `any`, `condition.evaluate`, `type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:297 (test_whether_a_condition_holds_is_decided_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:296 (test_whether_a_condition_holds_is_decided_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:263 (test_reading_truth_does_not_multiply_with_the_operators_filtering_on_it)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:152 (test_ground_action_whose_precondition_holds_is_applicable)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:160 (test_ground_action_whose_precondition_fails_is_not_applicable)`

### `type_`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1184-L1191`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1184-L1191) (8 LOC)

```python
@symbolic_function
def type_(obj: Any) -> type
```

**Explanation:** Symbolic-friendly wrapper around Python's builtin `type(obj)` decorated as a symbolic function in `factories.py`. Allows queries and cross-package rules to inspect the runtime class of a bound symbolic variable cleanly within EQL conditions.

**Contract (Docstring):** Determines the type of the given object.

**Parameters:**
- `obj`: `Any` — The object whose type is to be determined.

**Returns:** `type` — The type of the given object.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:127 (goal_surface_of_object)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:161 (variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:160 (variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:184 (deduced_variable)`

### `distribution_of`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1197-L1219`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1197-L1219) (23 LOC)

```python
def distribution_of(match: Match, *, marginalize_for: tuple[Attribute, ...]=()) -> Distribution
```

**Explanation:** Request the distribution a match's conditions describe (see
`krrood.parametrization.probabilistic_queries.Distribution`), e.g.
`distribution_of(a(Pick)(arm=0.3, outcome=...))`. It never resolves to rows:
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend` answers
it with the resolved probabilistic model.

**Parameters:**
- `match`: `Match` — The match whose conditions describe the distribution.
- `marginalize_for`: `tuple[Attribute, ...]` = `()` — Optionally, a subset of the match's free variables to narrow the result to (further marginalization), e.g. ``distribution_of(match, marginalize_for=(match.outcome,))``. Without it, every one of the match's free variables is kept.

**Returns:** `Distribution` — Distribution descriptor.

**Implementation Details:**
- Key calls: `Distribution`, `_require_probabilistic_libraries`
- Raises: `ProbabilisticLibrariesNotInstalled` (If a library probabilistic queries need is not installed.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_eql/test_probabilistic_queries/test_distribution.py:26 (test_distribution_conditions_and_truncates)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_distribution.py:49 (test_distribution_narrowed_to_selected_variables)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_distribution.py:61 (test_distribution_no_conditions_or_where_is_the_full_joint)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_native_evaluation_rejected.py:26 (test_distribution_of_native_evaluation_rejected)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_uniform_prior.py:84 (test_equally_large_regions_are_equally_likely)` (+4 more)

### `probability_of`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1222-L1241`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1222-L1241) (20 LOC)

```python
def probability_of(condition: ConditionType, evidence: ConditionType | None=None) -> Probability
```

**Explanation:** Request the probability of a condition, optionally given evidence (see
`krrood.parametrization.probabilistic_queries.Probability`), e.g.
`probability_of(x.A > 5, x.B < 2)`. For the expectation of an attribute, use
`average` instead.

**Parameters:**
- `condition`: `ConditionType` — The condition to compute the probability of.
- `evidence`: `ConditionType | None` = `None` — The condition to condition the probability on, or `None` for the unconditional probability.

**Returns:** `Probability` — Probability descriptor.

**Implementation Details:**
- Key calls: `Probability`, `_require_probabilistic_libraries`
- Raises: `ProbabilisticLibrariesNotInstalled` (If a library probabilistic queries need is not installed.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (25 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 25)
- Test references: `test/krrood_test/test_eql/test_import_boundary/test_probabilistic_libraries_not_required.py:57 (test_building_a_probabilistic_query_without_libraries_raises_with_a_correction)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_bug_fixes.py:75 (test_multi_hop_attribute_resolves_to_root_class)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_bug_fixes.py:104 (test_probability_of_bool_condition_verbalizes_but_does_not_evaluate)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_bug_fixes.py:110 (test_probability_of_bool_condition_verbalizes_but_does_not_evaluate)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_bug_fixes.py:120 (test_relational_circuit_registry_rejects_non_match_parameters)` (+20 more)

### `_require_probabilistic_libraries`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1244-L1251`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1244-L1251) (8 LOC)

```python
def _require_probabilistic_libraries() -> None
```

**Explanation:** Raise `ProbabilisticLibrariesNotInstalled` unless every library probabilistic
queries need is installed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ProbabilisticLibrariesNotInstalled`, `ProbabilisticLibrary.missing`
- Raises: `ProbabilisticLibrariesNotInstalled`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1216 (distribution_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1238 (probability_of)`

## Classes

### Class `NodeId`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L907-L928`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L907-L928) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The stable identity of an EQL node, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `SymbolicExpression` | *(required)* | The node whose identity is read. |

#### `NodeId.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L917-L918`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L917-L918) (2 LOC)

```python
def __call__(self) -> UUID
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `UUID` — Returns `self.node._id_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NodeId._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L921-L928`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L921-L928) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `NodeDescendants`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L935-L956`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L935-L956) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The descendants of an EQL node, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `SymbolicExpression` | *(required)* | The node whose descendants are read. |

#### `NodeDescendants.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L945-L946`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L945-L946) (2 LOC)

```python
def __call__(self) -> Iterable[SymbolicExpression]
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `Iterable[SymbolicExpression]` — Returns `self.node._descendants_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NodeDescendants._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L949-L956`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L949-L956) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `NodeType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L963-L984`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L963-L984) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The selectable type of an EQL node, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Selectable` | *(required)* | The node whose type is read. |

#### `NodeType.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L973-L974`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L973-L974) (2 LOC)

```python
def __call__(self) -> type | None
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `type | None` — Returns `getattr(self.node, '_type_', None)`.

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NodeType._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L977-L984`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L977-L984) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `NodeChildren`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L991-L1012`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L991-L1012) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The children of an EQL node, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `CanBehaveLikeAVariable` | *(required)* | The node whose children are read. |

#### `NodeChildren.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1001-L1002`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1001-L1002) (2 LOC)

```python
def __call__(self) -> Iterable[SymbolicExpression]
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `Iterable[SymbolicExpression]` — Returns `self.node._children_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NodeChildren._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1005-L1012`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1005-L1012) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `AttributeOwnerClass`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1019-L1040`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1019-L1040) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The class that owns an attribute, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Attribute` | *(required)* | The attribute whose owner class is read. |

#### `AttributeOwnerClass.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1029-L1030`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1029-L1030) (2 LOC)

```python
def __call__(self) -> type
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `type` — Returns `self.node._owner_class_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `AttributeOwnerClass._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1033-L1040`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1033-L1040) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `NodeParents`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1047-L1068`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1047-L1068) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The parents of an EQL node, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `SymbolicExpression` | *(required)* | The node whose parents are read. |

#### `NodeParents.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1057-L1058`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1057-L1058) (2 LOC)

```python
def __call__(self) -> Iterable[SymbolicExpression]
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `Iterable[SymbolicExpression]` — Returns `self.node._parents_`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `NodeParents._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1061-L1068`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1061-L1068) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `IsSubclass`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1075-L1116`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1075-L1116) | **Bases:** `Predicate` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

Whether one class is a subclass of another class (or tuple of classes).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subclass` | `Type` | *(required)* | The candidate subclass. |
| `parent_or_parents` | `Type \| tuple[Type, ...]` | *(required)* | The class or tuple of classes checked against. |

#### `IsSubclass.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1090-L1091`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1090-L1091) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `issubclass(self.subclass, self.parent_or_parents)`.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsSubclass._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1094-L1116`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1094-L1116) (23 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** the name-based reading lacks the article and preposition (*"subclass holds for …"*).

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — the clause *"<subclass> is a subclass of <parent>"* — a custom fragment because

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `IsClass`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1123-L1149`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1123-L1149) | **Bases:** `Predicate` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

Whether an object is a class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object` | `Any` | *(required)* | The object checked. |

#### `IsClass.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1133-L1134`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1133-L1134) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `isclass(self.object)`.

**Implementation Details:**
- Key calls: `isclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsClass._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1137-L1149`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1137-L1149) (13 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** reading drops the complement's article (*"… is class"*).

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — the clause *"<object> is a class"* — a custom fragment because the name-based

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `RuntimeType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1156-L1177`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1156-L1177) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 2 test

The runtime class of an object, as a value operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object` | `Any` | *(required)* | The object whose runtime class is read. |

#### `RuntimeType.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1166-L1167`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1166-L1167) (2 LOC)

```python
def __call__(self) -> type
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `type` — Returns `self.object.__class__`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `RuntimeType._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1170-L1177`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/factories.py#L1170-L1177) (8 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`, `fields.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
