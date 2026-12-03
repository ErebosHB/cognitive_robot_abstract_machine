[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-probabilistic` — Probabilistic Entity Query Parametrization, Causal Search & Behavioural Trials

## 1. Overview & Role in CRAM

`krrood-probabilistic` (`krrood.parametrization`) bridges KRROOD's declarative **Entity Query Language (`krrood-eql`)** and relational object schemas (`krrood-ormatic`) with tractable **probabilistic circuits and causal models (`krrood-probabilistic-models`)** over **`krrood-random-events`**. Instead of hand-coding sampling loops, feature tables, or conditioning vectors for each robotics task, developers write standard EQL `Match` queries (`a(Action)(...)`), `distribution_of(...)`, `probability_of(...)`, `average(...)`, or causal `causes_effect(...)` queries, and `krrood-probabilistic` compiles them into random variables, conditioning assignments, truncation `Event`s, and backdoor-adjusted interventional queries.

Beyond query execution, `krrood-probabilistic` provides two tightly integrated pillars:
1. **Relational Feature Extraction & Aggregation (`feature_extraction/`)**: Walks ORMatic-mapped Python object graphs breadth-first to extract scalar fields, unique-part sub-objects, and `Role`-based `AggregationStatistic` summaries over collection fields into JPT/circuit-ready `pandas.DataFrame` tables.
2. **Closed-Loop Behavioural Trial Learning (`trials/`)**: Runs parallel worker-process trial campaigns (`TrialCampaign`, `StartingStateRecipe`) backed by ORMatic/SQLAlchemy persistence (`DatabaseTrialStore`), fits joint `RelationalProbabilisticCircuit` and temporally constrained `LearnedCausalStructure` models (`TrialModel`), and proposes success-focused parameter distributions (`RowKernelMixture`) or optimal action defaults (`ParameterSpace.adopted_values`).

`krrood-probabilistic` has **0 unreferenced callables** and is actively integrated cross-package across `coraplex` (action parameter sampling), `semantic_digital_twin` (object-relative grasp sampling and trials), `krrood-probabilistic-models` (relational grounding and causal structure learning), and `experiments` (mutagenesis causal reasoning, confidence-aware EQL, shelf generation, SAGE-10k, ORMatic reliability).

Dependencies: `krrood-core`, `krrood-eql`, `krrood-ormatic`, `krrood-symbolic-math`, `krrood-probabilistic-models`, `krrood-random-events`, `krrood_compute_resources`, `numpy`, `pandas`, `sqlalchemy`.

## 2. Architecture & Subsystems

`krrood-probabilistic` comprises **19 substantive modules** (24 files total, **5,843 LOC**, **75 classes**, **227 callables**) organized into five cohesive subsystems:

1. **Query Parametrization & Random-Event Translation (`parameterizer.py`, `random_events_translator.py`, `exceptions.py`, ~2,037 LOC)**:
   - `WhereExpressionToRandomEventTranslator` (`random_events_translator.py`) compiles propositional EQL `where` ASTs (`AND`, `OR`, `Not`, `CausesEffect`, `Literal`, and literal `Comparator` leaves `==`, `!=`, `<`, `<=`, `>`, `>=`) into normalized `krrood.random_events.product_algebra.Event` objects, rejecting first-order quantifiers (`WhereExpressionIsFirstOrder`) and non-literal comparisons (`WhereExpressionHasNoRandomEventRepresentation`).
   - `ModelQueryParameters` (`parameterizer.py`) and its three specializations—`UnderspecifiedParameters` (for `Match` / `distribution_of`), `SelectedAttributesParameters` (for closed-form `average`), and `ConditionParameters` (for `probability_of`)—extract random variables, literal conditioning dicts, `where`-clause and symbolic-variable truncation events, and `Cause`/`Confounder`/`CausesEffect` markers.
   - Handles bidirectional NumPy-to-EQL encoding via `SampleColumn`, `DomainObjectFeature`, `bindings_from_model_samples`, and `model_sample_from_bindings` (catching float64 hash collisions > 2^53 via `DomainElementsIndistinguishableInSamples`), plus shared three-stage conditioning/truncation (`resolve_conditioned_and_truncated_model`).
   - `exceptions.py` centralizes 15 `DataclassException` subclasses covering translation, parametrization, encoding, registry, and causal-query preconditions.
2. **Model Registries, Probabilistic Queries & Execution Backend (`model_registries.py`, `probabilistic_backend.py`, `probabilistic_queries.py`, `probabilistic_query_rules.py`, ~1,494 LOC)**:
   - `ModelRegistry` (`model_registries.py`) decouples queries from model sources through five implementations: `FullyFactorizedRegistry`, `UniformPriorRegistry` (via `uniform_measure_of_event`), `DictRegistry`, `RelationalCircuitRegistry` (grounding `RelationalProbabilisticCircuit`s and optionally trimming/verifying them into `CausalCircuit`s), and `CausalCircuitRegistry`.
   - `ProbabilisticQuery` (`probabilistic_queries.py`) implements EQL's `Distribution` (`distribution_of`) and `Probability` (`probability_of`, supporting both closed-form model resolution and empirical counting via `_evaluate_natively_`), while `probabilistic_query_rules.py` registers `DistributionRule` and `ProbabilityRule` into EQL's English verbalization grammar.
   - `ProbabilisticBackend(GenerativeBackend)` (`probabilistic_backend.py`) dispatches `ProbabilisticQuery` and bare `average(...)` queries analytically, answers `Match` queries by sampling from the resolved model ranked by descending `log_likelihood` followed by native predicate filtering (`_evaluate`), and exposes `compute_log_likelihood`.
3. **Causal Relations & Interventional Search (`causal_relation.py`, `causal_search.py`, and causal methods on `ProbabilisticBackend`, ~434 LOC + backend)**:
   - `CausalRelation(ClassRelation)` and `CausalRelationsOfClass` (`causal_relation.py`) persist directed/undirected/partially-directed `EdgeMark` causal edges between `AttributeEndpoint` and `StatisticEndpoint` variables inside KRROOD's `ClassDiagram` (with optional per-collection `scope`), converting to `EdgeMarkedGraph` / `CausalGraph`.
   - `causal_search.py` defines result containers (`CauseEffectVariables`, `ScoredIntervention`, `CandidateAdjustment`, `AdjustmentCandidates`, `RegionRange`, `InterventionalRange`).
   - `ProbabilisticBackend` runs Pearl backdoor adjustment (`choose_adjustment_sets`, `adjustment_candidates`, `possible_causes`, `_resolve_primary_intervention`, `rank_causes`) and Maathuis–Kalisch–Bühlmann (IDA) partial-identification bounds (`interventional_range`, `_range_of`) over `CausalCircuit`s and registered `LearnedCausalStructure` graphs.
4. **Relational Feature Extraction (`feature_extraction/{aggregations,feature_extractor,exceptions}.py`, ~806 LOC)**:
   - `AggregationStatistic(Role)` and `@aggregation_statistic(variable(Owner).field)` (`aggregations.py`, backed by `_AggregationStatisticDescriptor`) let domain packages declare summary statistics over collection fields without mutating domain classes; `get_aggregation_class` resolves subclasses along the MRO and `compute_aggregation_statistics` evaluates latent aggregation variables during relational circuit grounding.
   - `FeatureExtractor` and `ExtractedFeatures` (`feature_extractor.py`) traverse an example object's ORMatic `DataAccessObject` schema breadth-first to build EQL `MappedVariable` features (`from_instances`), extract rows (`apply_mapping`), assemble `pandas.DataFrame` tables (`create_dataframe`), and verify JPT-compatible types (`preprocess_dataframe`).
   - `feature_extraction/exceptions.py` defines 5 structured `DataclassException` types.
5. **Behavioural Trial Learning (`trials/{records,parameter_spaces,starting_states,campaigns,database,models,exceptions}.py`, ~1,078 LOC)**:
   - Data & space schema: `TrialParameters`, `TrialMeasurements`, `Trial[P, M]`, `InformedField`, `AdoptedValue` (`records.py`), and `ParameterSpace` / `DrawnParameters` / `GivenParameters` (`parameter_spaces.py`).
   - Execution & persistence: `StartingStateRecipe` (`starting_states.py`) and `TrialCampaign` (`campaigns.py`) subclass `krrood_compute_resources.workers.ParallelJob` for memory-checked multi-process execution with pilot-variation checks (`OutcomeDidNotVaryInPilot`), persisting episodes via `DatabaseTrialStore` (`database.py`, SQLAlchemy + ORMatic).
   - Learning loop: `TrialModel[TrialTypeVar]` (`models.py`) fits a joint `RelationalProbabilisticCircuit` (`JointProbabilityTree`), enforces four-tier temporal `DomainCausalKnowledge` (`starting_state_id` -> `parameters.*` -> `measurements.*` -> `succeeded`), learns a `LearnedCausalStructure`, builds observational/causal backends, and fits `RowKernelMixture` proposals around successes (`registry_near_successes`).

```mermaid
flowchart TB
    subgraph EQLInputs["EQL Queries & Domain Objects"]
        Q["Match / distribution_of / probability_of / average / causes_effect"]
        DOM["Domain Objects + ORMatic DAOs + AggregationStatistic Roles"]
    end

    subgraph FeatureLayer["Relational Feature Extraction (feature_extraction/)"]
        AGG["@aggregation_statistic & compute_aggregation_statistics"]
        FE["FeatureExtractor (from_instances -> create_dataframe -> preprocess_dataframe)"]
        DOM --> AGG --> FE
    end

    subgraph ParamLayer["Parametrization & Translation"]
        TR["WhereExpressionToRandomEventTranslator -> Event"]
        PAR["ModelQueryParameters: Underspecified / SelectedAttributes / Condition"]
        Q --> TR --> PAR
    end

    subgraph RegistryLayer["Model Registries & Causal Graphs"]
        REG["ModelRegistry: Dict / UniformPrior / FullyFactorized / RelationalCircuit / CausalCircuit"]
        CR["CausalRelation & CausalRelationsOfClass (ClassDiagram)"]
        FE -. "trains RelationalProbabilisticCircuit" .-> REG
        CR -. "LearnedCausalStructure" .-> PB
    end

    subgraph Execution["Probabilistic & Causal Execution"]
        PQ["Distribution._resolve_ / Probability._resolve_ / _evaluate_natively_"]
        PB["ProbabilisticBackend: evaluate / sample_bindings / rank_causes / interventional_range"]
        PAR --> PQ
        PAR --> PB
        REG --> PQ
        REG --> PB
    end

    subgraph Trials["Behavioural Trial Learning (trials/)"]
        SS["StartingStateRecipe & ParameterSpace"]
        TC["TrialCampaign (ParallelJob) -> DatabaseTrialStore"]
        TM["TrialModel (circuit, domain_knowledge, causal_backend, registry_near_successes)"]
        SS --> TC --> TM
        TM -- "DictRegistry / CausalCircuitRegistry" --> REG
        TM -- "next-round DrawnParameters" --> SS
    end
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **227 total callables** across 19 substantive modules:
- **8** `ACTIVE_CROSS_PACKAGE`
- **132** `ACTIVE_INTRA_PACKAGE`
- **67** `ACTIVE_POLYMORPHIC_OVERRIDE` (exception `error_message`/`suggest_correction`, `ModelRegistry.get_model`, `ProbabilisticQuery._resolve_`, verbalization rules, `ParallelJob`/`TrialStore` hooks)
- **8** `ACTIVE_FRAMEWORK_HOOK`
- **12** `TEST_ONLY`
- **0** `UNREFERENCED` and **0** `FRAMEWORK_HOOK_INACTIVE_CLASS`

### Live Cross-Package Execution Paths

1. **Robot Action Parameterization (`coraplex`)**:
   - `MoveToReachTrainingEnvironment.setup_backend` and `setup_backend_from_path` (`coraplex/training_environments/training_environment.py`) construct `UnderspecifiedParameters(statement=underspecified_action)`, look up action variables via `ModelQueryParameters.variable_of` (3 cross-package calls) and `UnderspecifiedParameters.variables` (4 cross-package calls), build or load a `ProbabilisticCircuit`, and expose a `ProbabilisticBackend(model_registry=DictRegistry(...))`.
2. **Object-Relative Grasp Sampling & Trials (`semantic_digital_twin`)**:
   - `semantic_digital_twin/grasping/object_relative_grasp.py` and `grasp_trials.py` combine EQL `Match` patterns (`ObjectRelativeGrasp.any_pattern`, `GraspResult.lifting_pattern`) with `ProbabilisticBackend`, `ModelRegistry`, and `UniformPriorRegistry` to draw candidate grasps constrained by object geometry (`IsGraspable` in `semantic_annotations/mixins.py`).
3. **Relational Probabilistic Circuits & Causal Discovery (`krrood-probabilistic-models`)**:
   - `RelationalProbabilisticCircuit` and `exchangeable_grounding.py` directly invoke `FeatureExtractor.from_instances`, `apply_mapping`, `create_dataframe`, `preprocess_dataframe`, and `compute_aggregation_statistics`.
   - `RelationalCausalStructureLearner` (`causal_structure/learning.py`) persists and reads learned edges via `CausalRelation` and `CausalRelationsOfClass`.
4. **Causal Reasoning & Confidence-Aware EQL Benchmarks (`experiments`)**:
   - `experiments/causal_reasoning/mutagenesis/{domain,causal_query,do_query}.py` and `shelf_generation_experiments/shelf_schema_aggregations.py` declare relational graph statistics with `@aggregation_statistic` (7 cross-package calls) and ground causal queries through `RelationalCircuitRegistry.get_model` (2 cross-package calls) and `UnderspecifiedParameters`.
   - `experiments/confidence_aware_eql/{data_generation,feature_pipeline}.py` drive `FeatureExtractor.from_instances`, `create_dataframe`, `preprocess_dataframe`, `UnderspecifiedParameters.variables`, and `ProbabilisticBackend.evaluate` (also used in `ormatic_experiments/reliability.py` and `sage_10k/demos.py`).

### Test-Only & Unreferenced Callables

- **Unreferenced (0)** — every single callable in `krrood-probabilistic` is exercised by either production code or tests.
- **Test-Only (12)** — concentrated in two recently built, test-verified capabilities awaiting broader production wiring:
  - **Causal & Log-Likelihood Backend Entry Points (3)**: `ProbabilisticBackend.compute_log_likelihood`, `ProbabilisticBackend.rank_causes`, and `ProbabilisticBackend.interventional_range`.
  - **Behavioural Trials Framework (`trials/`, 8)**: `StartingStateRecipe.reach_and_store`, `TrialCampaign.run`, `DatabaseTrialStore.stored_trials`, `TrialModel.causal_backend`, `TrialModel.registry_near_successes`, `ParameterSpace.adopted_values`, `ParameterSpace.conditions_within`, and `InformedField.current_default`.
  - **Direct Role Mapping Helper (1)**: `AggregationStatistic.apply_mapping`.

## 4. Key Classes & Abstractions

| Class / Function | Module | Role & Key Details |
|---|---|---|
| `ModelQueryParameters` / `UnderspecifiedParameters` / `SelectedAttributesParameters` / `ConditionParameters` | `parameterizer.py` | Compiles EQL `Match`, `average`, and `probability_of` statements into random variables, literal conditioning maps, truncation `Event`s, causal markers, and bidirectional sample-to-binding codecs. |
| `WhereExpressionToRandomEventTranslator` | `random_events_translator.py` | Compiles propositional EQL `where` ASTs (`AND`, `OR`, `Not`, `CausesEffect`, literal comparators) into normalized `Event` objects while rejecting first-order quantifiers. |
| `ModelRegistry` / `DictRegistry` / `UniformPriorRegistry` / `FullyFactorizedRegistry` / `RelationalCircuitRegistry` / `CausalCircuitRegistry` | `model_registries.py` | Strategy hierarchy resolving `ModelQueryParameters` into a `ProbabilisticModel` or support-deterministic `CausalCircuit`. |
| `ProbabilisticBackend` | `probabilistic_backend.py` | EQL `GenerativeBackend` answering `Match`, `Distribution`, `Probability`, analytical `average`, `compute_log_likelihood`, Pearl backdoor `rank_causes`, and IDA `interventional_range`. |
| `ProbabilisticQuery` / `Distribution` / `Probability` | `probabilistic_queries.py` | EQL query nodes for `distribution_of` and `probability_of` (closed-form under `ProbabilisticBackend`, plus native empirical frequency counting on `Probability`). |
| `CausalRelation` / `CausalRelationsOfClass` / `CausalEndpoint` | `causal_relation.py` | Stores class-diagram causal edges (`AttributeEndpoint`, `StatisticEndpoint`, `EdgeMark`, optional collection `scope`) alongside structural class relations. |
| `CauseEffectVariables` / `ScoredIntervention` / `AdjustmentCandidates` / `InterventionalRange` | `causal_search.py` | Structured dataclasses representing backdoor adjustment sets, ranked single-cause interventions, and partial-identification probability bounds. |
| `AggregationStatistic` / `aggregation_statistic` / `compute_aggregation_statistics` | `feature_extraction/aggregations.py` | `Role`-based decorator and evaluation framework for defining summary statistics over collection fields without altering domain classes. |
| `FeatureExtractor` / `ExtractedFeatures` | `feature_extraction/feature_extractor.py` | BFS ORMatic DAO schema walker extracting scalar, unique-part, and aggregation features into validated `pandas.DataFrame`s. |
| `Trial` / `ParameterSpace` / `StartingStateRecipe` / `TrialCampaign` / `DatabaseTrialStore` / `TrialModel` | `trials/*` | End-to-end parallel trial execution, ORMatic SQL persistence, temporal causal discovery, and `RowKernelMixture` success-focused parameter proposal loop. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **24 Python files** and **227 functions/methods** (215 active, 12 test-only, 0 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.parametrization` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/__init__.py) | 0 | 0 | 0 | 0 | 0 | The probabilistic part of krrood: parametrizing entity queries as random events and |
| `krrood.parametrization._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.parametrization.causal_relation`](modules/krrood/parametrization/causal_relation.md) | [`causal_relation.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py) | 5 | 9 | 9 | 0 | 0 | Defines class-diagram-level causal relations (`CausalRelation`, a self-loop subclass of `ClassRelation`) connecting `CausalEndp... |
| [`krrood.parametrization.causal_search`](modules/krrood/parametrization/causal_search.md) | [`causal_search.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/causal_search.py) | 6 | 1 | 1 | 0 | 0 | Provides immutable-style result and coordination dataclasses for interventional causal search in `ProbabilisticBackend`: `Cause... |
| [`krrood.parametrization.exceptions`](modules/krrood/parametrization/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py) | 15 | 30 | 30 | 0 | 0 | Centralizes 15 `DataclassException` subclasses (`InputError` and `ProbabilisticModelException` derivatives) covering random-eve... |
| `krrood.parametrization.feature_extraction` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.parametrization.feature_extraction.aggregations`](modules/krrood/parametrization/feature_extraction/aggregations.md) | [`aggregations.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py) | 2 | 12 | 11 | 1 | 0 | Implements the `Role`-based `AggregationStatistic` framework for declaring summary statistics over collection-valued (exchangea... |
| [`krrood.parametrization.feature_extraction.exceptions`](modules/krrood/parametrization/feature_extraction/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/exceptions.py) | 5 | 10 | 10 | 0 | 0 | Defines 5 `DataclassException` types raised during relational feature extraction and aggregation evaluation: `NoInstancesProvid... |
| [`krrood.parametrization.feature_extraction.feature_extractor`](modules/krrood/parametrization/feature_extraction/feature_extractor.md) | [`feature_extractor.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py) | 2 | 14 | 14 | 0 | 0 | Implements `FeatureExtractor` and `ExtractedFeatures`, which inspect an example domain object's ORMatic `DataAccessObject` sche... |
| `krrood.parametrization.feature_extractor` *(exports/metadata only)* | [`feature_extractor.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/feature_extractor.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| [`krrood.parametrization.model_registries`](modules/krrood/parametrization/model_registries.md) | [`model_registries.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py) | 6 | 8 | 8 | 0 | 0 | Defines the `ModelRegistry` abstraction and five concrete implementations (`FullyFactorizedRegistry`, `UniformPriorRegistry`, `... |
| [`krrood.parametrization.parameterizer`](modules/krrood/parametrization/parameterizer.md) | [`parameterizer.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py) | 6 | 44 | 44 | 0 | 0 | Core EQL-to-probabilistic bridge defining `ModelQueryParameters` and its three specializations: `UnderspecifiedParameters` (for... |
| [`krrood.parametrization.probabilistic_backend`](modules/krrood/parametrization/probabilistic_backend.md) | [`probabilistic_backend.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py) | 1 | 21 | 18 | 3 | 0 | Implements `ProbabilisticBackend` (subclass of EQL's `GenerativeBackend`), which answers `Match` queries by sampling and rankin... |
| [`krrood.parametrization.probabilistic_queries`](modules/krrood/parametrization/probabilistic_queries.md) | [`probabilistic_queries.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py) | 3 | 12 | 12 | 0 | 0 | Implements `ProbabilisticQuery` and its concrete EQL query nodes `Probability` (`probability_of(condition, evidence=...)`) and ... |
| [`krrood.parametrization.probabilistic_query_rules`](modules/krrood/parametrization/probabilistic_query_rules.md) | [`probabilistic_query_rules.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py) | 2 | 2 | 2 | 0 | 0 | Registers EQL English verbalization `PhraseRule` subclasses (`DistributionRule` and `ProbabilityRule`) for `Distribution` and `... |
| [`krrood.parametrization.random_events_translator`](modules/krrood/parametrization/random_events_translator.md) | [`random_events_translator.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py) | 1 | 14 | 14 | 0 | 0 | Implements `WhereExpressionToRandomEventTranslator`, which compiles propositional EQL `where` ASTs (`AND`, `OR`, `Not`, `Causes... |
| `krrood.parametrization.trials` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/__init__.py) | 0 | 0 | 0 | 0 | 0 | Finding out by trials what makes a behaviour succeed: parameters drawn from a space by a |
| [`krrood.parametrization.trials.campaigns`](modules/krrood/parametrization/trials/campaigns.md) | [`campaigns.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py) | 4 | 8 | 7 | 1 | 0 | Defines the parallel trial execution framework (`TrialPerformer`, `TrialStore`, `TrialSetup`, and `TrialCampaign`), subclassing... |
| [`krrood.parametrization.trials.database`](modules/krrood/parametrization/trials/database.md) | [`database.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py) | 1 | 5 | 4 | 1 | 0 | Implements `DatabaseTrialStore`, an abstract `TrialStore` backed by SQLAlchemy and ORMatic `DataAccessObject` classes. Manages ... |
| [`krrood.parametrization.trials.exceptions`](modules/krrood/parametrization/trials/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py) | 3 | 6 | 6 | 0 | 0 | Defines three `DataclassException` classes for the trial-learning workflow: `InformedFieldMissing` (invalid dataclass field map... |
| [`krrood.parametrization.trials.models`](modules/krrood/parametrization/trials/models.md) | [`models.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py) | 1 | 9 | 7 | 2 | 0 | Implements `TrialModel[TrialTypeVar]`, which fits a joint `RelationalProbabilisticCircuit` (defaulting to a `JointProbabilityTr... |
| [`krrood.parametrization.trials.parameter_spaces`](modules/krrood/parametrization/trials/parameter_spaces.md) | [`parameter_spaces.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py) | 4 | 12 | 10 | 2 | 0 | Defines `ParameterSpace[ParametersTypeVar]` for declaratively specifying allowed trial parameter regions as EQL `Match` stateme... |
| [`krrood.parametrization.trials.records`](modules/krrood/parametrization/trials/records.md) | [`records.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py) | 5 | 2 | 1 | 1 | 0 | Defines the data model for behaviour trials: base dataclasses `TrialParameters`, `TrialMeasurements`, and generic `Trial[Parame... |
| [`krrood.parametrization.trials.starting_states`](modules/krrood/parametrization/trials/starting_states.md) | [`starting_states.py`](../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py) | 3 | 8 | 7 | 1 | 0 | Defines `StateReacher`, `StateStore`, and `StartingStateRecipe` (a `ParallelJob` subclass) for reaching candidate trial startin... |
<!-- END_MODULE_INDEX -->
