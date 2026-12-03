[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.causal_reasoning.mutagenesis.domain`

- **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py) (219 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 6 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines the relational domain model mirroring the CTU Mutagenesis database schema (`MutagenesisElement`, `MutagenesisBondType`, `MutagenesisAtom`, `MutagenesisBond`, `MutagenesisMolecule`) and its EQL-backed `AggregationStatistic` subclass (`MutagenesisMoleculeAggregations`). Models `atoms` and `bonds` as exchangeable lists while preserving molecular graph degree via `MutagenesisAtom.bond_count`, and exposes five aggregation statistics (`atom_count`, `chlorine_count`, `branching_atom_count`, `double_bond_count`, `aromatic_bond_count`).

> **Module docstring:** Domain classes mirroring the CTU relational-learning repository's Mutagenesis
dataset (https://relational.fel.cvut.cz/dataset/Mutagenesis), used to validate the
relational grounding and causal-query pipeline against a real, external, standard
relational-learning benchmark rather than only the `SceneRoom`/`SceneObject` toy
fixture.

## Contents

- **Classes:** [`MutagenesisElement`](#class-mutagenesiselement) (0 methods), [`MutagenesisBondType`](#class-mutagenesisbondtype) (0 methods), [`MutagenesisAtom`](#class-mutagenesisatom) (0 methods), [`MutagenesisBond`](#class-mutagenesisbond) (0 methods), [`MutagenesisMolecule`](#class-mutagenesismolecule) (0 methods), [`MutagenesisMoleculeAggregations`](#class-mutagenesismoleculeaggregations) (5 methods)

## Classes

### Class `MutagenesisElement`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L21-L33`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L21-L33) | **Bases:** `StrEnum` | **Class references:** 9 prod, 3 test

Chemical element of an atom, as recorded in the CTU Mutagenesis dataset.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MutagenesisBondType`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L36-L51`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L36-L51) | **Bases:** `IntEnum` | **Class references:** 6 prod, 0 test

`bonds.bond_type` value, as recorded in the CTU Mutagenesis dataset.

1, 2, 3 and 7 follow the encoding documented in the dataset's own ILP literature
(single, double, triple, aromatic). 4 and 5 also occur in the live table, in a
handful of bonds, but their chemical meaning is not documented anywhere the schema
exposes, so they are kept under their raw codes rather than guessed at.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MutagenesisAtom`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L55-L83`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L55-L83) | **Decorators:** `@dataclass` | **Class references:** 11 prod, 3 test

One atom of a `MutagenesisMolecule`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `element` | `MutagenesisElement` | *(required)* | The atom's chemical element. |
| `atom_type` | `int` | *(required)* | The dataset's ILP atom-type code, a finer-grained classification than `element` alone. |
| `charge` | `float` | *(required)* | The atom's partial charge. |
| `bond_count` | `int` | *(required)* | Number of bonds this atom participates in.  A bond connects exactly two atoms, so this is read off the CTU dataset's `bonds` table (`atom1_id`, `atom2_id`) when the molecule is loaded; an atom with three or more bonds sits at a ring fusion or branch point in the molecular graph. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MutagenesisBond`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L87-L106`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L87-L106) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 0 test

One bond of a `MutagenesisMolecule`, modeled as an exchangeable part on its
own rather than an edge between two `MutagenesisAtom` entries.

A real bond connects exactly two atoms, and the CTU dataset's own `bonds` table
records which ones (`atom1_id`, `atom2_id`). This class itself does not carry
that connectivity, since the relational grounding this domain feeds fits and grounds
`atoms` and `bonds` as two independent exchangeable parts of the parent
molecule, and a bond referencing specific atom objects would cross that independence
boundary. The connectivity is not discarded, though:
`MutagenesisAtom.bond_count` is derived from this same `atom1_id` /
`atom2_id` data at load time, so each atom still carries how many bonds it
participates in, without either class needing to reference the other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bond_type` | `MutagenesisBondType` | *(required)* | The bond's chemical type. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MutagenesisMolecule`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L110-L145`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L110-L145) | **Decorators:** `@dataclass` | **Class references:** 22 prod, 14 test

One molecule of the CTU Mutagenesis dataset, with its atoms and bonds as
exchangeable parts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `indicator_1` | `bool` | *(required)* | The dataset's `ind1` structural indicator, a strong known predictor of mutagenicity in this benchmark. |
| `logp` | `float` | *(required)* | Octanol-water partition coefficient, a measure of the molecule's hydrophobicity. |
| `lumo` | `float` | *(required)* | Energy of the molecule's lowest unoccupied molecular orbital. |
| `mutagenic` | `bool` | *(required)* | Whether the molecule is mutagenic; the dataset's prediction target. |
| `atoms` | `list[MutagenesisAtom]` | *(required)* | The molecule's atoms. |
| `bonds` | `list[MutagenesisBond]` | *(required)* | The molecule's bonds. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MutagenesisMoleculeAggregations`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L149-L219`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L149-L219) | **Bases:** `AggregationStatistic[MutagenesisMolecule]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 8 test

