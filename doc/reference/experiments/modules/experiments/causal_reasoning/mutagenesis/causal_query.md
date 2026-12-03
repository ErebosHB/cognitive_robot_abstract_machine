[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.causal_reasoning.mutagenesis.causal_query`

- **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py) (395 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 4 classes, 0 top-level functions, 7 total functions/methods (4 active, 3 test-only, 0 unreferenced)

## Overview

Implements a focused causal-reasoning experiment on the CTU Mutagenesis dataset (`BranchingAtomCountCausalQuery`) that fits a `RelationalProbabilisticCircuit` stratified by branching-atom count, marks branching-atom count as `cause`, `indicator_1` as `confounder`, and mutagenicity as the effect in an EQL query, and contrasts naive conditioning against backdoor adjustment via `RelationalCausalCircuit`. Also provides a per-pair majority-vote classifier (`classify_by_branching_atom_count_and_indicator_1`) and result containers (`BranchingAtomCountCausalEffect`, `ConfusionMatrix`, `MutagenesisCausalQueryResult`).

> **Module docstring:** Registering the Mutagenesis dataset's branching-atom count as a cause of
mutagenicity and running backdoor adjustment on the grounded circuit.

## Contents

- **Classes:** [`BranchingAtomCountCausalEffect`](#class-branchingatomcountcausaleffect) (0 methods), [`ConfusionMatrix`](#class-confusionmatrix) (2 methods), [`MutagenesisCausalQueryResult`](#class-mutagenesiscausalqueryresult) (0 methods), [`BranchingAtomCountCausalQuery`](#class-branchingatomcountcausalquery) (5 methods)

## Classes

### Class `BranchingAtomCountCausalEffect`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L34-L61`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L34-L61) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

The naive and backdoor-adjusted probability of mutagenicity at one branching-atom-
count value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `branching_atom_count` | `int` | *(required)* | The branching-atom-count value this row reports on. |
| `region_probability` | `float` | *(required)* | `P(branching_atom_count)` under the fitted circuit -- the share of the training population this value accounts for. |
| `naive_probability_mutagenic` | `float` | *(required)* | `P(mutagenic = True \| branching_atom_count)`, read directly off the grounded circuit with no adjustment. |
| `adjusted_probability_mutagenic` | `float` | *(required)* | `P(mutagenic = True \| do(branching_atom_count))`, backdoor-adjusted for the `ind1` structural indicator. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConfusionMatrix`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L65-L107`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L65-L107) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

Counts of a binary classifier's predictions against actual outcomes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `true_positive` | `int` | *(required)* | Predicted positive, actually positive. |
| `false_positive` | `int` | *(required)* | Predicted positive, actually negative. |
| `true_negative` | `int` | *(required)* | Predicted negative, actually negative. |
| `false_negative` | `int` | *(required)* | Predicted negative, actually positive. |

#### `ConfusionMatrix.total`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L91-L100`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L91-L100) (10 LOC)

```python
@property
def total(self) -> int
```

**Explanation:** Total number of classified instances.

**Returns:** `int` — Returns `self.true_positive + self.false_positive + self.true_negative + self.false_negative`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:107 (ConfusionMatrix.accuracy)`
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:100 (test_classify_by_branching_atom_count_and_indicator_1_votes_per_pair)`, `test/experiments_test/causal_reasoning_test/test_causal_query.py:164 (test_confusion_matrix_covers_every_molecule)`

#### `ConfusionMatrix.accuracy`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L103-L107`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L103-L107) (5 LOC)

```python
@property
def accuracy(self) -> float
```

**Explanation:** Fraction of instances the classifier labeled correctly.

**Returns:** `float` — Returns `(self.true_positive + self.true_negative) / self.total`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:101 (test_classify_by_branching_atom_count_and_indicator_1_votes_per_pair)`

### Class `MutagenesisCausalQueryResult`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L111-L139`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L111-L139) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Everything a run of `BranchingAtomCountCausalQuery.run` produced.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `training_molecule_count` | `int` | *(required)* | Number of molecules the circuit was fitted on. |
| `atom_count` | `int` | *(required)* | Number of atoms the grounding query specified. |
| `bond_count` | `int` | *(required)* | Number of bonds the grounding query specified. |
| `support_determinism_verified` | `bool` | *(required)* | Whether verify_support_determinism passed on the grounded circuit. |
| `effects` | `list[BranchingAtomCountCausalEffect]` | `field(default_factory=list)` | One row per branching-atom-count value the grounded circuit's support covers. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BranchingAtomCountCausalQuery`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L143-L395`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L143-L395) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 5 test

Fits a relational circuit on Mutagenesis molecules, marks branching-atom count as
a candidate cause of mutagenicity in the query itself, and compares naive
conditioning against backdoor adjustment for the structural indicator `ind1`.

#### `BranchingAtomCountCausalQuery.run`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L150-L272`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L150-L272) (123 LOC)

