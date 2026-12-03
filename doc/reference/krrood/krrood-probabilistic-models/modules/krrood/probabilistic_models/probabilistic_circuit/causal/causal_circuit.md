[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py) (1081 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 32 total functions/methods (30 active, 2 test-only, 0 unreferenced)

## Overview

Implements exact interventional inference and support-determinism verification over any `ProbabilisticCircuitRepresentation` via `CausalCircuit[RepresentationType]`. Defines `MarginalDeterminismTreeNode` (an `anytree.NodeMixin` variable hierarchy encoding Q-determinism constraints), `SupportRegion` (event-probability pairs), and `FailureDiagnosisResult` (tabulated anomaly attribution for numeric causes). Supports representation-agnostic backdoor adjustment (`P(effect | do(cause))` with optional confounding adjustment sets `Z`) by partitioning supports into atomic disjoint regions and composing truncated/marginalized branches via `product_of` and `mixture_of`, and powers causal reasoning experiments such as `experiments/causal_reasoning/mutagenesis`.

> **Module docstring:** Circuits that answer interventional queries, and the checks that make them valid to.

## Contents

- **Classes:** [`MarginalDeterminismTreeNode`](#class-marginaldeterminismtreenode) (5 methods), [`FailureDiagnosisResult`](#class-failurediagnosisresult) (1 methods), [`SupportRegion`](#class-supportregion) (0 methods), [`CausalCircuit`](#class-causalcircuit) (26 methods)

## Classes

### Class `MarginalDeterminismTreeNode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L43-L168`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L43-L168) | **Bases:** `NodeMixin` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 31 test

One node of a Marginal Determinism Variable Tree.

Each node carries the Variable objects in its subtree and a query_set specifying
which Variables the mixtures at this level must be support-deterministic over.
Support determinism enables polytime backdoor adjustment.

Inherits from anytree.NodeMixin, which provides parent / children management,
is_leaf and is_root properties, and PreOrderIter / findall traversal utilities.

Build using MarginalDeterminismTreeNode.from_variable_order() rather than
constructing nodes manually.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `set[Variable]` | *(required)* | All Variables in this node's subtree. |
| `query_set` | `set[Variable]` | `field(default=None)` | Variables for which the mixtures at this level must be support-deterministic.  Defaults to an empty set. |
| `parent_node` | `MarginalDeterminismTreeNode \| None` | `field(default=None)` | Parent node supplied at construction.  Consumed by __post_init__ to wire the tree. Named parent_node so it does not shadow NodeMixin's parent descriptor. |

#### `MarginalDeterminismTreeNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L81-L85`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L81-L85) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes the `anytree.NodeMixin` state after dataclass field assignment on `MarginalDeterminismTreeNode`. Normalizes `query_set` from `None` to an empty `set` and assigns `self.parent = self.parent_node` so the `parent_node` constructor argument wires the node into the anytree hierarchy without shadowing `NodeMixin.parent`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.parent`, `self.query_set`
- Key calls: `set`, `NodeMixin.__init__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MarginalDeterminismTreeNode.find_node_for_variable`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L87-L101`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L87-L101) (15 LOC)

```python
def find_node_for_variable(self, variable: Variable) -> MarginalDeterminismTreeNode | None
```

**Explanation:** Return the shallowest node whose query_set contains variable, or None.

**Parameters:**
- `variable`: `Variable` — The Variable to search for.

**Returns:** `MarginalDeterminismTreeNode | None` — The shallowest matching node, or None if not found.

**Implementation Details:**
- Key calls: `findall`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:123 (test_the_shallowest_node_querying_a_variable_is_found)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:124 (test_the_shallowest_node_querying_a_variable_is_found)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:126 (test_the_shallowest_node_querying_a_variable_is_found)`

#### `MarginalDeterminismTreeNode.all_query_sets`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L103-L109`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L103-L109) (7 LOC)

```python
def all_query_sets(self) -> list[set[Variable]]
```

**Explanation:** Return all non-empty query_sets in pre-order (depth-first) order.

**Returns:** `list[set[Variable]]` — List of non-empty query_sets in pre-order traversal sequence.

**Implementation Details:**
- Key calls: `PreOrderIter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:473 (CausalCircuit.verify_support_determinism)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:130 (test_all_query_sets_are_listed_in_preorder)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:135 (test_an_empty_query_set_is_not_listed)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:149 (test_every_cause_and_no_effect_is_queried)`

#### `MarginalDeterminismTreeNode.from_variable_order`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L112-L131`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L112-L131) (20 LOC)

```python
@classmethod
def from_variable_order(cls, causal_variables: list[Variable], causal_priority_order: list[Variable] | None=None) -> MarginalDeterminismTreeNode
```

**Explanation:** Build a Marginal Determinism Variable Tree over the cause variables, in priority
order.

**Parameters:**
- `causal_variables`: `list[Variable]` — All input Variables that causally affect the outcome.
- `causal_priority_order`: `list[Variable] | None` = `None` — Ordering of cause Variables from most to least important. Defaults to causal_variables order if None.

**Returns:** `MarginalDeterminismTreeNode` — The root of the tree.

**Implementation Details:**
- Key calls: `cls._build_subtree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 16)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:138 (TrialModel.causal_registry)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:201 (RelationalCausalCircuit.from_grounded_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:55 (causal_circuit_of)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:139 (test_the_root_of_a_variable_order_queries_its_first_variable)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:142 (test_the_root_of_a_variable_order_queries_its_first_variable)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:148 (test_every_cause_and_no_effect_is_queried)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:197 (causal_circuit_of)` (+11 more)

#### `MarginalDeterminismTreeNode._build_subtree`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L134-L168`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L134-L168) (35 LOC)

```python
@classmethod
def _build_subtree(cls, ordered: list[Variable], parent: MarginalDeterminismTreeNode | None) -> MarginalDeterminismTreeNode
```

**Explanation:** Recursively constructs a binary `MarginalDeterminismTreeNode` hierarchy from a priority-ordered list of cause `Variable` objects. Base cases return an empty node for zero variables or a singleton leaf for one variable; for multiple variables, the highest-priority `primary` variable becomes the current node's `query_set`, the remaining variables are bisected at `len(remaining) // 2`, and `primary` is prepended to the left child's list so its determinism constraint propagates downward.

**Contract (Docstring):** Recursively build a subtree from an ordered list of Variables.

The first Variable becomes the query_set at this level; the remainder are split
evenly between left and right children, with the primary Variable repeated in
the left child to propagate its determinism constraint.

**Parameters:**
- `ordered`: `list[Variable]` — Variables in priority order, highest priority first.
- `parent`: `MarginalDeterminismTreeNode | None` — Parent node to attach this subtree to. None for the root.

**Returns:** `MarginalDeterminismTreeNode` — The root node of the constructed subtree.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls._build_subtree`, `cls`, `set`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:131 (MarginalDeterminismTreeNode.from_variable_order)`

### Class `FailureDiagnosisResult`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L172-L273`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L172-L273) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Result of identifying which cause Variable is most responsible for an observed
outcome falling outside the training distribution.

interventional_probability_at_failure is P(cause in training support at the observed
value), evaluated in the joint (cause, effect) interventional circuit. Zero means
the observed value lies entirely outside the training distribution — the most
unambiguous signal that this Variable is the primary cause of the unexpected
outcome.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `primary_cause_variable` | `Variable` | *(required)* | The cause Variable with the lowest interventional probability at its observed value. |
| `actual_value` | `float` | *(required)* | The observed value of the primary cause Variable. |
| `interventional_probability_at_failure` | `float` | *(required)* | P(cause in training support at observed value) from the interventional circuit.  Zero indicates the observed value lies entirely outside the training distribution. |
| `recommended_region` | `Event \| None` | *(required)* | The cause support region with the highest interventional probability, as a composite set event.  None if no regions were found. The caller can derive a point recommendation from region.simple_sets[0][cause_variable]. |
| `interventional_probability_at_recommendation` | `float` | *(required)* | Interventional probability of the recommended region. |
| `all_variable_results` | `dict[Variable, dict[str, Any]]` | *(required)* | Per-variable diagnosis results keyed by Variable.  Each entry contains actual_value, interventional_probability, and recommended_region. |

#### `FailureDiagnosisResult.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L223-L273`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L223-L273) (51 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a `FailureDiagnosisResult` into a human-readable two-section plain-text report rendered with `tabulate`. Extracts the `[lower, upper]` bounds of `recommended_region` for `primary_cause_variable` (handling both composite interval sets and single intervals, or `'None'` when absent) for the summary header, then tabulates every diagnosed variable's observed value and interventional probability while annotating the primary cause with `<- PRIMARY`.

**Contract (Docstring):** Format the diagnosis as a two-section plain-text table.

The header section shows the primary cause variable, its observed value, the
interventional probability at that value, the recommended region as a [lower,
upper] interval, and the interventional probability at the recommendation. The
all-variables section lists every diagnosed cause variable with its observed
value and interventional probability, marking the primary cause.

**Returns:** `str` — Multi-line tabulated string suitable for console output.

**Implementation Details:**
- Key calls: `tabulate`, `self.all_variable_results.items`, `hasattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SupportRegion`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L277-L291`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L277-L291) | **Decorators:** `@dataclass` | **Class references:** 15 prod, 6 test

One support region of a variable (or several jointly), with its probability under
the circuit it was extracted from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `event` | `Event` | *(required)* | The region, as a composite-set event over the variable(s) it was extracted for. |
| `probability` | `float` | *(required)* | The region's probability under the circuit it was extracted from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CausalCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L295-L1081`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L295-L1081) | **Bases:** `Generic[RepresentationType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 18 prod, 50 test

A circuit that answers what the effect's distribution becomes when the cause is
intervened on.

The interventional circuit comes back in the representation the circuit was read
from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `probabilistic_circuit` | `RepresentationType` | *(required)* | The fitted circuit that encodes the joint distribution over all variables. |
| `marginal_determinism_tree` | `MarginalDeterminismTreeNode` | *(required)* | Tree encoding which Variables the mixtures must be support-deterministic over. |
| `causal_variables` | `list[Variable]` | *(required)* | Ordered list of cause Variables registered at construction time. |
| `effect_variables` | `list[Variable]` | *(required)* | Ordered list of effect Variables registered at construction time. |

#### `CausalCircuit.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L324-L326`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L324-L326) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Normalizes `causal_variables` and `effect_variables` into fresh Python `list` instances during `CausalCircuit` initialization. Defensively copying caller-provided iterables prevents external mutation of the registered cause/effect orderings after construction.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.causal_variables`, `self.effect_variables`
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CausalCircuit.from_probabilistic_circuit`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L329-L347`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L329-L347) (19 LOC)

