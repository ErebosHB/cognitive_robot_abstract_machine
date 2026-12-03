[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.relational.markov_chain`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py) (259 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 11 total functions/methods (9 active, 1 test-only, 1 unreferenced)

## Overview

Implements `MarkovChainDistributionTemplate`, a `RelationalDistributionTemplate` subclass that grounds a sequential list of EQL `Match` parts into a rustworkx `ProbabilisticCircuit` representing a hidden Markov model. Validates state-domain consistency between `starting_distribution` (`SymbolicDistribution`) and `transition_model` (`MultinomialDistribution`), mounts one renamed emission subcircuit per position, and rewires the chain backward from the final step into a joint observation circuit with hidden states marginalized out.

> **Module docstring:** A relational, EQL-grounded template for hidden Markov models expressed as probabilistic
circuits.

## Contents

- **Classes:** [`MarkovChainDistributionTemplate`](#class-markovchaindistributiontemplate) (11 methods)

## Classes

### Class `MarkovChainDistributionTemplate`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L36-L259`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L36-L259) | **Bases:** `RelationalDistributionTemplate` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 3 test

A fitted distribution template for one sequential relation: one grounded circuit per
position, chained into a hidden Markov model. The children of the root
`krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.SumUnit` of each copy are the hidden states at that
position, and `root.subcircuits[s]` is `P(observation | state = s)`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `starting_distribution` | `SymbolicDistribution` | *(required)* | Distribution over the chain's hidden state for the first grounded part. Its `variable`'s domain enumerates the hidden states as `0, 1, ..., K - 1` (`K` = number of hidden states), the same indices `root.subcircuits` uses. |
| `transition_model` | `MultinomialDistribution` | *(required)* | Joint table over `(state, next_state)` pairs, row-stochastic given `state`; applied between every consecutive pair of grounded parts.  Both of its variables' domains must match `starting_distribution`'s. |

#### `MarkovChainDistributionTemplate.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L59-L66`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L59-L66) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates at construction time that `transition_model` is a joint distribution over two variables whose domains both equal `starting_distribution.variable.domain`. Raises `ShapeMismatchError` with the actual and expected domain tuples if the transition table's variable domains do not match the hidden-state domain.

**Implementation Details:**
- Key calls: `ShapeMismatchError`, `tuple`
- Raises: `ShapeMismatchError`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MarkovChainDistributionTemplate._state_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L69-L70`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L69-L70) (2 LOC)

```python
@property
def _state_count(self) -> int
```

**Explanation:** Returns the number of discrete hidden states `K` in the Markov chain by reading `len(self.starting_distribution.variable.domain.simple_sets)`. Used throughout sequence grounding and backward HMM construction to validate emission branch counts and iterate over state indices `0..K-1`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:98 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:97 (MarkovChainDistributionTemplate.ground)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:225 (MarkovChainDistributionTemplate._continuation_given_state_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:251 (MarkovChainDistributionTemplate._joint_of_emission_and_transition)`

#### `MarkovChainDistributionTemplate._starting_probability`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L72-L73`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L72-L73) (2 LOC)

```python
def _starting_probability(self, state: int) -> float
```

**Explanation:** Looks up the initial probability `P(state_0 = state)` from `self.starting_distribution.probabilities[hash(state)]`. Used when weighting the root `SumUnit` branches of the grounded hidden Markov chain circuit.

**Parameters:**
- `state`: `int`

**Returns:** `float`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:195 (MarkovChainDistributionTemplate._point_root_at_hidden_markov_chain)`

#### `MarkovChainDistributionTemplate._transition_probability`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L75-L76`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L75-L76) (2 LOC)

```python
def _transition_probability(self, state: int, next_state: int) -> float
```

**Explanation:** Looks up the state transition probability `P(state_{t+1} = next_state | state_t = state)` directly from `self.transition_model.probabilities[state, next_state]`. Used by `_joint_of_emission_and_transition` to assign log-weights to transition `SumUnit` edges.

