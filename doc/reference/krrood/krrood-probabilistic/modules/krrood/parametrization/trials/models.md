[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.models`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py) (234 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (7 active, 2 test-only, 0 unreferenced)

## Overview

Implements `TrialModel[TrialTypeVar]`, which fits a joint `RelationalProbabilisticCircuit` (defaulting to a `JointProbabilityTree` with `minimum_samples_per_leaf=20`) over recorded trials, enforces temporal `DomainCausalKnowledge` tiers (starting state -> parameters -> measurements -> outcome), learns a `LearnedCausalStructure` via `RelationalCausalStructureLearner`, builds `DictRegistry`/`CausalCircuitRegistry`/`ProbabilisticBackend` instances, and fits a `RowKernelMixture` proposal distribution around successful trials (`registry_near_successes`).

> **Module docstring:** The probabilistic models learned from trials, which the queries of the entity query
language ask what made the trials succeed and where to try next.

## Contents

- **Classes:** [`TrialModel`](#class-trialmodel) (9 methods)

## Classes

### Class `TrialModel`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L57-L234`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L57-L234) | **Bases:** `Generic[TrialTypeVar]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A joint model of the parameters, measurements and outcomes of trials, with the
causal structure learned from them, for queries of what made them succeed.

A subclass binds the type of the trials. No learned edge points back in time from
the outcome to the measurements or from these to the parameters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `trials` | `list[TrialTypeVar]` | *(required)* | The trials learned from. |
| `learning_method` | `LearningMethod` | `field(default_factory=lambda: JointProbabilityTree(minimum_samples_per_leaf=20))` | What the joint model is fitted with; leaves of at least 20 trials keep a success probability from resting on a handful of trials. |
| `structure_learner` | `CausalStructureLearner` | `field(default_factory=PeterClarkStructureLearner)` | What learns the causal structure, keeping an edge only where its independence test rejects independence at its significance level. |

#### `TrialModel.trial_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L88-L92`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L88-L92) (5 LOC)

```python
@cached_property
def trial_type(self) -> type[TrialTypeVar]
```

**Explanation:** The type of the trials, as the subclass binds it.

**Returns:** `type[TrialTypeVar]` — Returns `self.get_type_of_generic_parameter(parameter=TrialTypeVar)`.

**Implementation Details:**
- Key calls: `self.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:100 (TrialModel.circuit)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:109 (TrialModel.registry)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:119 (TrialModel.causal_registry)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:136 (TrialModel.causal_registry)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:150 (TrialModel.domain_knowledge)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:189 (TrialModel.classes_of_the_trials)` (+2 more)

#### `TrialModel.circuit`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L95-L101`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L95-L101) (7 LOC)

```python
@cached_property
def circuit(self) -> RelationalProbabilisticCircuit
```

**Explanation:** The joint model of every feature of the trials.

**Returns:** `RelationalProbabilisticCircuit` — Returns `RelationalProbabilisticCircuit(self.trial_type, learning_method=self.learning_method).fit(self.trials)`.

**Implementation Details:**
- Key calls: `RelationalProbabilisticCircuit(self.trial_type, learning_method=self.learning_method).fit`, `RelationalProbabilisticCircuit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 57, tests: 36)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:109 (TrialModel.registry)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:118 (TrialModel.causal_registry)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:153 (TrialModel.domain_knowledge)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:180 (TrialModel.causal_structure)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:192 (TrialModel.classes_of_the_trials)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:110 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:122 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:94 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_methods.py:71 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)`, `test/experiments_test/circuit_learning_test/test_methods.py:77 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)` (+31 more)

#### `TrialModel.registry`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L104-L110`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L104-L110) (7 LOC)

```python
@cached_property
def registry(self) -> DictRegistry
```

**Explanation:** Answers queries of the probabilities of features of the trials.

**Returns:** `DictRegistry` — Returns `DictRegistry(models={self.trial_type: self.circuit.class_probabilistic_circuit})`.

**Implementation Details:**
- Key calls: `DictRegistry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:115 (StoredObjectRow.dao_class_of_table)`, `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:79 (OrmaticInterfaceChain.module_names)`, `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:108 (OrmaticInterfaceChain.data_access_objects)`
- Test references: `test/krrood_test/test_ormatic/test_interface_scope.py:47 (test_interface_building_on_nothing_reuses_no_table_of_a_loaded_interface)`, `test/krrood_test/test_ormatic/test_ordered_collections.py:77 (test_every_association_relationship_reads_rows_in_order_of_their_positions)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:515 (test_the_probability_of_success_is_the_fraction_of_trials_that_succeeded)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:532 (test_steep_throws_succeed_more_often_than_flat_ones)`

#### `TrialModel.causal_registry`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L113-L143`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L113-L143) (31 LOC)

```python
@cached_property
def causal_registry(self) -> CausalCircuitRegistry
```