```python
@classmethod
def from_probabilistic_circuit(cls, circuit: RepresentationType, marginal_determinism_tree: MarginalDeterminismTreeNode, causal_variables: list[Variable], effect_variables: list[Variable]) -> CausalCircuit[RepresentationType]
```

**Explanation:** Construct a CausalCircuit from an existing circuit without retraining.

**Parameters:**
- `circuit`: `RepresentationType` — A fitted circuit over all causal and effect variables.
- `marginal_determinism_tree`: `MarginalDeterminismTreeNode` — Tree encoding support-determinism constraints.
- `causal_variables`: `list[Variable]` — Ordered list of cause Variables.
- `effect_variables`: `list[Variable]` — Ordered list of effect Variables.

**Returns:** `CausalCircuit[RepresentationType]` — A new CausalCircuit wrapping the provided circuit and tree.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 14)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:136 (TrialModel.causal_registry)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:202 (RelationalCausalCircuit.from_grounded_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:53 (causal_circuit_of)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:227 (test_a_query_variable_absent_from_the_circuit_is_a_named_violation)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:195 (causal_circuit_of)`, `test/krrood_probabilistic_models_test/test_causal/test_cause_regions.py:95 (regions)`, `test/krrood_probabilistic_models_test/test_causal/test_cause_regions.py:181 (two_equally_weighted_regions)` (+9 more)

#### `CausalCircuit._check_query_variables_exist`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L349-L369`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L349-L369) (21 LOC)