```python
def run(self, training_molecules: list[MutagenesisMolecule], atom_count: int=2, bond_count: int=1, random_seed: int=0, monte_carlo_sample_count: int=2000) -> MutagenesisCausalQueryResult
```

**Explanation:** Runs the end-to-end Mutagenesis causal-effect pipeline on `training_molecules`. Fits a `RelationalProbabilisticCircuit` using `StratifiedLearning` on `MutagenesisMoleculeAggregations.branching_atom_count` (with `JointProbabilityTree` as the base learner) so every distinct branching-atom count maps to a disjoint circuit branch, then seeds NumPy (`random_seed`), builds an EQL query via `_build_query(atom_count, bond_count)`, and grounds/registers a verified `RelationalCausalCircuit` through `RelationalCircuitRegistry.get_model`. Computes both unadjusted and `indicator_1`-backdoor-adjusted interventional circuits, extracts disjoint support regions for `branching_atom_count`, evaluates `P(mutagenic = True)` on each region via `_probability_mutagenic_at`, and returns a `MutagenesisCausalQueryResult`. Currently invoked by the Mutagenesis causal reasoning test suite.

**Contract (Docstring):** Fit a relational circuit, mark branching-atom count as the query's cause and
mutagenicity as its effect, and compare naive conditioning against backdoor
adjustment for the structural indicator `ind1`.

Fits the class circuit stratified by branching-atom count, via
`krrood.probabilistic_models.learning.learning_method.StratifiedLearning`:
a plain, unconstrained fit gives no guarantee that training rows sharing a
branching-atom-count value end up under one circuit branch, and
`CausalCircuit.verify_support_determinism` rejects the registration when they
do not (two branches would then each claim the same value). Stratifying
partitions the training dataframe by that exact value before fitting, so every
value's rows share one branch by construction, on the full dataset without
subsampling it down to one row per value.

The query itself, not a separate registration call, declares what to search
for: `branching_atom_count=cause` and `.causes_effect(mutagenic=True)`
mark the candidate cause and the effect right where the rest of the query is
built, and `krrood.parametrization.model_registries.RelationalCircuitRegistry`
reads those markers to ground, register and verify the resulting
`CausalCircuit` in one step.

**Parameters:**
- `training_molecules`: `list[MutagenesisMolecule]` — Molecules to fit the circuit on.
- `atom_count`: `int` = `2` — Number of atoms the grounding query specifies; every atom's element, atom type, charge and bond count are left unspecified, so grounding must retain every atom-level aggregation statistic rather than integrating it out.
- `bond_count`: `int` = `1` — Number of bonds the grounding query specifies; every bond's type is left unspecified.
- `random_seed`: `int` = `0` — Seed applied to the global NumPy random state before grounding, which draws the Monte-Carlo samples that retain branching-atom count. Fixing it keeps the result reproducible across runs.
- `monte_carlo_sample_count`: `int` = `2000` — Number of Monte-Carlo samples grounding draws when retaining branching-atom count. 2000 comfortably covers every value observed in the 188-molecule training population (see `causal_query_results.md`).

**Returns:** `MutagenesisCausalQueryResult` — The fitted result, including one causal-effect row per branching- atom-count value the grounded circuit's support covers.

**Implementation Details:**
- Key calls: `MutagenesisCausalQueryResult`, `len`, `BranchingAtomCountCausalEffect`, `self._probability_mutagenic_at`, `sorted`, `regions_by_value.items`, `int`, `causal_circuit._extract_disjoint_regions_for_variable`, `causal_circuit.backdoor_adjustment`, `RelationalCausalCircuit.resolve_variable` (+11 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:49 (test_synthetic_causal_circuit_is_support_deterministic)`, `test/experiments_test/causal_reasoning_test/test_causal_query.py:114 (causal_query_result)`

#### `BranchingAtomCountCausalQuery.classify_by_branching_atom_count_and_indicator_1`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L275-L317`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L275-L317) (43 LOC)

```python
@staticmethod
def classify_by_branching_atom_count_and_indicator_1(molecules: list[MutagenesisMolecule]) -> ConfusionMatrix
```

**Explanation:** Builds an empirical in-sample majority-vote baseline classifier over `(branching_atom_count, indicator_1)` feature pairs directly from `molecules` without using any probabilistic circuit. Groups each molecule's `mutagenic` label by `_classification_key(molecule)`, predicts `True` when strictly more positive than negative labels exist in that bucket, and tallies true/false positives and negatives into a `ConfusionMatrix`. Provides a discriminative signal reference alongside the interventional backdoor-adjustment results in tests.

**Contract (Docstring):** Classify each molecule as mutagenic exactly when most molecules sharing its
(branching-atom count, `ind1`) pair are mutagenic, and tally the result
against the molecule's actual label.

This is not what the causal query is for -- backdoor adjustment answers a
different question than classification does -- but it gives a reference point
for how much signal these two fields carry about mutagenicity together. The
majority vote is read directly off `molecules` themselves, not off a fitted
circuit, and evaluated on the same molecules it was computed from.