**Parameters:**
- `state`: `int`
- `next_state`: `int`

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:254 (MarkovChainDistributionTemplate._joint_of_emission_and_transition)`

#### `MarkovChainDistributionTemplate.ground`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L78-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L78-L110) (33 LOC)

```python
def ground(self, parts_to_ground: list[Match]) -> ProbabilisticCircuit
```

**Explanation:** Grounds a sequence of EQL `Match` query parts into a single rustworkx `ProbabilisticCircuit` encoding a hidden Markov model over the sequence observations (returning an empty `ProbabilisticCircuit` for an empty sequence). Grounds, prefixes, and mounts each position's template circuit, verifies that the emission root has `_state_count` children (`ShapeMismatchError` otherwise), snapshots each position's state-conditioned emission subcircuits prior to mutation, rewires `roots[0]` into the full backward-chained HMM via `_point_root_at_hidden_markov_chain`, and cleans up via `remove_unreachable_nodes` and `simplify`. Currently exercised only in tests (`TEST_ONLY`).

**Contract (Docstring):** Ground one copy of the template per part and chain them into a hidden Markov
model.

**Parameters:**
- `parts_to_ground`: `list[Match]` — The query parts, one per position in the sequence, in sequence order.

**Returns:** `ProbabilisticCircuit` — A circuit over all variables implied by the query, with the per- position hidden states marginalized out. Empty if `parts_to_ground` is.

**Implementation Details:**
- Key calls: `result.simplify`, `result.remove_unreachable_nodes`, `self._point_root_at_hidden_markov_chain`, `list`, `len`, `ShapeMismatchError`, `self._ground_and_mount_part`, `enumerate`, `ProbabilisticCircuit`
- Raises: `ShapeMismatchError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (61 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 61)
- Test references: `test/krrood_test/test_feature_extraction/test_markov_chain.py:178 (test_ground_with_no_parts_returns_empty_circuit)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:186 (test_ground_single_part_uses_starting_distribution)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:202 (test_ground_three_parts_is_valid)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:221 (test_ground_three_parts_matches_forward_algorithm)`, `test/krrood_test/test_feature_extraction/test_markov_chain.py:259 (test_ground_position_probability_matches_forward_marginal)` (+56 more)

#### `MarkovChainDistributionTemplate._ground_and_rename_part`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L113-L133`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L113-L133) (21 LOC)

```python
@staticmethod
def _ground_and_rename_part(template_distribution: RelationalProbabilisticCircuit, part: Match, index: int, excluded_variables: list) -> ProbabilisticCircuit
```

**Explanation:** Ground one part and rename its variables under its namespace prefix.

**Parameters:**
- `template_distribution`: `RelationalProbabilisticCircuit` — The fitted circuit grounded once per part.
- `part`: `Match` — The query part being grounded.
- `index`: `int` — Position of the part in its parent list; used as fallback prefix when `part` does not carry a symbolic variable.
- `excluded_variables`: `list` — Variables left unrenamed, e.g. latent variables shared with a parent circuit.

**Returns:** `ProbabilisticCircuit` — A self-contained circuit ready to be mounted into a parent circuit.

**Implementation Details:**
- Key calls: `part_circuit.rename_variables_with_prefix`, `MarkovChainDistributionTemplate._prefix_for_part`, `template_distribution.ground`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:162 (MarkovChainDistributionTemplate._ground_and_mount_part)`

#### `MarkovChainDistributionTemplate._mount_part`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L136-L148`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L136-L148) (13 LOC)

```python
@staticmethod
def _mount_part(result: ProbabilisticCircuit, part_circuit: ProbabilisticCircuit) -> Unit
```

**Explanation:** Mount an already-grounded, already-renamed part circuit into `result`.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The circuit `part_circuit` is mounted into.
- `part_circuit`: `ProbabilisticCircuit` — A self-contained circuit for one grounded part.

**Returns:** `Unit` — The root of the mounted part, owned by `result`.

**Implementation Details:**
- Key calls: `result.mount`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:165 (MarkovChainDistributionTemplate._ground_and_mount_part)`

#### `MarkovChainDistributionTemplate._ground_and_mount_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L150-L165`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L150-L165) (16 LOC)

```python
def _ground_and_mount_part(self, result: ProbabilisticCircuit, index: int, part: Match)
```

**Explanation:** Ground one part of the sequence and mount it into `result`.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The circuit the grounded part is mounted into.
- `index`: `int` — Position of the part in the sequence; used as fallback prefix when `part` does not carry a symbolic variable.
- `part`: `Match` — The query part being grounded.

**Returns:** The root of the mounted part, owned by `result`.

**Implementation Details:**
- Key calls: `self._mount_part`, `self._ground_and_rename_part`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:93 (MarkovChainDistributionTemplate.ground)`