```python
def _check_query_variables_exist(self, all_query_variables: set[Variable]) -> list[MissingQueryVariableViolation]
```

**Explanation:** Check that every Variable in every query_set exists in the circuit.

**Parameters:**
- `all_query_variables`: `set[Variable]` — Union of all Variables across all query_sets.

**Returns:** `list[MissingQueryVariableViolation]` — List of violations, empty if all Variables are present.

**Implementation Details:**
- Key calls: `MissingQueryVariableViolation`, `list`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:479 (CausalCircuit.verify_support_determinism)`

#### `CausalCircuit._check_mixtures_normalized`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L371-L383`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L371-L383) (13 LOC)

```python
def _check_mixtures_normalized(self) -> list[UnnormalizedMixtureViolation]
```

**Explanation:** Check that the log-weights of every mixture sum to log(1).

**Returns:** `list[UnnormalizedMixtureViolation]` — List of violations, empty if all mixtures are normalised.

**Implementation Details:**
- Key calls: `UnnormalizedMixtureViolation`, `self.probabilistic_circuit.unnormalized_mixtures`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:489 (CausalCircuit.verify_support_determinism)`

#### `CausalCircuit._components_split_on_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L386-L399`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L386-L399) (14 LOC)

```python
@staticmethod
def _components_split_on_variable(component_supports: list[Event]) -> bool
```

**Explanation:** Whether the mixture splits on the query Variable, which it does as soon as its
components differ in their support there, disjointly or not.

**Parameters:**
- `component_supports`: `list[Event]` — Support events, one per component of the mixture.

**Returns:** `bool` — True if any two supports differ.

**Implementation Details:**
- Key calls: `any`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:432 (CausalCircuit._check_mixture_for_variable)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:267 (test_fewer_than_two_children_do_not_split)`

#### `CausalCircuit._overlapping_pair_exists`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L402-L416`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L402-L416) (15 LOC)

```python
@staticmethod
def _overlapping_pair_exists(component_supports: list[Event]) -> bool
```

**Explanation:** Return True if any pair of component supports intersects in more than a
boundary.

Two continuous regions that only touch at an endpoint, as neighbouring leaves of
a fitted tree do, intersect in a set of size zero and do not overlap.

**Parameters:**
- `component_supports`: `list[Event]` — Support events, one per component of the mixture.

**Returns:** `bool` — True if any pair overlaps.

**Implementation Details:**
- Key calls: `any`, `first.intersection_with`, `itertools.combinations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:434 (CausalCircuit._check_mixture_for_variable)`

#### `CausalCircuit._check_mixture_for_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L418-L439`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L418-L439) (22 LOC)

```python
def _check_mixture_for_variable(self, mixture: MixtureOverVariable) -> OverlappingComponentsViolation | None
```

**Explanation:** Check a single mixture for disjoint components, given each component's support
already restricted to one query Variable.

Returns a violation if the mixture splits on the variable but has at least one
overlapping pair of components. Returns None if the mixture does not split on
the variable, or if all splitting components are pairwise disjoint.

**Parameters:**
- `mixture`: `MixtureOverVariable` — The mixture, seen through the query Variable being checked.

**Returns:** `OverlappingComponentsViolation | None` — A violation if overlapping components are detected, else None.

**Implementation Details:**
- Key calls: `self._overlapping_pair_exists`, `OverlappingComponentsViolation`, `self._components_split_on_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:452 (CausalCircuit._check_support_disjointness)`

#### `CausalCircuit._check_support_disjointness`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L441-L457`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L441-L457) (17 LOC)

```python
def _check_support_disjointness(self, all_query_variables: set[Variable]) -> list[OverlappingComponentsViolation]
```

**Explanation:** Check that for each declared query Variable, no mixture that splits on that
Variable has components with overlapping support.

**Parameters:**
- `all_query_variables`: `set[Variable]` — Union of all Variables across all query_sets.

**Returns:** `list[OverlappingComponentsViolation]` — List of violations, empty if all split nodes are support-disjoint.

**Implementation Details:**
- Key calls: `self._check_mixture_for_variable`, `self.probabilistic_circuit.mixtures_over`, `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:490 (CausalCircuit.verify_support_determinism)`

#### `CausalCircuit.verify_support_determinism`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L459-L500`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L459-L500) (42 LOC)

