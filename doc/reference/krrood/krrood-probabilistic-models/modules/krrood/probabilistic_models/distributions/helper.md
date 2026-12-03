[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.helper`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/helper.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/helper.py) (44 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `make_dirac` convenience factory that constructs a point-mass `UnivariateDistribution` (`DiracDeltaDistribution`, `SymbolicDistribution`, or `IntegerDistribution`) appropriate to the variable's type. Actively used across `bayesian_network`, probabilistic circuit construction, and `semantic_digital_twin` (`HasSupportingSurface._untruncated_2d_gaussian_sampler`).

> **Module docstring:** Constructors of distributions that are commonly built by hand.

## Contents

- **Top-Level Functions:** [`make_dirac`](#make_dirac)

## Top-Level Functions

### `make_dirac`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/helper.py:L18-L44`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/helper.py#L18-L44) (27 LOC)

```python
def make_dirac(variable, value) -> UnivariateDistribution
```

**Explanation:** Type-dispatched factory that constructs a point-mass `UnivariateDistribution` concentrated at `value` for a given `variable`: returns `DiracDeltaDistribution(density_cap=1.0)` for `Continuous`, `SymbolicDistribution` with `{hash(value): 1.0}` for `Symbolic`, `IntegerDistribution` with `{value: 1.0}` for `Integer`, and raises `NotImplementedError` otherwise. Actively used across `bayesian_network`, circuits, and `semantic_digital_twin`.

**Contract (Docstring):** Creates a Dirac distribution for a given variable and value.

This function constructs a Dirac distribution tailored to the type of the input
variable. It supports creating distributions for continuous, symbolic, and integer
variables.

**Parameters:**
- `variable` — The variable for which the Dirac distribution is created.
- `value` — The value at which the Dirac distribution is centered.

**Returns:** `UnivariateDistribution` — The dirac-like distribution

**Implementation Details:**
- Key calls: `isinstance`, `DiracDeltaDistribution`, `SymbolicDistribution`, `MissingDict`, `hash`, `IntegerDistribution`
- Raises: `NotImplementedError` (When the variable type is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 7, dynamic: 0, tests: 4)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1045 (HasSupportingSurface._untruncated_2d_gaussian_sampler)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:219 (Root.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:287 (ConditionalProbabilityTable.as_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1634 (ProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1732 (ProbabilisticCircuit._mounted_product)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2525 (MultivariateLeaf.replace_by_dirac_product)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:708 (LayeredProbabilisticCircuit.log_conditional_in_place)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:277 (test_expectation_of_a_subset_of_the_variables)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:278 (test_expectation_of_a_subset_of_the_variables)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:56 (dirac_hidden_state_template)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:59 (dirac_hidden_state_template)`
