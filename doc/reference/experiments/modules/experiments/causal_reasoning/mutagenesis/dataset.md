[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.causal_reasoning.mutagenesis.dataset`

- **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py) (207 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 3 top-level functions, 4 total functions/methods (1 active, 3 test-only, 0 unreferenced)

## Overview

Provides data loaders for the CTU relational-learning Mutagenesis benchmark (`mutagenesis_188`) over MariaDB (`MutagenesisDatabaseConnection`, `is_mutagenesis_dataset_reachable`, `fetch_mutagenesis_molecules`) alongside a deterministic offline synthetic generator (`synthetic_mutagenesis_molecules`) with an injected chlorine-to-mutagenicity correlation for CI-safe testing.

> **Module docstring:** Loading the CTU Mutagenesis dataset (https://relational.fel.cvut.cz/dataset/Mutagenesis)
into `experiments.causal_reasoning.mutagenesis.domain.MutagenesisMolecule`
instances, plus a synthetic generator with the same shape for the CI-safe pairing
`test.experiments_test.causal_reasoning_test.test_mutagenesis_pipeline` needs alongside its
live-dataset tests.

## Contents

- **Top-Level Functions:** [`is_mutagenesis_dataset_reachable`](#is_mutagenesis_dataset_reachable), [`fetch_mutagenesis_molecules`](#fetch_mutagenesis_molecules), [`synthetic_mutagenesis_molecules`](#synthetic_mutagenesis_molecules)
- **Classes:** [`MutagenesisDatabaseConnection`](#class-mutagenesisdatabaseconnection) (1 methods)

## Top-Level Functions

### `is_mutagenesis_dataset_reachable`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L72-L88`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py#L72-L88) (17 LOC)

```python
def is_mutagenesis_dataset_reachable(connection: MutagenesisDatabaseConnection=MutagenesisDatabaseConnection()) -> bool
```

**Explanation:** Check whether the CTU Mutagenesis database can be connected to right now.

**Parameters:**
- `connection`: `MutagenesisDatabaseConnection` = `MutagenesisDatabaseConnection()` — Connection details to check.

**Returns:** `bool` — `True` if a connection could be established, `False` otherwise.

**Implementation Details:**
- Key calls: `engine.connect`, `engine.dispose`, `create_engine`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:29 (<module>)`, `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:66 (<module>)`

### `fetch_mutagenesis_molecules`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L91-L150`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py#L91-L150) (60 LOC)

```python
def fetch_mutagenesis_molecules(connection: MutagenesisDatabaseConnection=MutagenesisDatabaseConnection()) -> list[MutagenesisMolecule]
```

**Explanation:** Connects to the remote CTU MariaDB database via SQLAlchemy (`connect_timeout=5`) using `connection.url` and loads the `drugs`, `atoms`, and `bonds` tables into pandas DataFrames, wrapping any `OperationalError` into `MutagenesisDatasetUnavailableError` and always disposing the engine. Computes per-atom degree (`bond_count_by_atom`) by counting occurrences across `bonds['atom1_id']` and `bonds['atom2_id']`, groups `MutagenesisAtom` and `MutagenesisBond` objects by `drug_id`, and returns one `MutagenesisMolecule` per drug row. Used by live-database Mutagenesis tests.

**Contract (Docstring):** Download the Mutagenesis dataset and convert it into domain objects.

Pulls the `drugs`, `atoms` and `bonds` tables, groups atoms and bonds by
their owning molecule, and derives each atom's
`experiments.causal_reasoning.mutagenesis.domain.MutagenesisAtom.bond_count`
from the bond table's `atom1_id` / `atom2_id` columns.

**Parameters:**
- `connection`: `MutagenesisDatabaseConnection` = `MutagenesisDatabaseConnection()` — Connection details for the database.

**Returns:** `list[MutagenesisMolecule]` — One `experiments.causal_reasoning.mutagenesis.domain.MutagenesisMolecule` per row of `drugs`.

**Implementation Details:**
- Key calls: `MutagenesisMolecule`, `bool`, `float`, `bonds_by_drug.get`, `drugs.itertuples`, `MutagenesisBond`, `MutagenesisBondType`, `group.itertuples`, `bonds.groupby`, `MutagenesisAtom` (+12 more)
- Raises: `MutagenesisDatasetUnavailableError` (If the database cannot be reached.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:109 (mutagenesis_molecules)`, `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:73 (mutagenesis_molecules)`

### `synthetic_mutagenesis_molecules`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L153-L207`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py#L153-L207) (55 LOC)

```python
def synthetic_mutagenesis_molecules(random_state: np.random.Generator, molecule_count: int=20, atom_count: int=2, bond_count: int=3) -> list[MutagenesisMolecule]
```

**Explanation:** Synthesizes a deterministic, network-free list of `molecule_count` `MutagenesisMolecule` instances with `atom_count` atoms and `bond_count` bonds using the provided NumPy `random_state` generator. Alternates molecules between all-chlorine (`mutagenic=True`) and all-hydrogen (`mutagenic=False`) atoms while sampling `atom_type`, `charge`, `bond_count`, `bond_type`, `indicator_1`, `logp`, and `lumo` randomly, guaranteeing a clean statistical signal for CI-safe causal-reasoning tests.

**Contract (Docstring):** Generate a small, network-free dataset with the same shape as
`fetch_mutagenesis_molecules`, for tests that must run without live network
access.

Each molecule's chlorine count is drawn to be either 0 or `atom_count` (all
chlorine, none hydrogen), and `mutagenic` is set to match, baking in a real
chlorine-count/mutagenicity correlation so a fitted circuit has something genuine to
pick up, mirroring `_room_with_chair_count` in `test_relational_probabilistic_circuit.py`.

**Parameters:**
- `random_state`: `np.random.Generator` — Source of randomness for the non-causal fields.
- `molecule_count`: `int` = `20` — How many molecules to generate.
- `atom_count`: `int` = `2` — How many atoms each molecule has.
- `bond_count`: `int` = `3` — How many bonds each molecule has.

**Returns:** `list[MutagenesisMolecule]` — The generated molecules.

**Implementation Details:**
- Key calls: `range`, `MutagenesisAtom`, `int`, `random_state.integers`, `float`, `random_state.uniform`, `MutagenesisBond`, `len`, `molecules.append`, `MutagenesisMolecule` (+2 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/experiments_test/causal_reasoning_test/test_causal_query.py:46 (test_synthetic_causal_circuit_is_support_deterministic)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:55 (molecules)`, `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:44 (synthetic_molecules)`

## Classes

### Class `MutagenesisDatabaseConnection`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L31-L69`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py#L31-L69) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

Connection details for the CTU relational-dataset repository's Mutagenesis database.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `host` | `str` | `'relational.fel.cvut.cz'` | Hostname of the MariaDB server. |
| `port` | `int` | `3306` | Port of the MariaDB server. |
| `user` | `str` | `'guest'` | Username for the read-only guest account. |
| `password` | `str` | `'ctu-relational'` | Password for the read-only guest account. |
| `database` | `str` | `'mutagenesis_188'` | Database name; `mutagenesis_188` is the 188-molecule "regression friendly" set. |

#### `MutagenesisDatabaseConnection.url`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L62-L69`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py#L62-L69) (8 LOC)

```python
@property
def url(self) -> str
```

**Explanation:** The SQLAlchemy connection URL for this connection.

**Returns:** `str` — Returns `f'mysql+pymysql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:81 (is_mutagenesis_dataset_reachable)`, `experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:107 (fetch_mutagenesis_molecules)`
