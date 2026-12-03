[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.relational.causal`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py) (242 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (3 active, 1 test-only, 0 unreferenced)

## Overview

Provides the `RelationalCausalCircuit` factory that bridges `RelationalProbabilisticCircuit` grounding into verified `CausalCircuit` construction without coupling the relational and causal modules directly. Offers `resolve_variable` (cross-package active in `experiments/causal_reasoning/mutagenesis`) to match dotted path suffixes or EQL `MappedVariable` expressions against grounded circuit variables, `from_grounded_circuit` (with optional marginal trimming to registered variables and large-adjustment-set warnings), and the combined `ground` convenience wrapper.

> **Module docstring:** Bridges `RelationalProbabilisticCircuit` grounding into `CausalCircuit`
construction.

> **Note:**
    This module mirrors how `relational_probabilistic_circuit.py` deliberately bridges `krrood.probabilistic_models`
    and `krrood`: it is the seam where relational grounding meets exact causal
    inference, kept separate from both `relational_probabilistic_circuit.py` and `causal_circuit.py` so
    neither needs to depend on the other.

## Contents

- **Classes:** [`RelationalCausalCircuit`](#class-relationalcausalcircuit) (4 methods)

## Classes

### Class `RelationalCausalCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:L48-L242`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py#L48-L242) | **Decorators:** `@dataclass` | **Class references:** 8 prod, 25 test

Factory bridging `RelationalProbabilisticCircuit` grounding into `CausalCircuit`
construction, mirroring how the rest of the `relational` package bridges
`krrood.probabilistic_models` and `krrood`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `adjustment_region_count_warning_threshold` | `int` | `1000` | Warn rather than silently proceed when the Cartesian product of an adjustment set's region counts exceeds this.  See `from_grounded_circuit`. |

#### `RelationalCausalCircuit.resolve_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:L64-L97`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py#L64-L97) (34 LOC)

```python
@staticmethod
def resolve_variable(circuit: ProbabilisticCircuitRepresentation, path: str | MappedVariable) -> Variable
```

**Explanation:** Resolves a full variable name, unambiguous dotted suffix (e.g., `'objects[0].type'`), or EQL `MappedVariable` (using `path._name_`) to the matching `Variable` in a grounded `ProbabilisticCircuitRepresentation`. Scans `circuit.variables` for exact equality or `endswith(f'.{path}')`, returning the unique match or raising `VariableNotFoundError` (zero matches) or `AmbiguousVariablePathError` (multiple matches). Actively used cross-package in `experiments/causal_reasoning/mutagenesis/causal_query.py` and `do_query.py`.

**Contract (Docstring):** Resolve a dotted access-path suffix to the Variable it names in a grounded
circuit.

Accepts either a variable's full runtime name (e.g.
`"SceneRoom.objects[0].type"`), just enough of its trailing access path to be
unambiguous (e.g. `"objects[0].type"`, or `"chair_count()"` for an
aggregation latent), or an EQL attribute-access expression (e.g.
`variable(SceneRoom).objects[0].type`) built the same way a query builds its
own field access -- so callers don't need to reconstruct the class-name
prefixing convention grounding applies, or spell it out as a string at all.

**Parameters:**
- `circuit`: `ProbabilisticCircuitRepresentation` — The grounded circuit to resolve the path against.
- `path`: `str | MappedVariable` — The variable's full name, an unambiguous suffix of it, or an EQL attribute-access expression naming it.

**Returns:** `Variable` — The matching Variable.

**Implementation Details:**
- Key calls: `AmbiguousVariablePathError`, `VariableNotFoundError`, `list`, `len`, `variable.name.endswith`, `isinstance`
- Raises: `AmbiguousVariablePathError` (If more than one variable's name matches.); `VariableNotFoundError` (If no variable's name matches.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 13)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:219 (BranchingAtomCountCausalQuery.run)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:560 (MutagenesisDoQuery._adjustment_variables)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:77 (test_resolve_variable_matches_the_full_name)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:90 (test_resolve_variable_matches_an_unambiguous_suffix)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:101 (test_resolve_variable_matches_a_relational_index_suffix)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:113 (test_resolve_variable_raises_for_no_match)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:128 (test_resolve_variable_raises_for_ambiguous_suffix)` (+8 more)

#### `RelationalCausalCircuit.ground`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:L99-L147`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py#L99-L147) (49 LOC)

```python
def ground(self, relational_probabilistic_circuit: RelationalProbabilisticCircuit, query: Match, causal_variables: list[Variable], effect_variables: list[Variable], adjustment_variables: list[Variable] | None=None, grounding_mode: GroundingMode=GroundingMode.SAMPLED, trim_to_registered_variables: bool=False) -> CausalCircuit[GroundableCircuit]
```

**Explanation:** Convenience wrapper that grounds `relational_probabilistic_circuit` for an EQL `Match` query using `grounding_mode` (`GroundingMode.SAMPLED` by default, or `GroundingMode.EXACT`) and immediately passes the resulting circuit to `from_grounded_circuit` to build and verify a `CausalCircuit`. Propagates `SupportDeterminismVerificationResult` if the grounded circuit violates support determinism over `causal_variables`; currently invoked only in tests (`TEST_ONLY`).

**Contract (Docstring):** Ground a relational circuit for a query and wrap it as a `CausalCircuit`.

Convenience wrapper combining `RelationalProbabilisticCircuit.ground` with
`from_grounded_circuit`; call them separately to build a `CausalCircuit`
from a circuit that is already grounded.

**Parameters:**
- `relational_probabilistic_circuit`: `RelationalProbabilisticCircuit` — The fitted relational circuit to ground.
- `query`: `Match` — The grounding query.
- `causal_variables`: `list[Variable]` — Already-resolved cause variables to register. If you only have a name, ground `relational_probabilistic_circuit` for the same query yourself first, resolve the name against that circuit (see `resolve_variable`), and pass the result here -- a Variable's name identifies it regardless of which grounding produced it.
- `effect_variables`: `list[Variable]` — Effect variables to register, same format.
- `adjustment_variables`: `list[Variable] | None` = `None` — Backdoor-adjustment variables to register, same format. Defaults to none.
- `grounding_mode`: `GroundingMode` = `GroundingMode.SAMPLED` — How to represent aggregation latents the query leaves undetermined. Defaults to `GroundingMode.SAMPLED`, which always succeeds; `GroundingMode.EXACT` gives reproducible, domain-covering regions but raises if its precondition isn't met. See `krrood.probabilistic_models.probabilistic_circuit.relational.relational_probabilistic_circuit.GroundingMode`.
- `trim_to_registered_variables`: `bool` = `False` — See `from_grounded_circuit`.

**Returns:** `CausalCircuit[GroundableCircuit]` — A verified, support-deterministic `CausalCircuit` over the grounded circuit.

**Implementation Details:**
- Key calls: `self.from_grounded_circuit`, `relational_probabilistic_circuit.ground`
- Raises: `SupportDeterminismVerificationResult` (If the grounded circuit is not support-deterministic for `causal_variables`.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (66 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 66)
- Test references: `test/krrood_test/test_feature_extraction/test_markov_chain.py:178 (test_ground_with_no_parts_returns_empty_circuit)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:186 (test_ground_single_part_uses_starting_distribution)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:202 (test_ground_three_parts_is_valid)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:221 (test_ground_three_parts_matches_forward_algorithm)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:259 (test_ground_position_probability_matches_forward_marginal)` (+61 more)

#### `RelationalCausalCircuit.from_grounded_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:L149-L209`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py#L149-L209) (61 LOC)

```python
def from_grounded_circuit(self, grounded_circuit: RepresentationType, causal_variables: list[Variable], effect_variables: list[Variable], adjustment_variables: list[Variable] | None=None, trim_to_registered_variables: bool=False) -> CausalCircuit[RepresentationType]
```

**Explanation:** Wraps an already-grounded circuit in a verified `CausalCircuit[RepresentationType]`. When `trim_to_registered_variables` is `True`, first marginalizes `grounded_circuit` via `restrict_to_variables` to the deduplicated union of `causal_variables`, `effect_variables`, and `adjustment_variables` to avoid unnecessary joint-support blowup on unrelated variables. Builds a `MarginalDeterminismTreeNode` from `causal_variables`, checks adjustment complexity with `_warn_if_adjustment_regions_are_expensive`, runs `verify_support_determinism()`, and returns the verified `CausalCircuit`.

**Contract (Docstring):** Wrap an already-grounded circuit as a verified `CausalCircuit`.

Registering causes and effects is a postprocessing step over grounding, not a
distinct way of grounding: any circuit whose undetermined aggregation latents
were retained (the only way `RelationalProbabilisticCircuit.ground` grounds)
can be wrapped this way, whether or not it was built with causal use in mind.

**Parameters:**
- `grounded_circuit`: `RepresentationType` — The grounded circuit to wrap.
- `causal_variables`: `list[Variable]` — Already-resolved cause variables to register. Resolve a name against `grounded_circuit` first (see `resolve_variable`) if you only have one.
- `effect_variables`: `list[Variable]` — Effect variables to register, same format.
- `adjustment_variables`: `list[Variable] | None` = `None` — Backdoor-adjustment variables to register, same format. Defaults to none.
- `trim_to_registered_variables`: `bool` = `False` — Marginalize `grounded_circuit` down to exactly the union of `causal_variables`, `effect_variables` and `adjustment_variables` before registering it, discarding every other variable grounding retained. Every check and query this class runs afterward reads only those variables, so the discarded ones cannot change the result -- marginalizing to a set that includes all of them is exact, not an approximation. It matters for cost, not correctness: on a class circuit fitted over many unrelated scalar and exchangeable variables, the joint support `verify_support_determinism` and `backdoor_adjustment` compute grows with all of them, not just the ones actually queried, so trimming first keeps that cost down to the registered variables alone. Defaults to `False`, preserving every variable grounding retained.

**Returns:** `CausalCircuit[RepresentationType]` — A verified, support-deterministic `CausalCircuit` over `grounded_circuit` (or its trim, if requested).

**Implementation Details:**
- Key calls: `causal_circuit.verify_support_determinism`, `self._warn_if_adjustment_regions_are_expensive`, `CausalCircuit.from_probabilistic_circuit`, `MarginalDeterminismTreeNode.from_variable_order`, `list`, `dict.fromkeys`, `grounded_circuit.restrict_to_variables`
- Raises: `SupportDeterminismVerificationResult` (If `grounded_circuit` is not support-deterministic for `causal_variables`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:204 (RelationalCircuitRegistry._as_causal_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:141 (RelationalCausalCircuit.ground)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:374 (test_verify_support_determinism_survives_a_stratified_partitions_own_further_splits)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:551 (test_sampled_grounding_gives_every_stratum_its_own_latent_value)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:607 (_part_attribute_causal_circuit)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:703 (_wrapped_in_both_circuit_types)`, `test/krrood_test/test_feature_extraction/test_relational_causal_circuit.py:702 (_wrapped_in_both_circuit_types)` (+2 more)

#### `RelationalCausalCircuit._warn_if_adjustment_regions_are_expensive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:L211-L242`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py#L211-L242) (32 LOC)

```python
def _warn_if_adjustment_regions_are_expensive(self, causal_circuit: CausalCircuit, adjustment_variables: list[Variable]) -> None
```

**Explanation:** Emits a warning through the module logger when `adjustment_variables` contains at least two variables and the Cartesian product of their disjoint region counts (`math.prod(causal_circuit.number_of_regions_of(v) ...)`) exceeds `adjustment_region_count_warning_threshold` (default 1000). Alerts callers before `CausalCircuit.backdoor_adjustment` enumerates a potentially huge adjustment stratum grid.

**Contract (Docstring):** Warn when the Cartesian product of the regions of `adjustment_variables`,
which `CausalCircuit.backdoor_adjustment` sums over, is expensive. The warning
reads the circuit's region counts, so it flags an expensive set however the
circuit was grounded.

**Parameters:**
- `causal_circuit`: `CausalCircuit` — The causal circuit to read the region counts from.
- `adjustment_variables`: `list[Variable]` — The resolved adjustment variables.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.warning`, `', '.join`, `' x '.join`, `str`, `math.prod`, `causal_circuit.number_of_regions_of`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:205 (RelationalCausalCircuit.from_grounded_circuit)`
