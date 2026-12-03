[Master Index](../../README.md) / [KRROOD](../README.md) / [Probabilistic Models](README.md)

# Probabilistic Circuits (`krrood.probabilistic_models.probabilistic_circuit`)

## 1. Overview & Role in CRAM

The `probabilistic_circuit` subsystem (52 substantive modules, 1,116 callables across `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/`) provides CRAM's tractable probabilistic inference engine. It unifies **two interchangeable circuit representations** behind a common algebraic and grounding contract, together with **exact causal inference** and **relational EQL-grounded circuits**:

1. **Graph-based Rustworkx circuits (`rx/`)**: `ProbabilisticCircuit` represents a rooted DAG of `SumUnit`, `ProductUnit`, and `LeafUnit` nodes stored in a `rustworkx.PyDAG`. Designed for flexible graph mutations, dynamic subcircuit mounting, symbolic robotics sampling (e.g., `semantic_digital_twin` and `coraplex`), and shallow density comparisons (`ShallowProbabilisticCircuit`).
2. **Tensorized Layered circuits (`tensorized/`)**: `LayeredProbabilisticCircuit` groups units of matching type and level into contiguous array-backed `Layer` objects (`SumLayer`, `ProductLayer`, and 10+ univariate/multivariate input layers). Built on the **Python Array API standard (`array_api_compat`)**, numeric queries and parameter learning run transparently on **NumPy**, **JAX**, and **PyTorch** (including GPU execution and CUDA-graph-safe training), while structural graph rewrites (truncation, conditioning, marginalization, folding, sampling) execute on NumPy host memory.
3. **Shared Representation & Grounding Interfaces (`probabilistic_circuit_representation.py`, `groundable_circuit.py`)**: Both `rx.ProbabilisticCircuit` and `tensorized.LayeredProbabilisticCircuit` inherit from `GroundableCircuit[NodeType]` → `ProbabilisticCircuitRepresentation[NodeType]`. Higher-level algorithms (`CausalCircuit`, `RelationalProbabilisticCircuit`, and `krrood-probabilistic` registries) operate representation-agnostically and return answers in whichever representation was supplied.
4. **Causal & Relational Circuits (`causal/`, `relational/`)**: `CausalCircuit` verifies Broadrick et al.'s Q-determinism / support-determinism condition over a `MarginalDeterminismTreeNode` and constructs exact interventional circuits `P(cause, effect | do(cause))` via backdoor adjustment. `RelationalProbabilisticCircuit` bridges KRROOD's `FeatureExtractor` and DAO schemas to fit recursive class-plus-exchangeable-part models and ground them for EQL `Match` queries in either circuit backend (`SAMPLED` or `EXACT` mode), with `RelationalCausalCircuit` wiring grounded relational circuits directly into verified `CausalCircuit` instances.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TD
    subgraph Interfaces["Shared Circuit Contracts"]
        PCR["ProbabilisticCircuitRepresentation[NodeType]"]
        GC["GroundableCircuit[NodeType]"]
        PCR --> GC
    end

    subgraph HigherLevel["Relational & Causal Reasoning"]
        RPC["RelationalProbabilisticCircuit (relational/)"]
        RG["RelationalGrounding & ExchangeablePartGrounder"]
        MC["MarkovChainDistributionTemplate (HMM)"]
        RCC["RelationalCausalCircuit (relational/causal.py)"]
        CC["CausalCircuit[RepresentationType] (causal/)"]
        MDT["MarginalDeterminismTreeNode"]
        RPC --> RG
        RPC --> MC
        RPC --> RCC
        RCC --> CC
        CC --> MDT
    end

    subgraph RX["Graph Backend (rx/)"]
        RXPC["rx.ProbabilisticCircuit (PyDAG)"]
        RXUnits["SumUnit / ProductUnit / LeafUnit"]
        RXLeaves["UnivariateContinuousLeaf / UnivariateDiscreteLeaf / MultivariateLeaf"]
        RXHelper["rx/helper.py (uniform_measure, fully_factorized, mixtures)"]
        RXShallow["ShallowProbabilisticCircuit (TV distance)"]
        RXPC --> RXUnits
        RXUnits --> RXLeaves
        RXHelper --> RXPC
        RXPC --> RXShallow
    end

    subgraph Tensorized["Tensorized Layered Backend (tensorized/)"]
        LPC["LayeredProbabilisticCircuit (Array API)"]
        Folding["LayerFolding & AlignedCopiesStacker / LayeredProducts"]
        Inner["InnerLayer: SumLayer / ProductLayer"]
        EM["EdgeMatrix: Sparse / Dense / BlockEdgeMatrix + CrossProductRanges"]
        Input["InputLayer: Gaussian / TruncatedGaussian / Uniform / DiracDelta / Discrete / Binomial / MVGaussian"]
        Infra["HasParameterArrays / StructureArrayCopies / GradientStop / NormalDistributionFunctions / QueryCache"]
        LPC --> Inner
        LPC --> Folding
        Inner --> EM
        Inner --> Input
        Inner --> Infra
        Input --> Infra
    end

    subgraph Adapters["Bidirectional Adapters (adapters/rustworkx_tensorized/)"]
        R2T["RustworkxCircuitToLayeredCircuitConverter"]
        T2R["LayeredCircuitToRustworkxCircuitConverter"]
    end

    subgraph Consumers["Active Downstream Consumers"]
        ExpCL["experiments/circuit_learning (JAX/Torch GPU training)"]
        ExpPM["experiments/probabilistic_model_experiments (speed benchmarks)"]
        ExpCR["experiments/causal_reasoning & confidence_aware_eql"]
        KProb["krrood-probabilistic (ModelRegistries & ProbabilisticBackend)"]
        SDT["semantic_digital_twin & coraplex"]
    end

    GC --> RXPC
    GC --> LPC
    RG --> GC
    CC --> PCR
    RXPC --> R2T --> LPC
    LPC --> T2R --> RXPC
    ExpCL --> LPC
    ExpPM --> LPC
    ExpPM --> RXPC
    ExpCR --> RPC
    ExpCR --> RCC
    KProb --> RPC
    KProb --> CC
    SDT --> RXPC
    SDT --> RXHelper