Aggregation statistics for `MutagenesisMolecule` over its `atoms` and
`bonds` fields.

#### `MutagenesisMoleculeAggregations.atom_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L156-L166`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L156-L166) (11 LOC)

```python
@aggregation_statistic(variable(MutagenesisMolecule).atoms)
def atom_count(self) -> int
```

**Explanation:** Count of atoms, whatever their element: the size of the molecule.

A larger molecule holds more of every kind of atom and bond and is more often
mutagenic, so its size confounds every question about one of the other counts.

**Returns:** `int` — Returns `result`.

**Implementation Details:**
- Key calls: `entity(count_range(variable(MutagenesisAtom, self.atoms).element)).tolist`, `entity`, `count_range`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:120 (MoleculeCount.circuit_variable_name)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:73 (test_every_count_is_named_after_its_own_aggregation)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:98 (test_the_atom_count_is_how_many_atoms_the_molecule_holds)`

#### `MutagenesisMoleculeAggregations.chlorine_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L169-L179`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L169-L179) (11 LOC)

```python
@aggregation_statistic(variable(MutagenesisMolecule).atoms)
def chlorine_count(self) -> int
```

**Explanation:** Count of chlorine atoms.

**Returns:** `int` — Returns `result`.

**Implementation Details:**
- Key calls: `entity(count_range(element_variable)).where(element_variable == MutagenesisElement.CHLORINE).tolist`, `entity(count_range(element_variable)).where`, `entity`, `count_range`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:121 (MoleculeCount.circuit_variable_name)`

#### `MutagenesisMoleculeAggregations.branching_atom_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L182-L193`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L182-L193) (12 LOC)

```python
@aggregation_statistic(variable(MutagenesisMolecule).atoms)
def branching_atom_count(self) -> int
```

**Explanation:** Count of atoms with three or four bonds: ring-fusion and branch points in the
molecular graph.

**Returns:** `int` — Returns `result`.

**Implementation Details:**
- Key calls: `entity(count_range(bond_count_variable)).where(or_(bond_count_variable == 3, bond_count_variable == 4)).tolist`, `entity(count_range(bond_count_variable)).where`, `entity`, `count_range`, `or_`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 3)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:327 (BranchingAtomCountCausalQuery._classification_key)`
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:132 (test_every_distinct_branching_atom_count_is_reported)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:71 (test_every_count_is_named_after_its_own_aggregation)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:171 (test_one_region_per_value_the_molecules_take)`

#### `MutagenesisMoleculeAggregations.double_bond_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L196-L206`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L196-L206) (11 LOC)

```python
@aggregation_statistic(variable(MutagenesisMolecule).bonds)
def double_bond_count(self) -> int
```

**Explanation:** Count of double bonds.

**Returns:** `int` — Returns `result`.

**Implementation Details:**
- Key calls: `entity(count_range(bond_type_variable)).where(bond_type_variable == MutagenesisBondType.DOUBLE).tolist`, `entity(count_range(bond_type_variable)).where`, `entity`, `count_range`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:123 (MoleculeCount.circuit_variable_name)`
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:111 (_evidence_for)`

#### `MutagenesisMoleculeAggregations.aromatic_bond_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:L209-L219`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py#L209-L219) (11 LOC)

```python
@aggregation_statistic(variable(MutagenesisMolecule).bonds)
def aromatic_bond_count(self) -> int
```

**Explanation:** Count of aromatic bonds.

**Returns:** `int` — Returns `result`.

**Implementation Details:**
- Key calls: `entity(count_range(bond_type_variable)).where(bond_type_variable == MutagenesisBondType.AROMATIC).tolist`, `entity(count_range(bond_type_variable)).where`, `entity`, `count_range`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:124 (MoleculeCount.circuit_variable_name)`
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:114 (_evidence_for)`