**Parameters:**
- `molecules`: `list[MutagenesisMolecule]` — Molecules to classify, and to compute the per-pair majority vote from.

**Returns:** `ConfusionMatrix` — The resulting confusion matrix.

**Implementation Details:**
- Key calls: `ConfusionMatrix`, `BranchingAtomCountCausalQuery._classification_key`, `labels.count`, `labels_by_key.items`, `labels_by_key[BranchingAtomCountCausalQuery._classification_key(molecule)].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:91 (test_classify_by_branching_atom_count_and_indicator_1_votes_per_pair)`, `test/experiments_test/causal_reasoning_test/test_causal_query.py:160 (test_confusion_matrix_covers_every_molecule)`

#### `BranchingAtomCountCausalQuery._classification_key`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L320-L329`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L320-L329) (10 LOC)

```python
@staticmethod
def _classification_key(molecule: MutagenesisMolecule) -> tuple[int, bool]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `molecule`: `MutagenesisMolecule` — The molecule to key.

**Returns:** `tuple[int, bool]` — The (branching-atom count, `ind1`) pair `classify_by_branching_atom_count_and_indicator_1` groups by.

**Implementation Details:**
- Key calls: `MutagenesisMoleculeAggregations(role_taker=molecule).branching_atom_count`, `MutagenesisMoleculeAggregations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:296 (BranchingAtomCountCausalQuery.classify_by_branching_atom_count_and_indicator_1)`, `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:305 (BranchingAtomCountCausalQuery.classify_by_branching_atom_count_and_indicator_1)`

#### `BranchingAtomCountCausalQuery._build_query`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L332-L359`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L332-L359) (28 LOC)

```python
@staticmethod
def _build_query(atom_count: int, bond_count: int)
```

**Explanation:** Constructs an EQL `a(MutagenesisMolecule)` query declaring `branching_atom_count=cause`, `indicator_1=confounder`, and attaching `.causes_effect(query.mutagenic == True)`. Explicitly leaves `logp`, `lumo`, `mutagenic`, and every attribute of the `atom_count` `MutagenesisAtom` and `bond_count` `MutagenesisBond` sub-queries unspecified (`...`) so relational grounding retains the branching-atom aggregation statistic as an explicit variable rather than integrating it out.

**Contract (Docstring):** Build a molecule query marking branching-atom count as the cause, `ind1` as
a confounder to adjust for, and mutagenicity as the effect. Every atom's
element, atom type, charge and bond count are left unspecified, and every
bond's type is left unspecified, so grounding must retain branching-atom
count as an undetermined latent rather than integrating it out.

**Parameters:**
- `atom_count`: `int` — Number of atoms the query specifies.
- `bond_count`: `int` — Number of bonds the query specifies.

**Returns:** The resolved query, with its cause and effect marked.

**Implementation Details:**
- Key calls: `query.causes_effect`, `a(MutagenesisMolecule)`, `a`, `a(MutagenesisAtom)`, `range`, `a(MutagenesisBond)`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:209 (BranchingAtomCountCausalQuery.run)`

#### `BranchingAtomCountCausalQuery._probability_mutagenic_at`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L362-L395`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py#L362-L395) (34 LOC)

```python
@staticmethod
def _probability_mutagenic_at(interventional_circuit, branching_atom_count_variable, mutagenic_variable, branching_atom_count_value: int) -> float
```

**Explanation:** Evaluates `P(mutagenic = True)` on a joint `interventional_circuit` over `(branching_atom_count, mutagenic)` at a specific integer `branching_atom_count_value`. Constructs a `SimpleEvent` fixing `branching_atom_count_variable` to `float(branching_atom_count_value)`, extends it across all circuit variables via `fill_missing_variables_pure`, truncates the circuit to obtain the conditional distribution, and returns the scalar probability of `{mutagenic_variable: True}`.

**Contract (Docstring):** Read `P(mutagenic = True)` off `interventional_circuit` at one
branching-atom-count value.

**Parameters:**
- `interventional_circuit` — A joint circuit over (branching-atom count, mutagenic), as returned by `krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit.CausalCircuit.backdoor_adjustment`.
- `branching_atom_count_variable` — The branching-atom-count Variable.
- `mutagenic_variable` — The mutagenicity Variable.
- `branching_atom_count_value`: `int` — The branching-atom-count value to truncate to.

**Returns:** `float` — The truncated circuit's probability that `mutagenic` is `True`.

**Implementation Details:**
- Key calls: `float`, `truncated_circuit.probability`, `SimpleEvent.from_data({mutagenic_variable: True}).as_composite_set().fill_missing_variables_pure`, `SimpleEvent.from_data({mutagenic_variable: True}).as_composite_set`, `SimpleEvent.from_data`, `interventional_circuit.truncated`, `event.fill_missing_variables_pure`, `SimpleEvent.from_data({branching_atom_count_variable: float(branching_atom_count_value)}).as_composite_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:256 (BranchingAtomCountCausalQuery.run)`, `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:250 (BranchingAtomCountCausalQuery.run)`