```

---

## 3. Rustworkx Graph-Based Circuits (`rx/`)

Located in `rx/probabilistic_circuit.py` (2,590 LOC) and `rx/helper.py` (247 LOC), the `rx` backend models every circuit unit as a Python object stored inside `ProbabilisticCircuit.graph: rx.PyDAG[Unit]`.

### 3.1 Unit Hierarchy & Topology Caching

- **`Unit` (ABC, `SubclassJSONSerializer`)**: Base node carrying `probabilistic_circuit`, `index`, and transient `result_of_current_query`. Automatically registers itself in `probabilistic_circuit.add_node(self)` inside `__post_init__`.
- **`InnerUnit` (ABC)**: Base for `SumUnit` and `ProductUnit`; provides `add_subcircuit(subcircuit, log_weight=None)` (non-normalizing) and abstract `forward` / `log_forward` hooks.
- **`SumUnit`**: Stores outgoing log-weights as `PyDAG` edge payloads. Exposes `log_weights`, `log_weighted_subcircuits`, `log_normalization_constant`, `normalize()`, `is_normalized()`, `is_deterministic()`, and `latent_variable` (dynamically creates an `IntEnum`-backed `Symbolic` choice variable). Computes `forward` by streaming `exp(w) * child`, `log_forward` by streaming `np.logaddexp`, and `log_forward_conditioning` by updating outgoing edge log-weights via Bayes' rule (`lw + child_log_evidence`) and returning `logsumexp`.
- **`ProductUnit`**: Represents decomposable products over disjoint variable scopes (`variables` = union of children). Computes `forward` via `math.prod`, `log_forward` (and `moment`) via `np.sum(..., axis=0)`, and `is_decomposable()` via pairwise scope-intersection checks across direct children.
- **`LeafUnit` & Specializations**: Created through the `leaf(distribution, probabilistic_circuit)` factory:
  - `UnivariateContinuousLeaf`: Wraps `ContinuousDistribution`; casts event columns to `float` so mixed symbolic/continuous sample rows work cleanly, and truncates composite multi-interval events by calling `replace_by_mixture` to spawn a normalized `SumUnit` of truncated leaf copies.
  - `UnivariateDiscreteLeaf`: Wraps `DiscreteDistribution` (`SymbolicDistribution` / `IntegerDistribution`); supports `as_deterministic_sum()` (expanding each discrete state into a weighted deterministic branch) and `from_mixture()` (collapsing a univariate discrete circuit back to one leaf).
  - `MultivariateLeaf`: Wraps multi-variable distributions (e.g., `MultivariateGaussianDistribution`). Full point conditioning replaces the leaf via `replace_by_dirac_product`; multi-box simple events are expanded via Cartesian product of per-variable intervals and mixed via `replace_by_mixture`.
- **Topology Caching (`@invalidates_topology_cache`)**: `ProbabilisticCircuit` caches `_root_cache` (the unique `in_degree == 0` node) and `_layers_cache` (`rx.layers(graph, [root.index])`). Topology mutators (`remove_node`, `remove_edge`, `add_from_subgraph`) clear both caches automatically; `add_edge` invalidates only when inserting a new edge so pure weight updates (e.g., during conditioning or EM) preserve the cache.

### 3.2 Exact Inference, Structural Queries & Helpers

- **Evaluation passes**: `log_likelihood`, `cumulative_distribution_function`, `probability_of_simple_event`, `moment`, and `support` execute bottom-up over `reversed(self.layers)`, storing intermediate outputs on `unit.result_of_current_query`.
- **MPE / Mode (`log_mode`)**: Verifies `is_deterministic()` when `check_determinism=True` (raising `IntractableError` otherwise), then propagates `LogMode(event, log_likelihood)` bottom-up (maximizing and unioning ties at `SumUnit`; intersecting events and summing log-likelihoods at `ProductUnit`).
- **Ancestral Sampling (`sample(amount)`)**: Executes a single top-down pass over `self.layers`. Root receives `np.arange(amount)`; each `SumUnit` concatenates all parent-routed row arrays, draws one `np.random.multinomial`, shuffles rows, and splits contiguous slices to children; each `ProductUnit` forwards the identical row indices to all factors; each `LeafUnit` draws once for all accumulated rows.
- **Conditioning & Truncation**:
  - `log_truncated_in_place(event, singleton_allowed)`: Single-box events run a bottom-up pass (`log_truncated_of_simple_event_in_place` → `log_forward_conditioning` / `log_forward`), prune `-np.inf` and unreachable nodes, simplify, and normalize. Multi-box composite events truncate deep copies per disjoint simple set and combine surviving branches under a new normalized `SumUnit`.
  - `log_conditional_in_place(point, preserve_structure=False)`: Runs `_condition_leaves_in_place(point)`. When `preserve_structure=True`, preserves branch boundaries and normalizes in place (used by relational grounding). Otherwise marginalizes out conditioned variables and reattaches `make_dirac` leaves under a new `ProductUnit` root.
- **Marginalization vs. Restriction & Simplification**:
  - `restrict_to_variables_in_place(variables)` runs `node.marginal(variables)` bottom-up and removes unreachable nodes **without** calling `simplify()`, preserving nested `SumUnit` boundaries required by `CausalCircuit.verify_support_determinism` and relational grounding.
  - `marginal_in_place(variables)` runs `restrict_to_variables_in_place` followed by `simplify()`, which removes single-child inner units, strips `-np.inf` sum edges, and flattens same-type parent-child `SumUnit`/`ProductUnit` pairs.
- **Structural Property Checks (Smoothing, Normalization, Decomposability, Determinism)**:
  - Smoothness is checked on composition by `ProbabilisticCircuitRepresentation.validate_mixture`; normalization is enforced by `normalize()` and checked by `unnormalized_mixtures()`.
  - Determinism is checked by `is_deterministic()` (evaluates `self.support`, then checks pairwise empty intersections of every `SumUnit`'s children).
  - **Implementation note on `ProbabilisticCircuit.is_decomposable()`**: In `rx/probabilistic_circuit.py:1883-1897`, `ProbabilisticCircuit.is_decomposable` currently iterates over `self.leaves` filtering `isinstance(subcircuit, ProductUnit)` (which is always empty, making it vacuously `True`); per-unit `ProductUnit.is_decomposable()` performs the actual scope-disjointness check. (In contrast, `LayeredProbabilisticCircuit.is_decomposable()` checks all `ProductLayer` nodes accurately via edge-scope occurrence counts.)
- **Shallow Circuits & Factories**: `ShallowProbabilisticCircuit` converts any circuit into a 2-level sum-of-products-of-leaves form (`from_probabilistic_circuit`) and computes exact piecewise-uniform **total variation distance** (`cells_of_constant_density`, `event_of_higher_density`, `total_variation_distance`). `rx/helper.py` provides `uniform_measure_of_event`, `uniform_measure_of_simple_event`, `fully_factorized`, `factorized_gaussian_mixture`, and `multiply_distributions`.

---

## 4. Tensorized Layer-Based Architecture (`tensorized/`)

Located in `tensorized/` (39 substantive modules), `LayeredProbabilisticCircuit` replaces node-by-node Python loops with vectorized, DAG-memoized layer arrays.

### 4.1 Multi-Backend Array API Execution & Host/Device Boundary

- **`HasParameterArrays[ArrayType, FloatingPointType]`**: Mixin for parameter-owning layers and tables. Inspects `array_namespace(*self.parameters)` (`array_api_compat`) to cache `namespace`, `floating_point_type`, and `device`. Non-parameter fields (connectivity matrices, variable index vectors, open/closed interval flags) remain NumPy arrays on the host.
- **Backend migration (`to_namespace`)**: Copies parameters via `HasParameterArrays.host_copy` (handling PyTorch `.detach().cpu().numpy()`, CuPy `.get()`, and NumPy/JAX `np.asarray`) into `numpy`, `jax.numpy`, or `torch` arrays on a target `device` and `dtype` (`float32` / `float64`), sharing layer structure.
- **Autodiff & GPU Helpers**:
  - `StructureArrayCopies`: Lazily caches device-side tensor copies of host NumPy index arrays when used with PyTorch tensors (`placed`, `values_at_positions` via `torch.gather` vs `xp.take`), eliminating host-to-device copies inside training steps so PyTorch CUDA graphs can record iterations without synchronization. Layers declare compatibility via `trains_without_host_copies`.
  - `GradientStop`: Dispatches stop-gradient across backends (`JaxGradientStop` → `jax.lax.stop_gradient`, `TorchGradientStop` → `.detach()`, NumPy → no-op) so max-shifts inside `LOG_SUM_EXP` stay autodiff-exact.
  - `NormalDistributionFunctions`: Provides backend-portable standard normal CDF (`ndtr`) and log-density (`ScipyNormalDistributionFunctions`, lazy `JaxNormalDistributionFunctions`, `TorchNormalDistributionFunctions`).
- **Host-Only Structural Queries**: Operations that inspect symbolic set algebra or mutate layer topologies (`support`, `log_mode`, `sample`, `is_deterministic`, `log_truncated*`, `log_conditional*`, `restrict_to_variables*`, `folded`, `simplify`) call `raise_if_parameters_are_not_on_host()`, raising `HostOnlyQueryError` if parameters are not NumPy arrays.
- **DAG Memoization (`QueryCache` & `@memoized`)**: Every layer query method decorated with `@memoized` keys its cache by `(unwrapped_method, id(layer))`, guaranteeing each shared child layer in a DAG is evaluated once per pass. Subclasses such as `NodeCountQueryCache` (used by tensorized EM) override `QueryCache.stored_result` to hook into intermediate activations.

### 4.2 Inner Layers & Pluggable `EdgeMatrix` Layouts

All inner layers (`InnerLayer`) store `child_layers: list[Layer]` and an `EdgeMatrix` whose rows index this layer's nodes and whose columns concatenate all child layers' nodes (`column_offsets`). `InnerLayerEdges` maps flat column indices back to `(node, child_layer_index, child_node)`. Three `EdgeMatrix` representations can be switched in place via `LayeredProbabilisticCircuit.store_edges_as(...)`:

| `EdgeMatrix` Subclass | Storage Layout | Reduction Strategy | Best Suited For |
| :--- | :--- | :--- | :--- |
| **`SparseEdgeMatrix`** | 1D `edge_rows`, `edge_columns`, 1 value per edge | Rank-grouped ragged reduction (`entry_positions_by_rank`) without padding; fast-paths identity column ordering (`stores_every_column_once_in_order`) | Sparse / irregular DAGs, `ProductLayer` defaults |
| **`DenseEdgeMatrix`** | 2D boolean `is_edge` mask + full `(#nodes, #children)` array | Masks non-edges with `RowReduction.identity` and calls `reduce_last_axis` | Small or dense fully-connected layers |
| **`BlockEdgeMatrix`** | Groups rows sharing identical child-column sets into full dense rectangular blocks stacked by shape (`EdgeBlockStack`) | Dispatches weighted sums `(SUM, PRODUCT)` and log-weighted sums `(LOG_SUM_EXP, SUM)` to batched `namespace.matmul`; zero-copy slicing for contiguous columns; `CrossProductRanges` fast path for structured Cartesian product layers | Folded RAT-SPNs, HCLTs, and GPU-accelerated training |

- **`SumLayer`** (`HasParameterArrays`, `InnerLayer`): Holds `log_weights` formatted to `self.edges.stored_shape`. Computes `log_likelihood_of_nodes` via `log_weighted_sum` (`LOG_SUM_EXP` minus `log_normalization_constants`), linear queries (`cumulative_distribution_of_nodes`, `probability_of_simple_event_of_nodes`, `moment_of_nodes`) via `_weighted_forward` with `normalized_weights`, top-down sampling via `route_rows_of_node` (multinomial split over `self.edges.gather`), and structural updates via `_structural_pass` (adding child log-probabilities to edge log-weights). Also provides `mixture_of_pieces` and `concatenation_of_pieces` to keep layer counts bounded when input truncations split nodes.
- **`ProductLayer`** (`InnerLayer`): Parameter-free (`number_of_own_parameters = 0`). Combines child results via `combine_factors` (`RowReduction.SUM` for log-likelihoods and zero-padded disjoint moments; `RowReduction.PRODUCT` for CDF and simple-event probabilities). Provides `product_of`, `node_wise_product_of`, `cross_product`, `attach_child_layer`, and exact vectorized `is_decomposable_of_nodes()`.

### 4.3 Input Layers (`input_layer/`)

Input layers fall into two families:

1. **Univariate Input Layers (`UnivariateInputLayer` → `HasParameterArrays`, `LeafLayer`)**: Store `node_variables` sorted ascending so a single folded layer can hold nodes over multiple variables (split on demand via `groups_of_one_variable()`):
   - **`GaussianLayer` & `TruncatedGaussianLayer`** (`gaussian_layer.py`): Parameterized by `location` and `log_scale` (projected with `minimum_scale = 1e-3`). Uses `NormalDistributionFunctions` for Array-API log-density/CDF and exact binomial-expansion `raw_moments` for central moments. Truncating `GaussianLayer` to a bounded interval promotes it to `TruncatedGaussianLayer`.
   - **`UniformLayer`** (`uniform_layer.py`): Subclass of `ContinuousLayerWithConstrainedSupport`; closed-form `-log(upper - lower)` density, linear CDF, and antiderivative moments.
   - **`DiracDeltaLayer`** (`dirac_delta_layer.py`): Continuous point masses with `location`, `density_cap`, and `tolerance` window; produced by conditioning or singleton truncation of continuous density layers.
   - **`DiscreteLayer` → `SymbolicLayer`, `IntegerLayer`** (`discrete_layer.py`, `probability_table.py`): Backed by a pluggable `ProbabilityTable`: `DenseProbabilityTable` (Array-API log-probability tensor with autodiff-safe row normalization and `trains_without_host_copies = True`) or `SparseProbabilityTable` (SciPy `csr_array`/`csc_array` for wide-range integer domains). `SymbolicLayer` indexes domain positions translated by `SymbolicEncoding`; `IntegerLayer` adds ordered CDF and closed-form moments. Both sample in one vectorized binary search via `ProbabilityTable.sample_state_indices`.
   - **`BinomialLayer` & `TruncatedBinomialLayer`** (`binomial_layer.py`): Integer binomial leaves parameterized by `number_of_trials`, `offset`, and trainable `success_probability` (projected to `[0, 1]`), with `allowed_successes` masking on truncation.
2. **Multivariate Gaussian Input Layers (`input_layer/multivariate_gaussian/`)**: Host NumPy/SciPy layers (`AbstractMultivariateGaussianLayer`) over a shared multi-variable `scope` using compact lower-triangular `CovarianceArray`, `HyperrectangleArray`, and `MultivariateGaussianArray`:
   - **`MultivariateGaussianLayer`**: Batched Cholesky whitening log-density (`matmul`), exact Schur-complement `conditional`, marginalization, mean-point MPE, Cholesky sampling, and log-tail-stable 1D (`log_ndtr`) / multi-D (`scipy.stats.multivariate_normal.cdf`) hyperrectangle integration.
   - **`TruncatedMultivariateGaussianLayer`**: Confines Gaussians to per-node `HyperrectangleArray` boxes with cached `log_normalizing_constant`, supports box-intersection truncation, slice conditioning, and vectorized parallel Gibbs sampling (`samples_of_nodes`), and raises `NoClosedFormError` on partial marginalization.

### 4.4 Layer Folding, Batched Truncation, Stacking & Training

- **Layer Folding (`folding.py` / `LayeredProbabilisticCircuit.folded()`)**: `LayerFolding` computes DAG heights bottom-up and merges all same-height `UnivariateInputLayer` subclasses of matching type (sorting nodes by variable), `ProductLayer`s (`SparseEdgeMatrix`), and `SumLayer`s (`BlockEdgeMatrix`), collapsing deep circuits like RAT-SPNs into a handful of wide batched operations.
- **Batched Multi-Box Truncation (`truncated_root_of_simple_events`)**: When `can_truncate_in_one_batch` holds (every input layer produces a single uniform input layer type across all disjoint boxes of a composite `Event`), every layer replicates its nodes `K` times in one pass rather than spawning `K` separate layer subgraphs, keeping layer depth constant.
- **Aligned Copy Stacking (`stacked_copies.py`, `layered_products.py`)**: Used by `LayeredProbabilisticCircuit.multiply_nodes_by_mixtures` during relational grounding. `AlignedCopiesStacker` stacks multiple conditioned copies of the same layer DAG into one wider DAG (sharing unchanged layers via `is_shared = True`) while validating alignment (`CopiesNotAlignedError`).
- **Parameter Learning (EM & Gradient Descent)**:
  - **Gradient Descent**: `LayeredProbabilisticCircuit.fit(data=..., epochs=..., optimizer=..., loss=...)` lazily delegates to `JaxGradientDescent` (`learning/parameters/gradient_descent/jax_gradient_descent.py`), minimizing `AverageNegativeLogLikelihood` or `CrossEntropy` via `copy_with_circuit_parameters` and `projected_circuit_parameters`. `TorchGradientDescent` (`torch_gradient_descent.py`) provides the PyTorch equivalent with CUDA graph support.
  - **Expectation-Maximization**: `TensorizedExpectationMaximization` (`JaxExpectationMaximization`, `TorchExpectationMaximization` in `learning/parameters/expectation_maximization/`) installs `NodeCountQueryCache` during forward log-likelihood evaluation to gather sufficient statistics (`EdgeCounts`, `GaussianStatistics`, `StateCounts`) and runs closed-form M-steps via `SumLayerMaximization`, `GaussianLayerMaximization`, and `DiscreteLayerMaximization`.

---

## 5. Conversions Between `rx/` and `tensorized/`

Bidirectional conversion lives in `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/`:

- **`rx.ProbabilisticCircuit` → `tensorized.LayeredProbabilisticCircuit`** (`rustworkx_to_tensorized.py`, `RustworkxCircuitToLayeredCircuitConverter`):
  - Traverses `reversed(list(data.layers))` from leaves up to root.
  - `groups_of_level(units)` partitions each level by `(exact_unit_or_distribution_type, tuple(unit.variables))` so homogeneous units become one `Layer`.
  - `convert_with_layers(data)` returns a `ConvertedCircuit` containing the resulting `LayeredProbabilisticCircuit` plus `node_of(unit) -> LayerNode` back-mapping for every converted unit.
  - Used directly by structure learners like `LearnSumProductNetwork` (which builds an `rx.ProbabilisticCircuit` and converts it to `LayeredProbabilisticCircuit`) and benchmark scripts comparing both representations.
- **`tensorized.LayeredProbabilisticCircuit` → `rx.ProbabilisticCircuit`** (`tensorized_to_rustworkx.py`, `LayeredCircuitToRustworkxCircuitConverter`):
  - Uses `RustworkxCircuitBuilder` (caching `units_by_layer[id(layer)]` to preserve DAG sharing) to materialize one `SumUnit` per `SumLayer` node (normalizing outgoing edges), one `ProductUnit` per `ProductLayer` node, and one `leaf(distribution, circuit)` per node of any `UnivariateInputLayer` or `AbstractMultivariateGaussianLayer`.

---

## 6. Causal & Relational Circuits (`causal/`, `relational/`)

- **Causal Circuits (`causal/causal_circuit.py`, `causal/exceptions.py`)**:
  - `MarginalDeterminismTreeNode` builds a recursive priority-ordered variable tree encoding Q-determinism constraints (`from_variable_order`).
  - `CausalCircuit[RepresentationType].verify_support_determinism()` executes three checks—variable presence (`MissingQueryVariableViolation`), mixture normalization (`UnnormalizedMixtureViolation` via `unnormalized_mixtures()`), and pairwise support disjointness on split query variables (`OverlappingComponentsViolation` via `mixtures_over()`)—returning or raising `SupportDeterminismVerificationResult`.
  - `backdoor_adjustment(cause_variable, effect_variable, adjustment_variables)` extracts atomic disjoint cause regions (`_extract_disjoint_regions_for_variable`) and optional joint adjustment strata `Z = z` (`_extract_leaf_regions_for_variables`), truncates/marginalizes each stratum, and composes the joint interventional circuit `P(cause, effect | do(cause))` via `product_of` and `mixture_of` in the original circuit representation.
- **Relational Circuits (`relational/`)**:
  - `RelationalProbabilisticCircuit.fit(instances, class_=None)` extracts features via KRROOD's `FeatureExtractor`, trains `class_probabilistic_circuit` with `learning_method` (default `JointProbabilityTree`), discovers one-to-many DAO `collection_relationships`, and recursively fits an `ExchangeableDistributionTemplate` per relation paired with parent aggregation latents (configured per EQL `Attribute` path via `PartLearningMethods`), enforcing identical backend types (`MixedCircuitTypesError`).
  - `RelationalGrounding` / `ExchangeablePartGrounder` ground any fitted circuit for an EQL `Match` query through `GroundableCircuit` node operations, deduplicating child groundings by `query_shape`. Undetermined aggregation latents are handled either by `GroundingMode.SAMPLED` (Monte Carlo sampling with per-mounting-node likelihood reweighting and local fallback sampling) or `GroundingMode.EXACT` (verifying pairwise-disjoint root-mixture partitions and mounting exact latent branches).
  - `RelationalCausalCircuit` (`relational/causal.py`) provides `resolve_variable(circuit, path)` (matching full names, unambiguous dotted suffixes, or EQL `MappedVariable` expressions) and `from_grounded_circuit(..., trim_to_registered_variables=...)` (optionally trimming via `restrict_to_variables` and warning when multi-variable adjustment Cartesian products exceed `adjustment_region_count_warning_threshold = 1000`).
  - `MarkovChainDistributionTemplate` (`relational/markov_chain.py`) grounds ordered EQL sequences into rustworkx HMM circuits via backward dynamic programming over `starting_distribution` and `transition_model`.

---

## 7. What Is Currently Used (Active Execution Paths & Audit)

Across all **1,116 callables** in the 52 substantive modules of `probabilistic_circuit/`, static call-graph analysis (`manifest.json`) classifies usage as:

| Usage Status | Callables | Share | Interpretation |
| :--- | :---: | :---: | :--- |
| `ACTIVE_CROSS_PACKAGE` | 49 | 4.4% | Directly called from outside `krrood-probabilistic-models` |
| `ACTIVE_INTRA_PACKAGE` | 754 | 67.6% | Active internal implementation and intra-package learners/adapters |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 233 | 20.9% | Overrides invoked polymorphically through `Layer`, `EdgeMatrix`, `ProbabilityTable`, `ProbabilisticModel`, and exception bases |
| `ACTIVE_FRAMEWORK_HOOK` | 24 | 2.2% | Dataclass/Python dunders (`__post_init__`, `__repr__`, `__deepcopy__`, `__getitem__`, etc.) |
| `TEST_ONLY` | 29 | 2.6% | Invoked exclusively by unit/integration tests |
| `UNREFERENCED` | 26 | 2.3% | No direct static production or test call sites (several are polymorphic/abstract signatures or legacy `rx` hooks) |
| `FRAMEWORK_HOOK_INACTIVE_CLASS` | 1 | 0.1% | `MarkovChainDistributionTemplate.__post_init__` (class is currently test-only) |

### 7.1 Active Cross-Package Workflows

1. **`experiments/circuit_learning` (Tensorized GPU/JAX/Torch Learning Pipeline)**:
   - `settings.py` (`ComputationSetting.placed`) takes a host `LayeredProbabilisticCircuit`, calls `.to_namespace(np).folded()`, switches edge layout via `.store_edges_as(DenseEdgeMatrix | BlockEdgeMatrix | SparseEdgeMatrix)`, and moves parameters to NumPy/JAX/PyTorch CPU or GPU via `.to_namespace(namespace, device=..., floating_point_type=...)`.
   - `runner.py`, `methods.py`, `evaluation.py`, and `measurements.py` train and benchmark circuits using `encoded`, `parameters`, `HasParameterArrays.host_copy`, `Layer.log_likelihood_of_nodes`, `Layer.all_layers`, `Layer.is_decomposable`, `LayeredProbabilisticCircuit.is_deterministic`, `layers`, `sample`, `log_conditional`, `log_truncated`, and `SumLayer.are_pairwise_disjoint`.
2. **`experiments/probabilistic_model_experiments` & `probabilistic_circuit_experiments` (Speed Benchmarks)**:
   - `layered_circuit_speed.py`, `gaussian_mixture_speed.py`, `gaussian_mixture_benchmark.py`, and `expectation_maximization_speed.py` directly benchmark `rx.ProbabilisticCircuit` against `LayeredProbabilisticCircuit` across `log_likelihood`, `sample`, `probability_of_simple_event`, `log_conditional`, `marginal`, `support`, `number_of_nodes`, and `factorized_gaussian_mixture`.
3. **`krrood-probabilistic` (EQL Probabilistic & Causal Parametrization)**:
   - `krrood/parametrization/model_registries.py` (`RelationalCircuitRegistry`, `CausalCircuitRegistry`) grounds `RelationalProbabilisticCircuit` for `UnderspecifiedParameters` EQL queries, aligns variable names via `update_variables`, and—whenever a query marks a `cause` variable—wraps the trimmed grounded circuit in a verified `CausalCircuit` via `RelationalCausalCircuit().from_grounded_circuit(..., trim_to_registered_variables=True)`.
   - `krrood/parametrization/probabilistic_backend.py` executes interventional queries against registered `CausalCircuit` instances and builds default priors via `rx.helper.fully_factorized` and `tensorized.factories`.
4. **`experiments/causal_reasoning/mutagenesis` & `experiments/confidence_aware_eql`**:
   - `mutagenesis/causal_query.py` and `mutagenesis/do_query.py` fit `RelationalProbabilisticCircuit` models, wrap them in `RelationalCircuitRegistry`, resolve grounded variable paths via `RelationalCausalCircuit.resolve_variable`, and run exact backdoor adjustments.
   - `confidence_aware_eql/confidence_model.py` and `data_generation.py` fit and ground `RelationalProbabilisticCircuit` instances and sample synthetic objects via `rx.helper.fully_factorized`.
5. **Robotics Sampling in `semantic_digital_twin` & `coraplex`**:
   - `semantic_digital_twin/semantic_annotations/mixins.py` (`HasSupportingSurface`) builds 2D truncated Gaussian surface samplers directly with `rx.ProbabilisticCircuit`, `SumUnit`, `ProductUnit`, `InnerUnit.add_subcircuit`, `leaf`, `uniform_measure_of_event`, and `log_truncated_in_place`.
   - `semantic_digital_twin/semantic_annotations/position_descriptions.py` calls `rx.helper.uniform_measure_of_simple_event` for spatial point sampling.
   - `coraplex/training_environments/training_environment.py` initializes training priors via `rx.helper.fully_factorized`.

### 7.2 Test-Only & Unreferenced Audit

- **Notable `TEST_ONLY` callables (29 total)**:
  - **High-level features currently exercised only in tests**: `CausalCircuit.diagnose_failure` (6 tests), `RelationalCausalCircuit.ground` (66 tests — production uses `RelationalCircuitRegistry` calling `ground` + `from_grounded_circuit` separately), `MarkovChainDistributionTemplate.ground` (61 tests, along with its `FRAMEWORK_HOOK_INACTIVE_CLASS` `__post_init__`), `ShallowProbabilisticCircuit.from_probabilistic_circuit` / `total_variation_distance` (5 tests each), and `ProbabilisticCircuit.plot_structure` (1 test).
  - **Utility & diagnostic methods tested directly**: `MarginalDeterminismTreeNode.find_node_for_variable`, `PartLearningMethods.from_methods_and_default`, `SumUnit.is_normalized`, `ProbabilisticCircuit.is_valid`, `ProbabilisticCircuit.is_decomposable`, `UnivariateDiscreteLeaf.from_mixture`, `LayeredProbabilisticCircuit.validate`, `LayeredProbabilisticCircuit.store_discrete_probabilities_as`, `DiscreteLayer.stored_as`, `Layer.all_layers_with_depth`, `SparseEntries.concatenate`, and `ProbabilityTable.dense_probabilities` (base + dense/sparse overrides).
- **Notable `UNREFERENCED` callables (26 total)**:
  - **Legacy/unused `rx/` helpers (9)**: `Unit.impossible_condition_result`, `SumUnit.representation`, `SumUnit.mount_with_interaction_terms`, `SumUnit.mount_from_bayesian_network`, `SumUnit.subcircuit_index_of_samples`, `ProductUnit.attach_marginal_circuit`, `ProbabilisticCircuit.from_other`, `ProbabilisticCircuit.nodes_weights`, and `ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum`.
  - **Polymorphic / interface methods dispatched via dynamic `type(layer)` calls or base contracts (17 in `tensorized/`)**: `concatenate` overrides across `LeafLayer`, `ContinuousLayerWithConstrainedSupport`, `DiracDeltaLayer`, `TruncatedGaussianLayer`, `MultivariateGaussianLayer`, `TruncatedMultivariateGaussianLayer`, `ProbabilityTable`, and `DenseProbabilityTable` (actually invoked dynamically at runtime via `type(first).concatenate(...)` in `folding.py`, `stacked_copies.py`, and `sum_layer.py`, which static call resolution cannot resolve to concrete subclasses), `trains_without_host_copies` properties (`Layer`, `ProductLayer`, `SumLayer`, `DiscreteLayer`), `UnivariateInputLayer.from_distributions`, `HasLocationAndScale.parameters`, and `ProbabilityTable.copy` / `DenseProbabilityTable.copy` / `SparseProbabilityTable.copy`.

---

## 8. Key Classes & Abstractions

| Symbol | Module | Role |
| :--- | :--- | :--- |
| `ProbabilisticCircuitRepresentation` | `probabilistic_circuit_representation.py` | Representation-agnostic contract (`mixture_of`, `product_of`, `unnormalized_mixtures`, `mixtures_over`) shared by `rx` and `tensorized` |
| `GroundableCircuit` | `groundable_circuit.py` | Node-level grounding contract (`condition_on_point_in_place`, `lowest_product_nodes_over`, `multiply_nodes_by_mixtures`) used by relational grounding |
| `ProbabilisticCircuit`, `SumUnit`, `ProductUnit`, `LeafUnit` | `rx/probabilistic_circuit.py` | Rustworkx `PyDAG`-backed probabilistic circuit and unit hierarchy with topology caching, exact inference, sampling, and JSON serialization |
| `ShallowProbabilisticCircuit` | `rx/probabilistic_circuit.py` | Sum-of-products-of-leaves circuit supporting exact constant-density cell partitioning and total variation distance |
| `LayeredProbabilisticCircuit`, `LayerNode` | `tensorized/layered_probabilistic_circuit.py` | Multi-backend Array API layered circuit supporting JAX/Torch/NumPy execution, folding, batched truncation, and gradient/EM parameter learning |
| `Layer`, `InnerLayer`, `LeafLayer` | `tensorized/inner_layer/base.py` | Base DAG layer interfaces with topological `all_layers`, JIT-safe `copy_with_circuit_parameters`, and two-pass `prune` |
| `EdgeMatrix`, `SparseEdgeMatrix`, `DenseEdgeMatrix`, `BlockEdgeMatrix` | `tensorized/inner_layer/edge_matrix.py` | Pluggable connectivity layouts and row reductions (`SUM`, `PRODUCT`, `LOG_SUM_EXP`), including batched `matmul` block stacks and `CrossProductRanges` |
| `SumLayer`, `ProductLayer` | `tensorized/inner_layer/{sum,product}_layer.py` | Vectorized mixture and decomposable product layers |
| `UnivariateInputLayer`, `GaussianLayer`, `DiscreteLayer`, `BinomialLayer`, `UniformLayer`, `DiracDeltaLayer` | `tensorized/input_layer/*.py` | Vectorized univariate leaf layers (single-variable or folded multi-variable) with `DenseProbabilityTable`/`SparseProbabilityTable` support |
| `MultivariateGaussianLayer`, `TruncatedMultivariateGaussianLayer` | `tensorized/input_layer/multivariate_gaussian/` | Multi-variable Gaussian and box-truncated Gaussian layers backed by `CovarianceArray`, `HyperrectangleArray`, and parallel Gibbs sampling |
| `LayerFolding`, `AlignedCopiesStacker`, `LayeredProducts` | `tensorized/{folding,stacked_copies,layered_products}.py` | Circuit optimization and relational-grounding layer composition utilities |
| `CausalCircuit`, `MarginalDeterminismTreeNode` | `causal/causal_circuit.py` | Support-determinism verification and exact backdoor-adjustment interventional inference over any circuit representation |
| `RelationalProbabilisticCircuit`, `RelationalGrounding`, `RelationalCausalCircuit`, `MarkovChainDistributionTemplate` | `relational/*.py` | Recursive class/part relational circuit fitting, EQL query grounding (`SAMPLED`/`EXACT`), causal variable resolution, and HMM sequence grounding |