#### `MarkovChainDistributionTemplate._point_root_at_hidden_markov_chain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L167-L196`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L167-L196) (30 LOC)

```python
def _point_root_at_hidden_markov_chain(self, result: ProbabilisticCircuit, first_root: SumUnit, emission_given_state: list) -> None
```

**Explanation:** Constructs the hidden Markov chain DAG in `result` by backward dynamic programming from the last sequence position `T-1` down to `0`, starting from `emission_given_state[-1]` and iteratively calling `_continuation_given_state_at`. Once full continuations for position 0 are built, disconnects `first_root`'s original emission edges and reconnects `first_root` to each state's continuation weighted by `np.log(self._starting_probability(state))`.

**Contract (Docstring):** Rebuild `first_root`'s edges so it becomes the root of the whole chain, from the last
position back to the first: each position pairs its emission with the sum of the next
position's continuations, weighted by `transition_model`, and `first_root`
weights the whole continuations by `starting_distribution`.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The circuit every new node is added to.
- `first_root`: `SumUnit` — The mounted root of the first grounded part; ends up as the root of the whole chain.
- `emission_given_state`: `list` — `emission_given_state[t][s]` is `P(observation_t | state_t = s)`, read once before any mutation.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `result.remove_edge`, `first_root.add_subcircuit`, `np.log`, `self._starting_probability`, `reversed`, `range`, `len`, `self._continuation_given_state_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:106 (MarkovChainDistributionTemplate.ground)`

#### `MarkovChainDistributionTemplate._continuation_given_state_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L198-L226`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L198-L226) (29 LOC)

```python
def _continuation_given_state_at(self, result: ProbabilisticCircuit, position: int, next_continuation_given_state: list, emission_given_state: list) -> list
```

**Explanation:** Builds the list of `K` subcircuits representing `P(observation_position, ..., observation_{T-1} | state_position = s)` for every hidden state `s` in `0.._state_count - 1`. Delegates each state's construction to `_joint_of_emission_and_transition`, sharing the already-built `next_continuation_given_state` subcircuits across all predecessor states to keep circuit size linear in sequence length.

**Contract (Docstring):** Build `P(observation_position, ..., observation_{T-1} | state_position = s)`
for every state `s`, from the next position's already-built continuations.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The circuit every new node is added to.
- `position`: `int` — The position this continuation is built for.
- `next_continuation_given_state`: `list` — Position `position + 1`'s already-built continuations, indexed by state.
- `emission_given_state`: `list` — `emission_given_state[t][s]` is `P(observation_t | state_t = s)`.

**Returns:** `list` — The new continuations for `position`, indexed by state.

**Implementation Details:**
- Key calls: `self._joint_of_emission_and_transition`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:187 (MarkovChainDistributionTemplate._point_root_at_hidden_markov_chain)`

#### `MarkovChainDistributionTemplate._joint_of_emission_and_transition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L228-L259`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py#L228-L259) (32 LOC)

```python
def _joint_of_emission_and_transition(self, result: ProbabilisticCircuit, position: int, state: int, next_continuation_given_state: list, emission_given_state: list) -> ProductUnit
```

**Explanation:** Builds one state-conditioned continuation `ProductUnit` at `position` for `state` inside `result`. Creates a `SumUnit` summing over `next_continuation_given_state[next_state]` with edge log-weights `np.log(self._transition_probability(state, next_state))`, then multiplies `emission_given_state[position][state]` with that transition `SumUnit` under a new `ProductUnit`.

**Contract (Docstring):** Build `P(observation_position, ..., observation_{T-1} | state_position = state)`:
the current position's own emission, paired with a sum over the next state of
its continuation weighted by the transition probability.

**Parameters:**
- `result`: `ProbabilisticCircuit` — The circuit every new node is added to.
- `position`: `int` — The position this joint is built for.
- `state`: `int` — The state of `position` this joint is conditioned on.
- `next_continuation_given_state`: `list` — Position `position + 1`'s already-built continuations, indexed by state.
- `emission_given_state`: `list` — `emission_given_state[t][s]` is `P(observation_t | state_t = s)`.

**Returns:** `ProductUnit` — The joint's root.

**Implementation Details:**
- Key calls: `joint.add_subcircuit`, `ProductUnit`, `range`, `transition.add_subcircuit`, `np.log`, `self._transition_probability`, `SumUnit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:218 (MarkovChainDistributionTemplate._continuation_given_state_at)`