```python
def verify_support_determinism(self) -> SupportDeterminismVerificationResult
```

**Explanation:** Runs the three-stage Q-determinism validation required for tractable backdoor adjustment against `marginal_determinism_tree`. First checks that every variable appearing in `marginal_determinism_tree.all_query_sets()` exists in `probabilistic_circuit.variables` and raises a failing `SupportDeterminismVerificationResult` immediately if any are missing (since later marginalization requires all variables). Then collects any `UnnormalizedMixtureViolation` and `OverlappingComponentsViolation` findings across the circuit, returning the passing `SupportDeterminismVerificationResult` or raising it with all collected violations on failure.

**Contract (Docstring):** Verify support determinism of the circuit against the Marginal Determinism
Variable Tree. Runs three checks in order — variable existence, mixture
normalization, and pairwise support disjointness for all declared query
Variables. Returns early after Check 1 if any Variables are missing, since
Variable objects are required for marginalisation in Check 3.

**Returns:** `SupportDeterminismVerificationResult` — SupportDeterminismVerificationResult when all checks pass.

**Implementation Details:**
- Key calls: `SupportDeterminismVerificationResult`, `len`, `list`, `self._check_support_disjointness`, `self._check_mixtures_normalized`, `self._check_query_variables_exist`, `self.marginal_determinism_tree.all_query_sets`
- Raises: `SupportDeterminismVerificationResult` (Containing all collected violations when any check fails. Raising the result rather than a separate exception type keeps all diagnostic information — violation list, checked query sets, circuit variables — in one object.); `result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:208 (RelationalCausalCircuit.from_grounded_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:217 (test_a_support_deterministic_circuit_passes)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:234 (test_a_query_variable_absent_from_the_circuit_is_a_named_violation)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:242 (test_an_unnormalized_sum_unit_is_a_log_weight_violation)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:255 (test_components_overlapping_without_a_disjoint_pair_fail)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:274 (test_both_circuit_types_pass_the_same_circuit)` (+6 more)

#### `CausalCircuit.backdoor_adjustment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L502-L544`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L502-L544) (43 LOC)

```python
def backdoor_adjustment(self, cause_variable: Variable, effect_variable: Variable, adjustment_variables: list[Variable]=None) -> RepresentationType
```

**Explanation:** Computes the joint interventional distribution `P(cause, effect | do(cause))` as a new circuit of the same `RepresentationType` as `self.probabilistic_circuit`. Validates that `cause_variable` is registered in `causal_variables` and `effect_variable` is registered in `effect_variables` (raising `UnregisteredVariableError` otherwise), defaults `adjustment_variables` from `None` to `[]`, and delegates construction of the adjusted mixture-of-products circuit to `_interventional_circuit`.

**Contract (Docstring):** Compute P(effect | do(cause)) as a new circuit of the same type.

With empty adjustment set:
    P(effect | do(cause=v)) = P(effect | cause=v)

With non-empty adjustment set Z:
    P(effect | do(cause=v)) = sum_z P(effect | cause=v, Z=z) * P(Z=z)

The output encodes the joint P(effect, cause) — probability(),
marginal(), and sample() all work on the returned circuit.

**Parameters:**
- `cause_variable`: `Variable` — A registered cause Variable.
- `effect_variable`: `Variable` — A registered effect Variable.
- `adjustment_variables`: `list[Variable]` = `None` — Variables to adjust for. Empty list performs no adjustment. Defaults to None, treated as empty.

**Returns:** `RepresentationType` — Joint interventional circuit over (cause, effect).