**Explanation:** Cached property that builds a `CausalCircuitRegistry` wrapping `self.circuit.class_probabilistic_circuit` for causal queries over trials. Identifies all variables prefixed by `parameters.` or `measurements.` as candidate causes and the `succeeded` variable as the sole effect, constructs a `MarginalDeterminismTreeNode.from_variable_order(causes)`, and compiles a verified `CausalCircuit.from_probabilistic_circuit` mapped to `self.trial_type`.

**Contract (Docstring):** Answers causal queries of the trials, with every parameter and measurement as a
cause that can be searched.

**Returns:** `CausalCircuitRegistry`

**Implementation Details:**
- Key calls: `CausalCircuitRegistry`, `CausalCircuit.from_probabilistic_circuit`, `MarginalDeterminismTreeNode.from_variable_order`, `circuit_variable.name.startswith`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:206 (TrialModel.causal_backend)`

#### `TrialModel.domain_knowledge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L145-L170`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L145-L170) (26 LOC)

```python
def domain_knowledge(self) -> DomainCausalKnowledge
```

**Explanation:** Constructs a four-tier temporal `DomainCausalKnowledge` specification from the fitted circuit's variable names so causal structure learning forbids edges pointing backward in time. Orders tiers chronologically as: (1) `starting_state_id`, (2) `parameters.*`, (3) `measurements.*`, and (4) `succeeded`.

**Returns:** `DomainCausalKnowledge` — The order in time of the features: the starting state, then the parameters, the measurements and last the outcome.

**Implementation Details:**
- Key calls: `DomainCausalKnowledge`, `name.startswith`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:180 (TrialModel.causal_structure)`

#### `TrialModel.causal_structure`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L173-L180`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L173-L180) (8 LOC)

```python
@cached_property
def causal_structure(self) -> LearnedCausalStructure
```

**Explanation:** The causal structure of the features of the trials.

**Returns:** `LearnedCausalStructure` — Returns `RelationalCausalStructureLearner(ClassDiagram(classes=self.classes_of_the_trials()), self.structure_learner).learn(self.circuit, self.trials, self.domain_knowledge())`.

**Implementation Details:**
- Key calls: `RelationalCausalStructureLearner(ClassDiagram(classes=self.classes_of_the_trials()), self.structure_learner).learn`, `RelationalCausalStructureLearner`, `ClassDiagram`, `self.classes_of_the_trials`, `self.domain_knowledge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:207 (TrialModel.causal_backend)`

#### `TrialModel.classes_of_the_trials`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L182-L196`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L182-L196) (15 LOC)

```python
def classes_of_the_trials(self) -> list[type]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type]` — The type of the trials and every class a feature of them belongs to.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:178 (TrialModel.causal_structure)`

#### `TrialModel.causal_backend`

- **Kind:** `cached_property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L199-L208`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L199-L208) (10 LOC)

```python
@cached_property
def causal_backend(self) -> ProbabilisticBackend
```

**Explanation:** Answers causal queries of the trials, adjusting by the learned structure; a
query that marks no cause ranks only the features the structure joins to the
effect.

**Returns:** `ProbabilisticBackend` — Returns `ProbabilisticBackend(model_registry=self.causal_registry, causal_structures={self.trial_type: self.causal_structure})`.

**Implementation Details:**
- Key calls: `ProbabilisticBackend`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:567 (test_only_the_features_joined_to_success_are_its_causes)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:581 (test_the_measurement_that_decides_success_is_its_strongest_cause)`

#### `TrialModel.registry_near_successes`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L210-L234`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py#L210-L234) (25 LOC)

```python
def registry_near_successes(self, *, learning_method: LearningMethod | None=None) -> DictRegistry
```

**Explanation:** Fits a generative proposal distribution (`RowKernelMixture` by default, or a caller-provided `learning_method`) exclusively to the `parameters` of trials where `trial.succeeded` is true, using variable domains inferred across all recorded trials so feature bounds remain consistent. Raises `NoSuccessfulTrials` if no trial succeeded, resolves the bound `ParametersTypeVar` class, and returns a `DictRegistry` mapping that parameter type to the fitted model for subsequent adaptive trial draws. Currently exercised in tests (`TEST_ONLY`).

**Parameters:**
- `learning_method`: `LearningMethod | None` = `None` — What the parameters of the successful trials are fitted with; by default a kernel on each, as wide as the parameters of all trials vary.

**Returns:** `DictRegistry` — Draws the parameters of the next trials near those that succeeded.

**Implementation Details:**
- Key calls: `DictRegistry`, `self.trial_type.get_type_of_generic_parameter`, `(learning_method or RowKernelMixture()).fit`, `RowKernelMixture`, `extractor.create_dataframe`, `infer_variables_from_dataframe`, `FeatureExtractor.from_instances`, `NoSuccessfulTrials`, `len`
- Raises: `NoSuccessfulTrials` (If no trial succeeded.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:608 (test_the_next_campaign_drawn_near_the_successes_succeeds_more_often)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:630 (test_drawing_near_the_successes_of_trials_that_all_failed_is_refused)`