**Implementation Details:**
- Key calls: `self._interventional_circuit`, `UnregisteredVariableError`
- Raises: `EmptyInterventionalCircuitError` (If no cause region has an effect distribution to pair with.); `UnregisteredVariableError` (If the cause or the effect Variable was not registered at construction time.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 4, tests: 34)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:596 (ProbabilisticBackend._range_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:859 (ProbabilisticBackend._score_intervention)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:972 (CausalCircuit._diagnose_single_cause_variable)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:302 (test_a_variable_in_an_unregistered_role_is_refused)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:307 (test_the_default_adjustment_is_empty)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:308 (test_the_default_adjustment_is_empty)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:330 (test_the_interventional_distribution_integrates_to_one)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:342 (test_intervening_on_an_independent_cause_keeps_the_marginal_of_the_effect)` (+29 more)

#### `CausalCircuit._circuit_truncated_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L546-L561`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L546-L561) (16 LOC)

```python
def _circuit_truncated_to(self, event: Event) -> RepresentationType | None
```

**Explanation:** Truncate a copy of the wrapped circuit to an event.

**Parameters:**
- `event`: `Event` — The event to truncate to, over some of the circuit's variables.

**Returns:** `RepresentationType | None` — The truncated copy, or None if the event is impossible.

**Implementation Details:**
- Key calls: `copy.deepcopy(self.probabilistic_circuit).log_truncated_in_place`, `copy.deepcopy`, `event.fill_missing_variables_pure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:677 (CausalCircuit._effect_branch_for_cause_region)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:716 (CausalCircuit._effect_branch_adjusted_over)`

#### `CausalCircuit._product_for_cause_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L563-L592`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L563-L592) (30 LOC)

```python
def _product_for_cause_region(self, cause_region: SupportRegion, effect_branch: RepresentationType, cause_marginal_circuit: RepresentationType) -> RepresentationType | None
```

**Explanation:** Constructs one cause-region branch of an interventional circuit by deep-copying `cause_marginal_circuit`, expanding `cause_region.event` to the marginal's variables via `fill_missing_variables_pure`, and truncating in place via `log_truncated_in_place`. Returns `None` if the region has zero mass in the cause marginal; otherwise composes the truncated `cause_branch` with `effect_branch` using `type(self.probabilistic_circuit).product_of` to preserve the underlying circuit representation.

**Contract (Docstring):** Build one branch of the interventional circuit: the cause restricted to its own
region, multiplied by the effect distribution that region implies.

**Parameters:**
- `cause_region`: `SupportRegion` — The cause region this branch stands for.
- `effect_branch`: `RepresentationType` — The effect distribution within the region.
- `cause_marginal_circuit`: `RepresentationType` — Marginal circuit over the cause Variable.

**Returns:** `RepresentationType | None` — The product, or None if the region is empty in the cause marginal.

**Implementation Details:**
- Key calls: `type(self.probabilistic_circuit).product_of`, `type`, `copy.deepcopy(cause_marginal_circuit).log_truncated_in_place`, `copy.deepcopy`, `cause_region.event.fill_missing_variables_pure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:624 (CausalCircuit._interventional_circuit)`

#### `CausalCircuit._interventional_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L594-L639`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L594-L639) (46 LOC)

```python
def _interventional_circuit(self, cause_variable: Variable, effect_variable: Variable, adjustment_variables: list[Variable]) -> RepresentationType
```

**Explanation:** Builds the full joint interventional circuit over `(cause_variable, effect_variable)` by marginalizing a deep copy of `probabilistic_circuit` onto `[cause_variable]` and computing positive-probability `adjustment_partitions`. Iterates over disjoint support regions from `_extract_disjoint_regions_for_variable(cause_variable)`, builds each adjusted or unadjusted `effect_branch` and paired cause-effect product, weights each valid branch by `math.log(cause_region.probability)`, and combines them via `mixture_of`, raising `EmptyInterventionalCircuitError` if no valid branch survives.

**Contract (Docstring):** Compute P(cause, effect | do(cause)): a mixture over the disjoint cause regions,
each a product of the cause marginal restricted to that region with the effect
distribution that region implies.

**Parameters:**
- `cause_variable`: `Variable` — The cause Variable to intervene on.
- `effect_variable`: `Variable` — The effect Variable to compute the distribution over.
- `adjustment_variables`: `list[Variable]` — Variables to adjust for, possibly none.

**Returns:** `RepresentationType` — Joint interventional circuit over (cause, effect).

**Implementation Details:**
- Key calls: `type(self.probabilistic_circuit).mixture_of`, `type`, `EmptyInterventionalCircuitError`, `self._extract_disjoint_regions_for_variable`, `self._effect_branch_for_cause_region`, `self._product_for_cause_region`, `products.append`, `log_weights.append`, `math.log`, `self._adjustment_partitions` (+2 more)
- Raises: `EmptyInterventionalCircuitError` (If no cause region has an effect distribution to pair with.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:542 (CausalCircuit.backdoor_adjustment)`

#### `CausalCircuit._adjustment_partitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L641-L658`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L641-L658) (18 LOC)

```python
def _adjustment_partitions(self, adjustment_variables: list[Variable]) -> list[SupportRegion]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `adjustment_variables`: `list[Variable]` — Variables to adjust for, possibly none.

**Returns:** `list[SupportRegion]` — One region per distinct value combination of the adjustment variables with positive probability -- together they partition the population into disjoint, exhaustive groups. Empty if there is nothing to adjust for.

**Implementation Details:**
- Key calls: `self._extract_leaf_regions_for_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:615 (CausalCircuit._interventional_circuit)`

#### `CausalCircuit._effect_branch_for_cause_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L660-L683`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L660-L683) (24 LOC)

```python
def _effect_branch_for_cause_region(self, cause_region: SupportRegion, effect_variable: Variable, adjustment_partitions: list[SupportRegion]) -> RepresentationType | None
```

**Explanation:** Build the effect side of one branch of the interventional circuit.

**Parameters:**
- `cause_region`: `SupportRegion` — The cause region the branch stands for.
- `effect_variable`: `Variable` — The effect Variable to marginalise onto.
- `adjustment_partitions`: `list[SupportRegion]` — The adjustment partitions, empty when there is nothing to adjust for.

**Returns:** `RepresentationType | None` — The effect distribution within the region, or None if the region is impossible.

**Implementation Details:**
- Key calls: `self._effect_branch_adjusted_over`, `self._circuit_truncated_to`, `truncated.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:619 (CausalCircuit._interventional_circuit)`

#### `CausalCircuit._effect_branch_adjusted_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L685-L724`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L685-L724) (40 LOC)

```python
def _effect_branch_adjusted_over(self, cause_region: SupportRegion, effect_variable: Variable, adjustment_partitions: list[SupportRegion]) -> RepresentationType | None
```

**Explanation:** Computes the backdoor-adjusted effect distribution `sum_z P(effect | cause in region, Z=z) * P(Z=z)` for a single `cause_region`. For each `adjustment_partition`, pads both events to all circuit variables before intersecting (so `intersection_with` retains all variables), truncates a copy of the circuit to the joint event, marginalizes onto `[effect_variable]`, and records `math.log(adjustment_partition.probability)` as the mixture log-weight. Drops empty strata so `mixture_of` automatically renormalizes over valid strata, returning `None` if every stratum is empty.

**Contract (Docstring):** Build `sum_z P(effect | cause in region, Z=z) * P(Z=z)` as a mixture over the
adjustment partitions, each weighted by its own probability.

Partitions that are empty within this cause region are left out, so the mixture
renormalizes the weights that remain.

**Parameters:**
- `cause_region`: `SupportRegion` — The cause region the branch stands for.
- `effect_variable`: `Variable` — The effect Variable to marginalise onto.
- `adjustment_partitions`: `list[SupportRegion]` — One region per distinct value combination of the adjustment variables.

**Returns:** `RepresentationType | None` — The adjusted effect distribution, or None if every partition's joint truncation with this cause region was empty.

**Implementation Details:**
- Key calls: `type(self.probabilistic_circuit).mixture_of`, `type`, `adjustment_partition.event.fill_missing_variables_pure(variables=self.probabilistic_circuit.variables).intersection_with`, `adjustment_partition.event.fill_missing_variables_pure`, `cause_region.event.fill_missing_variables_pure`, `self._circuit_truncated_to`, `components.append`, `truncated.marginal`, `log_weights.append`, `math.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:681 (CausalCircuit._effect_branch_for_cause_region)`

#### `CausalCircuit._extract_leaf_regions_for_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L726-L752`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L726-L752) (27 LOC)

```python
def _extract_leaf_regions_for_variable(self, variable: Variable, base_circuit: RepresentationType=None) -> list[SupportRegion]
```

**Explanation:** Extracts `SupportRegion` entries for a single `variable` by projecting `circuit.support.marginal(variables=[variable])` and iterating over its `simple_sets`. Wraps each simple set as a composite `Event`, pads missing variables with `fill_missing_variables_pure`, evaluates its exact probability under `circuit` (defaulting to `self.probabilistic_circuit`), and keeps only regions with strictly positive probability.

**Contract (Docstring):** Return a `SupportRegion` for each support region of variable.

**Parameters:**
- `variable`: `Variable` — The Variable whose support regions to extract.
- `base_circuit`: `RepresentationType` = `None` — Circuit to query. Defaults to self.probabilistic_circuit.

**Returns:** `list[SupportRegion]` — List of regions, one per region.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data({variable: simple_region[variable]}).as_composite_set`, `SimpleEvent.from_data`, `circuit.probability`, `region_event.fill_missing_variables_pure`, `regions.append`, `SupportRegion`, `float`, `circuit.support.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:941 (CausalCircuit._best_region)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:521 (test_leaf_region_probabilities_are_positive_and_sum_to_one)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:533 (test_disjoint_regions_keep_the_branches_the_leaf_regions_merge)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:545 (test_disjoint_and_leaf_regions_agree_on_one_contiguous_region)`

#### `CausalCircuit.number_of_regions_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L754-L762`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L754-L762) (9 LOC)

```python
def number_of_regions_of(self, variable: Variable) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Variable` — The Variable to count the regions of.

**Returns:** `int` — How many disjoint support regions the circuit splits the Variable into, which is how many branches `backdoor_adjustment` builds for it as a cause, and how many values it enumerates for it as an adjustment variable.

**Implementation Details:**
- Key calls: `len`, `self._extract_disjoint_regions_for_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:228 (RelationalCausalCircuit._warn_if_adjustment_regions_are_expensive)`

#### `CausalCircuit._extract_disjoint_regions_for_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L764-L799`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L764-L799) (36 LOC)

```python
def _extract_disjoint_regions_for_variable(self, variable: Variable, base_circuit: RepresentationType=None) -> list[SupportRegion]
```

**Explanation:** Decomposes a variable's support into deduplicated, pairwise-disjoint atomic `SupportRegion` values across all `simple_sets` of `circuit.support`. Uses `_split_into_atomic_values` to unpack composite intervals or discrete value sets so coalesced discrete values are split into individual atoms, evaluates each unique value's marginal probability under `circuit`, retains positive-probability regions, and returns them deterministically sorted by value.

**Contract (Docstring):** The disjoint support regions a variable takes, one per distinct value the
circuit's branches hold, each carrying the probability of every branch holding
it.

**Parameters:**
- `variable`: `Variable` — The Variable whose disjoint support regions to extract.
- `base_circuit`: `RepresentationType` = `None` — Circuit to query. Defaults to self.probabilistic_circuit.

**Returns:** `list[SupportRegion]` — List of regions, one per disjoint region, each with positive probability, in the order of their values.

**Implementation Details:**
- Key calls: `sorted`, `self._split_into_atomic_values`, `SimpleEvent.from_data({variable: value}).as_composite_set`, `SimpleEvent.from_data`, `circuit.probability`, `region_event.fill_missing_variables_pure`, `SupportRegion`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 9)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:605 (ProbabilisticBackend._range_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:618 (CausalCircuit._interventional_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:762 (CausalCircuit.number_of_regions_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:840 (CausalCircuit._best_disjoint_region)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:404 (test_a_rounded_cause_region_is_intervened_on_with_a_branch_per_region)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:532 (test_disjoint_regions_keep_the_branches_the_leaf_regions_merge)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:544 (test_disjoint_and_leaf_regions_agree_on_one_contiguous_region)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:349 (test_both_circuit_types_weigh_the_cause_regions_the_same)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:342 (test_both_circuit_types_weigh_the_cause_regions_the_same)` (+4 more)

#### `CausalCircuit._split_into_atomic_values`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L802-L820`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L802-L820) (19 LOC)

```python
@staticmethod
def _split_into_atomic_values(value: Union[AbstractCompositeSet, *compatible_types]) -> list[Union[AbstractSimpleSet, *compatible_types]]
```

**Explanation:** Split *value* into the elements it holds: the disjoint ranges of an
`krrood.random_events.interval.Interval` or the values of a
`krrood.random_events.set.Set`.

A composite set holding a single element is split the same way, so a range
written on its own and the same range written inside a union come back as one
element and count as one region. A value read off a deterministic leaf, one of
`krrood.random_events.variable.compatible_types`, is returned as it is.

**Parameters:**
- `value`: `Union[AbstractCompositeSet, *compatible_types]` — A single support value read off a joint support's simple set.

**Returns:** `list[Union[AbstractSimpleSet, *compatible_types]]` — The elements of *value*.

**Implementation Details:**
- Key calls: `isinstance`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:784 (CausalCircuit._extract_disjoint_regions_for_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:876 (CausalCircuit._extract_leaf_regions_for_variables)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:503 (test_an_atomic_value_is_not_split)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:511 (test_a_union_of_values_is_split_into_its_elements)`

#### `CausalCircuit._best_disjoint_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L822-L851`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L822-L851) (30 LOC)

```python
def _best_disjoint_region(self, variable: Variable, interventional_circuit: RepresentationType) -> Event | None
```

**Explanation:** Finds the disjoint support region of `variable` that achieves the highest probability under `interventional_circuit`. Evaluates every region returned by `_extract_disjoint_regions_for_variable(variable)` after filling missing variables against `interventional_circuit.variables`, returning the winning `Event` (breaking ties by the deterministic sorted order of values) or `None` if no positive-probability regions exist.

**Contract (Docstring):** The disjoint support region of a variable the interventional circuit gives the
highest probability, or None where it has none.

Regions of equal probability are decided by the order of their values.

**Parameters:**
- `variable`: `Variable` — The Variable whose disjoint support regions to search.
- `interventional_circuit`: `RepresentationType` — Joint circuit used to score each region.

**Returns:** `Event | None` — Composite set event of the highest-probability disjoint region, or None.

**Implementation Details:**
- Key calls: `self._extract_disjoint_regions_for_variable`, `float`, `interventional_circuit.probability`, `region.event.fill_missing_variables_pure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:873 (ProbabilisticBackend._score_intervention)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:576 (test_the_best_region_is_near_certain_once_truncated_to_one_branch)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:586 (test_the_best_region_differs_for_different_effect_conditions)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:589 (test_the_best_region_differs_for_different_effect_conditions)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:369 (best_region_probability)`, `test/krrood_probabilistic_models_test/test_causal/test_cause_regions.py:220 (test_the_best_of_two_equally_good_regions_is_the_first_one)` (+1 more)

#### `CausalCircuit._extract_leaf_regions_for_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L853-L894`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L853-L894) (42 LOC)

```python
def _extract_leaf_regions_for_variables(self, variables: list[Variable]) -> list[SupportRegion]
```

**Explanation:** Enumerates all positive-probability joint support regions across a list of `variables` (primarily used to form adjustment strata `Z=z` in `_adjustment_partitions`). Projects `self.probabilistic_circuit.support.marginal(variables=variables)`, splits each variable's slice via `_split_into_atomic_values`, takes the Cartesian product (`itertools.product`) of atomic values per simple set while deduplicating combinations, computes each joint event's probability under the circuit, and returns positive-probability `SupportRegion` objects sorted by combination tuple.

**Contract (Docstring):** Return a `SupportRegion` for the joint support of variables.

Decomposes each variable's value the same way
`_extract_disjoint_regions_for_variable` does (see
`_split_into_atomic_values`) before combining them, and takes the Cartesian
product across *variables* to enumerate every joint combination -- needed
because a discrete adjustment variable's own marginal support already unions
every value it takes with positive probability into one entry, the same
coalescing that method exists to undo for a single variable.

**Parameters:**
- `variables`: `list[Variable]` — Variables whose joint support regions to extract.

**Returns:** `list[SupportRegion]` — List of regions, one per joint region, each with positive probability, in the order of their values.

**Implementation Details:**
- Key calls: `sorted`, `self._split_into_atomic_values`, `itertools.product`, `SimpleEvent.from_data(dict(zip(variables, combination))).as_composite_set`, `SimpleEvent.from_data`, `dict`, `zip`, `self.probabilistic_circuit.probability`, `region_event.fill_missing_variables_pure`, `SupportRegion` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:654 (CausalCircuit._adjustment_partitions)`

#### `CausalCircuit._query_probability_at_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L896-L921`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L896-L921) (26 LOC)

```python
def _query_probability_at_value(self, interventional_circuit: RepresentationType, cause_variable: Variable, value: float, query_resolution: float) -> float
```

**Explanation:** Evaluates the local interventional probability mass `P(cause in [value - query_resolution, value + query_resolution])` around a numeric observation `value`. Builds a closed-interval `SimpleEvent`, converts it to a composite set padded with `fill_missing_variables_pure` to match `interventional_circuit.variables`, and returns the scalar `float` probability from `interventional_circuit.probability`.

**Contract (Docstring):** Query P(cause in [value - eps, value + eps]) on the interventional circuit.

**Parameters:**
- `interventional_circuit`: `RepresentationType` — Joint circuit over (cause, effect).
- `cause_variable`: `Variable` — The Variable whose value to query.
- `value`: `float` — The point value to query around.
- `query_resolution`: `float` — Half-width of the query interval.

**Returns:** `float` — Probability mass within the query interval.

**Implementation Details:**
- Key calls: `float`, `interventional_circuit.probability`, `event.fill_missing_variables_pure`, `SimpleEvent.from_data({cause_variable: closed(value - query_resolution, value + query_resolution)}).as_composite_set`, `SimpleEvent.from_data`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:977 (CausalCircuit._diagnose_single_cause_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:1061 (CausalCircuit.diagnose_failure)`

#### `CausalCircuit._best_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L923-L952`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L923-L952) (30 LOC)

```python
def _best_region(self, cause_variable: Variable, interventional_circuit: RepresentationType) -> Event | None
```

**Explanation:** Selects the highest-probability leaf support region of `cause_variable` under `interventional_circuit` for corrective failure-diagnosis recommendations. Iterates through `_extract_leaf_regions_for_variable(cause_variable)`, evaluates each region's probability in `interventional_circuit`, and returns the winning full composite `Event` (preserving exact interval bounds) or `None` when no regions exist.

**Contract (Docstring):** Return the cause support region with the highest interventional probability, or
None if no regions are found.

The full composite set event is returned so callers retain the interval bounds
rather than a lossy midpoint summary.

**Parameters:**
- `cause_variable`: `Variable` — The Variable whose support regions to search.
- `interventional_circuit`: `RepresentationType` — Joint circuit used to score each region.

**Returns:** `Event | None` — Composite set event of the highest-probability region, or None.

**Implementation Details:**
- Key calls: `self._extract_leaf_regions_for_variable`, `float`, `interventional_circuit.probability`, `region.event.fill_missing_variables_pure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:983 (CausalCircuit._diagnose_single_cause_variable)`

#### `CausalCircuit._diagnose_single_cause_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L954-L989`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L954-L989) (36 LOC)

```python
def _diagnose_single_cause_variable(self, cause_variable: Variable, observed_value: float, effect_variable: Variable, adjustment_variables: list[Variable], query_resolution: float) -> tuple[dict[str, Any], RepresentationType]
```

**Explanation:** Diagnoses a single numeric `cause_variable` by computing its interventional circuit via `backdoor_adjustment`, querying the interventional probability mass around `observed_value` within `query_resolution`, and finding the highest-probability support region via `_best_region`. Returns a pair `(result_dict, interventional_circuit)` where `result_dict` records `actual_value`, six-decimal rounded `interventional_probability`, and `recommended_region`.

**Contract (Docstring):** Run diagnosis for a single cause Variable at its observed value.

**Parameters:**
- `cause_variable`: `Variable` — The cause Variable to diagnose.
- `observed_value`: `float` — The observed value of the cause Variable.
- `effect_variable`: `Variable` — The effect Variable.
- `adjustment_variables`: `list[Variable]` — Variables to adjust for.
- `query_resolution`: `float` — Half-width of the query interval.

**Returns:** `tuple[dict[str, Any], RepresentationType]` — Tuple of (result_dict, interventional_circuit).

**Implementation Details:**
- Key calls: `round`, `self._best_region`, `self._query_probability_at_value`, `self.backdoor_adjustment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:1031 (CausalCircuit.diagnose_failure)`

#### `CausalCircuit.diagnose_failure`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L991-L1081`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py#L991-L1081) (91 LOC)

```python
def diagnose_failure(self, observed_values: dict[Variable, float], effect_variable: Variable, query_resolution: float=0.005, adjustment_variables: list[Variable]=None) -> FailureDiagnosisResult
```

**Explanation:** Identifies which registered numeric cause variable best explains an anomalous outcome given `observed_values` and an `effect_variable`. Runs `_diagnose_single_cause_variable` for every numeric registered cause present in `observed_values` (raising `NoCauseVariablesError` if none qualify), picks the variable with minimal `interventional_probability` as `primary_cause_variable`, evaluates the interventional probability at the midpoint of its `recommended_region` (if present), and packages all findings into a `FailureDiagnosisResult`. Currently exercised only in tests (`TEST_ONLY`).

**Contract (Docstring):** Identify the primary cause Variable whose observed value is most anomalous under
the interventional distribution.

For each cause Variable, queries the interventional circuit at the observed
value. The Variable with the lowest interventional probability at its observed
value is identified as the primary cause. The recommendation is the cause region
with the highest interventional probability, returned as a full composite set
event.

The interventional_probability recorded per Variable is P(cause in [observed-
eps, observed+eps]) in the joint (cause, effect) interventional circuit. Zero
means the value is outside training support.

**Parameters:**
- `observed_values`: `dict[Variable, float]` — Mapping from each cause Variable to its observed value.
- `effect_variable`: `Variable` — The effect Variable to evaluate the interventional distribution over.
- `query_resolution`: `float` = `0.005` — Half-width of the interval used when evaluating point probabilities. Defaults to 0.005.
- `adjustment_variables`: `list[Variable]` = `None` — Variables to adjust for. Defaults to None, treated as empty.

**Returns:** `FailureDiagnosisResult` — FailureDiagnosisResult identifying the primary cause and recommended corrective region.

**Implementation Details:**
- Key calls: `FailureDiagnosisResult`, `round`, `hasattr`, `float`, `self._query_probability_at_value`, `min`, `NoCauseVariablesError`, `self._diagnose_single_cause_variable`
- Raises: `NoCauseVariablesError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:600 (test_a_diagnosis_reports_every_observed_cause)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:614 (test_a_diagnosis_without_observations_is_refused)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:621 (test_the_primary_cause_has_the_lowest_interventional_probability)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:641 (test_an_out_of_domain_cause_is_the_primary_cause)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:658 (test_in_domain_causes_have_positive_interventional_probability)` (+1 more)
