[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.causal_reasoning.mutagenesis.do_query`

- **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py) (588 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 8 classes, 1 top-level functions, 41 total functions/methods (39 active, 2 test-only, 0 unreferenced)

## Overview

Generalizes Mutagenesis causal experiments into a structured question catalogue (`MutagenesisQuestion` hierarchy: `CountCausesMutagenicity`, `IndicatorCausesMutagenicity`, `IndicatorCausesElement`, `CountCausesTerminalAtom`, assembled by `question_catalogue`) and an execution driver (`MutagenesisDoQuery`). Maps `MoleculeAttribute` and `MoleculeCount` enums to circuit variable names, fits stratified relational circuits per question, grounds EQL queries with explicit cause/confounder/effect annotations, and returns `DoQueryAnswer` objects comparing conditioned vs. backdoor-adjusted probabilities.

> **Module docstring:** Asking the Mutagenesis circuit what a molecule's properties cause.

Each question marks one cause and one effect in the query itself, grounds the relational
circuit against it, and reads the effect off every region of the cause twice: once by
conditioning alone and once with backdoor adjustment, so the two can be set side by
side.

## Contents

- **Top-Level Functions:** [`question_catalogue`](#question_catalogue)
- **Classes:** [`MoleculeAttribute`](#class-moleculeattribute) (2 methods), [`MoleculeCount`](#class-moleculecount) (2 methods), [`MutagenesisQuestion`](#class-mutagenesisquestion) (7 methods), [`CountCausesMutagenicity`](#class-countcausesmutagenicity) (6 methods), [`IndicatorCausesMutagenicity`](#class-indicatorcausesmutagenicity) (6 methods), [`IndicatorCausesElement`](#class-indicatorcauseselement) (7 methods), [`CountCausesTerminalAtom`](#class-countcausesterminalatom) (6 methods), [`MutagenesisDoQuery`](#class-mutagenesisdoquery) (4 methods)

## Top-Level Functions

### `question_catalogue`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L433-L454`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L433-L454) (22 LOC)

```python
def question_catalogue() -> list[MutagenesisQuestion]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[MutagenesisQuestion]` — The questions asked of the dataset: each count as a cause of mutagenicity adjusting for the ind1 indicator, the branching atoms again adjusting for nothing so the difference adjusting makes is visible, the indicator as a cause of mutagenicity adjusting for the molecule's size, and two whose effect is an atom's own attribute rather than the molecule's.

**Implementation Details:**
- Key calls: `CountCausesMutagenicity`, `IndicatorCausesMutagenicity`, `IndicatorCausesElement`, `CountCausesTerminalAtom`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:136 (test_the_catalogue_asks_each_question_once)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:238 (test_every_question_of_the_catalogue_is_answered)`

## Classes

### Class `MoleculeAttribute`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L44-L67`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L44-L67) | **Bases:** `StrEnum` | **Class references:** 5 prod, 6 test

A molecule attribute a question names as its cause or adjusts for.

#### `MoleculeAttribute.noun`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L55-L59`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L55-L59) (5 LOC)

```python
@property
def noun(self) -> str
```

**Explanation:** What the attribute is, in words.

**Returns:** `str` — Returns `{MoleculeAttribute.INDICATOR_1: 'the ind1 indicator'}[self]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:246 (CountCausesMutagenicity.asked)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:295 (IndicatorCausesMutagenicity.asked)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:83 (test_every_count_and_attribute_reads_as_words)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:84 (test_every_count_and_attribute_reads_as_words)`

#### `MoleculeAttribute.circuit_variable_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L62-L67`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L62-L67) (6 LOC)

```python
@property
def circuit_variable_name(self) -> str
```

**Explanation:** The name a fitted circuit gives the attribute.

**Returns:** `str` — Returns `{MoleculeAttribute.INDICATOR_1: molecule.indicator_1}[self]._name_`.

**Implementation Details:**
- Key calls: `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 7)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:261 (CountCausesMutagenicity.adjustment_variable_names)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:303 (IndicatorCausesMutagenicity.cause_variable_name)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:307 (IndicatorCausesMutagenicity.adjustment_variable_names)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:362 (IndicatorCausesElement.cause_variable_name)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:70 (test_every_count_is_named_after_its_own_aggregation)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:73 (test_every_count_is_named_after_its_own_aggregation)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:77 (test_every_attribute_is_named_after_its_own_field)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:112 (test_a_question_is_named_after_its_cause_and_what_it_adjusts_for)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:120 (test_a_question_stratifies_the_fit_by_its_own_cause)` (+2 more)

### Class `MoleculeCount`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L70-L125`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L70-L125) | **Bases:** `StrEnum` | **Class references:** 7 prod, 12 test

An aggregation statistic counting over a molecule's atoms or bonds.

#### `MoleculeCount.noun`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L101-L111`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L101-L111) (11 LOC)

```python
@property
def noun(self) -> str
```

**Explanation:** What the statistic counts, in words.

**Returns:** `str` — Returns `{MoleculeCount.ATOMS: 'atoms', MoleculeCount.CHLORINE_ATOMS: 'chlorine atoms', MoleculeCount.BRANCHING_ATOMS: 'branching atoms', MoleculeCount.DOUBLE_BONDS: 'double bonds', Molecul`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 2)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:251 (CountCausesMutagenicity.asked)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:409 (CountCausesTerminalAtom.asked)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:83 (test_every_count_and_attribute_reads_as_words)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:84 (test_every_count_and_attribute_reads_as_words)`

#### `MoleculeCount.circuit_variable_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L114-L125`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L114-L125) (12 LOC)

```python
@property
def circuit_variable_name(self) -> str
```

**Explanation:** The name a fitted circuit gives the statistic.

**Returns:** `str` — Returns `{MoleculeCount.ATOMS: aggregations.atom_count(), MoleculeCount.CHLORINE_ATOMS: aggregations.chlorine_count(), MoleculeCount.BRANCHING_ATOMS: aggregations.branching_atom_count(), Mo`.

**Implementation Details:**
- Key calls: `aggregations.atom_count`, `aggregations.chlorine_count`, `aggregations.branching_atom_count`, `aggregations.double_bond_count`, `aggregations.aromatic_bond_count`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 7)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:257 (CountCausesMutagenicity.cause_variable_name)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:415 (CountCausesTerminalAtom.cause_variable_name)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:70 (test_every_count_is_named_after_its_own_aggregation)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:73 (test_every_count_is_named_after_its_own_aggregation)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:77 (test_every_attribute_is_named_after_its_own_field)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:112 (test_a_question_is_named_after_its_cause_and_what_it_adjusts_for)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:120 (test_a_question_stratifies_the_fit_by_its_own_cause)` (+2 more)

### Class `MutagenesisQuestion`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L132-L215`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L132-L215) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 6 prod, 2 test

One question of the form: does this property of a molecule cause that, once the
confounders are adjusted for?

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `atom_count` | `int` | `2` | How many atoms the grounding query lists. |
| `bond_count` | `int` | `1` | How many bonds the grounding query lists. |

#### `MutagenesisQuestion.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L150-L153`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L150-L153) (4 LOC)

```python
@property
@abstractmethod
def name(self) -> str
```

**Explanation:** What the question is called where answers are collected.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Overridden by: `experiments.causal_reasoning.mutagenesis.do_query.CountCausesMutagenicity.name`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesMutagenicity.name`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesElement.name`, `experiments.causal_reasoning.mutagenesis.do_query.CountCausesTerminalAtom.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:212 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:210 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:358 (IndicatorCausesElement._element_noun)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:136 (test_the_catalogue_asks_each_question_once)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:238 (test_every_question_of_the_catalogue_is_answered)`

#### `MutagenesisQuestion.asked`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L157-L160`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L157-L160) (4 LOC)

```python
@property
@abstractmethod
def asked(self) -> str
```

**Explanation:** The question, in words.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `experiments.causal_reasoning.mutagenesis.do_query.CountCausesMutagenicity.asked`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesMutagenicity.asked`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesElement.asked`, `experiments.causal_reasoning.mutagenesis.do_query.CountCausesTerminalAtom.asked`
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:518 (MutagenesisDoQuery.run)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:159 (test_the_answer_reports_the_question_it_was_asked)`

#### `MutagenesisQuestion.cause_variable_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L164-L167`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L164-L167) (4 LOC)

```python
@property
@abstractmethod
def cause_variable_name(self) -> str
```

**Explanation:** The name a fitted circuit gives the cause, to stratify the fit by.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.causal_reasoning.mutagenesis.do_query.CountCausesMutagenicity.cause_variable_name`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesMutagenicity.cause_variable_name`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesElement.cause_variable_name`, `experiments.causal_reasoning.mutagenesis.do_query.CountCausesTerminalAtom.cause_variable_name`
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:541 (MutagenesisDoQuery._grounded_against)`

#### `MutagenesisQuestion.adjustment_variable_names`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L171-L174`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L171-L174) (4 LOC)

```python
@property
@abstractmethod
def adjustment_variable_names(self) -> tuple[str, ...]
```

**Explanation:** The names a fitted circuit gives the variables to adjust for.

**Returns:** `tuple[str, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.causal_reasoning.mutagenesis.do_query.CountCausesMutagenicity.adjustment_variable_names`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesMutagenicity.adjustment_variable_names`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesElement.adjustment_variable_names`, `experiments.causal_reasoning.mutagenesis.do_query.CountCausesTerminalAtom.adjustment_variable_names`
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:563 (MutagenesisDoQuery._adjustment_variables)`

#### `MutagenesisQuestion.effect_value`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L178-L181`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L178-L181) (4 LOC)

```python
@property
@abstractmethod
def effect_value(self) -> Any
```

**Explanation:** The value of the effect whose probability the question asks for.

**Returns:** `Any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.causal_reasoning.mutagenesis.do_query.CountCausesMutagenicity.effect_value`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesMutagenicity.effect_value`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesElement.effect_value`, `experiments.causal_reasoning.mutagenesis.do_query.CountCausesTerminalAtom.effect_value`
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:584 (MutagenesisDoQuery._effect_probability)`

#### `MutagenesisQuestion.build`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L184-L187`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L184-L187) (4 LOC)

```python
@abstractmethod
def build(self) -> Any
```

**Explanation:** The grounding query, with its cause and its effect marked.

**Returns:** `Any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.causal_reasoning.mutagenesis.do_query.CountCausesMutagenicity.build`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesMutagenicity.build`, `experiments.causal_reasoning.mutagenesis.do_query.IndicatorCausesElement.build`, `experiments.causal_reasoning.mutagenesis.do_query.CountCausesTerminalAtom.build`
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:549 (MutagenesisDoQuery._grounded_against)`

#### `MutagenesisQuestion._molecule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L189-L215`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L189-L215) (27 LOC)

```python
def _molecule(self, **specified: Any) -> Any
```

**Explanation:** Template helper shared by all `MutagenesisQuestion` subclasses to construct an EQL `a(MutagenesisMolecule)` query with `self.atom_count` unspecified `MutagenesisAtom` parts and `self.bond_count` unspecified `MutagenesisBond` parts. Introspects dataclass fields of `MutagenesisMolecule` to default every scalar molecule field to `...`, overlays caller-provided `specified` markers (such as `cause` or `confounder`), and returns the assembled EQL expression.

**Contract (Docstring):** A molecule query leaving every atom's and every bond's own attributes open, so
that grounding has to retain the statistics over them rather than integrate them
out.

**Parameters:**
- `**specified`: `Any` — Molecule attributes to mark or fix; the rest are left open.

**Returns:** `Any` — The molecule query.

**Implementation Details:**
- Key calls: `a(MutagenesisMolecule)`, `a`, `attributes.update`, `fields`, `a(MutagenesisAtom)`, `range`, `a(MutagenesisBond)`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:268 (CountCausesMutagenicity.build)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:314 (IndicatorCausesMutagenicity.build)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:373 (IndicatorCausesElement.build)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:426 (CountCausesTerminalAtom.build)`

### Class `CountCausesMutagenicity`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L219-L273`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L219-L273) | **Bases:** `MutagenesisQuestion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 6 test

Does how many of something a molecule holds cause it to be mutagenic?

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `count` | `MoleculeCount` | *(required)* | What to count. |
| `adjusted_for` | `tuple[MoleculeAttribute, ...]` | `(MoleculeAttribute.INDICATOR_1,)` | The molecule attributes to adjust for. |

#### `CountCausesMutagenicity.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L235-L241`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L235-L241) (7 LOC)

```python
@property
def name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`):** What the question is called where answers are collected.

Read-only property returning `f'{self.count.value}_causes_mutagenicity_adjusting_{adjusting}'`.

**Returns:** `str` — Returns `f'{self.count.value}_causes_mutagenicity_adjusting_{adjusting}'`.

**Implementation Details:**
- Key calls: `'_and_'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:212 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:210 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:358 (IndicatorCausesElement._element_noun)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:109 (test_a_question_is_named_after_its_cause_and_what_it_adjusts_for)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:110 (test_a_question_is_named_after_its_cause_and_what_it_adjusts_for)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:136 (test_the_catalogue_asks_each_question_once)`

#### `CountCausesMutagenicity.asked`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L244-L253`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L244-L253) (10 LOC)

```python
@property
def asked(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`):** The question, in words.

Read-only property returning `f'Does how many {self.count.noun} a molecule holds cause it to be mutagenic, adjusting for {adjusting}?'`.

**Returns:** `str` — Returns `f'Does how many {self.count.noun} a molecule holds cause it to be mutagenic, adjusting for {adjusting}?'`.

**Implementation Details:**
- Key calls: `' and '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:159 (test_the_answer_reports_the_question_it_was_asked)`

#### `CountCausesMutagenicity.cause_variable_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L256-L257`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L256-L257) (2 LOC)

```python
@property
def cause_variable_name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`):** The name a fitted circuit gives the cause, to stratify the fit by.

Read-only property returning `self.count.circuit_variable_name`.

**Returns:** `str` — Returns `self.count.circuit_variable_name`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:119 (test_a_question_stratifies_the_fit_by_its_own_cause)`

#### `CountCausesMutagenicity.adjustment_variable_names`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L260-L261`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L260-L261) (2 LOC)

```python
@property
def adjustment_variable_names(self) -> tuple[str, ...]
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`):** The names a fitted circuit gives the variables to adjust for.

Read-only property returning `tuple((attribute.circuit_variable_name for attribute in self.adjusted_for))`.

**Returns:** `tuple[str, ...]` — Returns `tuple((attribute.circuit_variable_name for attribute in self.adjusted_for))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:111 (test_a_question_is_named_after_its_cause_and_what_it_adjusts_for)`

#### `CountCausesMutagenicity.effect_value`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L264-L265`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L264-L265) (2 LOC)

```python
@property
def effect_value(self) -> bool
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`):** The value of the effect whose probability the question asks for.

Read-only property returning `True`.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`

#### `CountCausesMutagenicity.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L267-L273`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L267-L273) (7 LOC)

```python
def build(self) -> Any
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`):** The grounding query, with its cause and its effect marked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Any` — Returns `query`.

**Implementation Details:**
- Key calls: `query.causes_effect`, `self._molecule`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`

### Class `IndicatorCausesMutagenicity`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L277-L319`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L277-L319) | **Bases:** `MutagenesisQuestion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 2 test

Does the `ind1` structural indicator cause mutagenicity, or does it only mark the
large molecules that are mutagenic for their size?

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `adjusted_for` | `tuple[MoleculeCount, ...]` | `(MoleculeCount.ATOMS,)` | The counts to adjust for. |

#### `IndicatorCausesMutagenicity.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L289-L291`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L289-L291) (3 LOC)

```python
@property
def name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`):** What the question is called where answers are collected.

Read-only property returning `f'indicator_1_causes_mutagenicity_adjusting_{adjusting}'`.

**Returns:** `str` — Returns `f'indicator_1_causes_mutagenicity_adjusting_{adjusting}'`.

**Implementation Details:**
- Key calls: `'_and_'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:212 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:210 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:358 (IndicatorCausesElement._element_noun)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:136 (test_the_catalogue_asks_each_question_once)`

#### `IndicatorCausesMutagenicity.asked`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L294-L299`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L294-L299) (6 LOC)

```python
@property
def asked(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`):** The question, in words.

Read-only property returning `f'Does the ind1 indicator cause a molecule to be mutagenic, adjusting for how many {adjusting} it holds?'`.

**Returns:** `str` — Returns `f'Does the ind1 indicator cause a molecule to be mutagenic, adjusting for how many {adjusting} it holds?'`.

**Implementation Details:**
- Key calls: `' and '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:159 (test_the_answer_reports_the_question_it_was_asked)`

#### `IndicatorCausesMutagenicity.cause_variable_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L302-L303`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L302-L303) (2 LOC)

```python
@property
def cause_variable_name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`):** The name a fitted circuit gives the cause, to stratify the fit by.

Read-only property returning `MoleculeAttribute.INDICATOR_1.circuit_variable_name`.

**Returns:** `str` — Returns `MoleculeAttribute.INDICATOR_1.circuit_variable_name`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:127 (test_the_indicator_question_adjusts_for_the_size_of_the_molecule)`

#### `IndicatorCausesMutagenicity.adjustment_variable_names`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L306-L307`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L306-L307) (2 LOC)

```python
@property
def adjustment_variable_names(self) -> tuple[str, ...]
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`):** The names a fitted circuit gives the variables to adjust for.

Read-only property returning `tuple((count.circuit_variable_name for count in self.adjusted_for))`.

**Returns:** `tuple[str, ...]` — Returns `tuple((count.circuit_variable_name for count in self.adjusted_for))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:130 (test_the_indicator_question_adjusts_for_the_size_of_the_molecule)`

#### `IndicatorCausesMutagenicity.effect_value`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L310-L311`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L310-L311) (2 LOC)

```python
@property
def effect_value(self) -> bool
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`):** The value of the effect whose probability the question asks for.

Read-only property returning `True`.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`

#### `IndicatorCausesMutagenicity.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L313-L319`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L313-L319) (7 LOC)

```python
def build(self) -> Any
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`):** The grounding query, with its cause and its effect marked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Any` — Returns `query`.

**Implementation Details:**
- Key calls: `query.causes_effect`, `self._molecule`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`

### Class `IndicatorCausesElement`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L323-L375`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L323-L375) | **Bases:** `MutagenesisQuestion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Does the `ind1` indicator cause one of a molecule's atoms to be of a given
element?

The cause is the molecule's own attribute and the effect is one atom's, so answering
it needs a model that keeps the atoms rather than only summarising them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `element` | `MutagenesisElement` | *(required)* | The element the atom is asked to be. |
| `atom_index` | `int` | `0` | Which of the listed atoms the effect is read on. |

#### `IndicatorCausesElement.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L343-L344`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L343-L344) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`):** What the question is called where answers are collected.

Read-only property returning `f'indicator_1_causes_{self._element_noun}_atom'`.

**Returns:** `str` — Returns `f'indicator_1_causes_{self._element_noun}_atom'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:212 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:210 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:358 (IndicatorCausesElement._element_noun)`

#### `IndicatorCausesElement.asked`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L347-L351`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L347-L351) (5 LOC)

```python
@property
def asked(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`):** The question, in words.

Read-only property returning `f"Does the ind1 indicator cause one of a molecule's atoms to be {self._element_noun}?"`.

**Returns:** `str` — Returns `f"Does the ind1 indicator cause one of a molecule's atoms to be {self._element_noun}?"`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`

#### `IndicatorCausesElement._element_noun`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L354-L358`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L354-L358) (5 LOC)

```python
@property
def _element_noun(self) -> str
```

**Explanation:** The element's name rather than its one-letter symbol, for reading.

**Returns:** `str` — Returns `self.element.name.lower()`.

**Implementation Details:**
- Key calls: `self.element.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:344 (IndicatorCausesElement.name)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:350 (IndicatorCausesElement.asked)`

#### `IndicatorCausesElement.cause_variable_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L361-L362`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L361-L362) (2 LOC)

```python
@property
def cause_variable_name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`):** The name a fitted circuit gives the cause, to stratify the fit by.

Read-only property returning `MoleculeAttribute.INDICATOR_1.circuit_variable_name`.

**Returns:** `str` — Returns `MoleculeAttribute.INDICATOR_1.circuit_variable_name`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`

#### `IndicatorCausesElement.adjustment_variable_names`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L365-L366`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L365-L366) (2 LOC)

```python
@property
def adjustment_variable_names(self) -> tuple[str, ...]
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`):** The names a fitted circuit gives the variables to adjust for.

Read-only property returning `()`.

**Returns:** `tuple[str, ...]` — Returns `()`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`

#### `IndicatorCausesElement.effect_value`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L369-L370`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L369-L370) (2 LOC)

```python
@property
def effect_value(self) -> MutagenesisElement
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`):** The value of the effect whose probability the question asks for.

Read-only property returning `self.element`.

**Returns:** `MutagenesisElement` — Returns `self.element`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`

#### `IndicatorCausesElement.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L372-L375`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L372-L375) (4 LOC)

```python
def build(self) -> Any
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`):** The grounding query, with its cause and its effect marked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Any` — Returns `query`.

**Implementation Details:**
- Key calls: `query.causes_effect`, `self._molecule`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`

### Class `CountCausesTerminalAtom`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L379-L430`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L379-L430) | **Bases:** `MutagenesisQuestion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Does how many of something a molecule holds cause one of its atoms to be terminal,
carrying a single bond?

The cause counts over the atoms and the effect is one atom's own attribute.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `count` | `MoleculeCount` | `MoleculeCount.BRANCHING_ATOMS` | What to count. |
| `atom_index` | `int` | `0` | Which of the listed atoms the effect is read on. |
| `bonds_of_a_terminal_atom` | `int` | `1` | How many bonds an atom carries to count as terminal. |

#### `CountCausesTerminalAtom.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L403-L404`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L403-L404) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`):** What the question is called where answers are collected.

Read-only property returning `f'{self.count.value}_causes_terminal_atom'`.

**Returns:** `str` — Returns `f'{self.count.value}_causes_terminal_atom'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:212 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:210 (MutagenesisQuestion._molecule)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:358 (IndicatorCausesElement._element_noun)`

#### `CountCausesTerminalAtom.asked`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L407-L411`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L407-L411) (5 LOC)

```python
@property
def asked(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`):** The question, in words.

Read-only property returning `f'Does how many {self.count.noun} a molecule holds cause one of its atoms to be terminal?'`.

**Returns:** `str` — Returns `f'Does how many {self.count.noun} a molecule holds cause one of its atoms to be terminal?'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.asked`

#### `CountCausesTerminalAtom.cause_variable_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L414-L415`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L414-L415) (2 LOC)

```python
@property
def cause_variable_name(self) -> str
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`):** The name a fitted circuit gives the cause, to stratify the fit by.

Read-only property returning `self.count.circuit_variable_name`.

**Returns:** `str` — Returns `self.count.circuit_variable_name`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.cause_variable_name`

#### `CountCausesTerminalAtom.adjustment_variable_names`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L418-L419`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L418-L419) (2 LOC)

```python
@property
def adjustment_variable_names(self) -> tuple[str, ...]
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`):** The names a fitted circuit gives the variables to adjust for.

Read-only property returning `()`.

**Returns:** `tuple[str, ...]` — Returns `()`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.adjustment_variable_names`

#### `CountCausesTerminalAtom.effect_value`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L422-L423`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L422-L423) (2 LOC)

```python
@property
def effect_value(self) -> int
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`):** The value of the effect whose probability the question asks for.

Read-only property returning `self.bonds_of_a_terminal_atom`.

**Returns:** `int` — Returns `self.bonds_of_a_terminal_atom`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.effect_value`

#### `CountCausesTerminalAtom.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L425-L430`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L425-L430) (6 LOC)

```python
def build(self) -> Any
```

**Explanation (Inherited from `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`):** The grounding query, with its cause and its effect marked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Any` — Returns `query`.

**Implementation Details:**
- Key calls: `query.causes_effect`, `self._molecule`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.causal_reasoning.mutagenesis.do_query.MutagenesisQuestion.build`

### Class `MutagenesisDoQuery`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L461-L588`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L461-L588) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Fits a relational circuit on molecules, grounds it against one question, and reads
the question's effect off every region of its cause.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `question` | `MutagenesisQuestion` | *(required)* | The question to ask. |
| `monte_carlo_sample_count` | `int` | `2000` | How many samples grounding draws when it retains a statistic over the parts. |
| `random_seed` | `int` | `0` | Seed applied to the global NumPy random state before grounding, which draws those samples. |

#### `MutagenesisDoQuery.run`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L483-L521`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L483-L521) (39 LOC)

```python
def run(self, training_molecules: list[MutagenesisMolecule]) -> DoQueryAnswer
```

**Explanation:** Executes a `MutagenesisQuestion` against `training_molecules` by grounding a stratified `RelationalCausalCircuit` via `_grounded_against`, running `backdoor_adjustment` both without adjustment variables (plain conditioning) and with resolved `_adjustment_variables(causal_circuit)`. Iterates over disjoint support regions extracted by `_extract_disjoint_regions_for_variable(cause_variable)`, computes conditioned and adjusted effect probabilities with `_effect_probability`, and returns a `DoQueryAnswer` with regions sorted by string description.

**Contract (Docstring):** Fit a circuit on the molecules and answer the question on it.

**Parameters:**
- `training_molecules`: `list[MutagenesisMolecule]` — Molecules to fit on.

**Returns:** `DoQueryAnswer` — The answer, one entry per region of the cause.

**Implementation Details:**
- Key calls: `DoQueryAnswer`, `len`, `tuple`, `sorted`, `CauseRegion`, `str`, `self._effect_probability`, `causal_circuit._extract_disjoint_regions_for_variable`, `causal_circuit.backdoor_adjustment`, `self._adjustment_variables` (+1 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:149 (branching_atoms_answer)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:225 (test_adjusting_for_nothing_leaves_the_conditioned_answer_alone)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:250 (test_every_question_of_the_catalogue_is_answered)`

#### `MutagenesisDoQuery._grounded_against`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L523-L550`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L523-L550) (28 LOC)

```python
def _grounded_against(self, training_molecules: list[MutagenesisMolecule]) -> RelationalCausalCircuit
```

**Explanation:** Fits a `RelationalProbabilisticCircuit` on `training_molecules` using `StratifiedLearning` stratified by `self.question.cause_variable_name` with a `JointProbabilityTree` learner and `self.monte_carlo_sample_count` grounding samples. Wraps the fitted model in `RelationalCircuitRegistry`, seeds NumPy with `self.random_seed`, and calls `registry.get_model(parameters=UnderspecifiedParameters(statement=self.question.build()))` to ground, register, and support-determinism-verify the resulting `RelationalCausalCircuit`.

**Contract (Docstring):** Fit a circuit whose class-level branches each hold one value of the cause, and
ground it against the question.

Stratifying by the cause is what lets the registration verify support
determinism: an unconstrained fit gives no guarantee that training rows sharing
a value of the cause end up under one branch, and two branches claiming one
value are rejected.

**Parameters:**
- `training_molecules`: `list[MutagenesisMolecule]` — Molecules to fit on.

**Returns:** `RelationalCausalCircuit` — The grounded circuit, with its cause and effect registered.

**Implementation Details:**
- Key calls: `registry.get_model`, `UnderspecifiedParameters`, `self.question.build`, `np.random.seed`, `RelationalCircuitRegistry`, `model.fit`, `RelationalProbabilisticCircuit`, `StratifiedLearning`, `JointProbabilityTree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:490 (MutagenesisDoQuery.run)`

#### `MutagenesisDoQuery._adjustment_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L552-L564`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L552-L564) (13 LOC)

```python
def _adjustment_variables(self, causal_circuit: RelationalCausalCircuit) -> list[Variable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `causal_circuit`: `RelationalCausalCircuit` — The grounded circuit to resolve against.

**Returns:** `list[Variable]` — One variable per attribute the question adjusts for.

**Implementation Details:**
- Key calls: `RelationalCausalCircuit.resolve_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:499 (MutagenesisDoQuery.run)`

#### `MutagenesisDoQuery._effect_probability`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L566-L588`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py#L566-L588) (23 LOC)

```python
def _effect_probability(self, interventional_circuit: Any, region: Event, effect_variable: Variable) -> float
```

**Explanation:** Read how likely the question's effect is on one region of the cause.

**Parameters:**
- `interventional_circuit`: `Any` — A joint circuit over the cause and the effect.
- `region`: `Event` — The region of the cause to truncate to.
- `effect_variable`: `Variable` — The effect's variable.

**Returns:** `float` — The truncated circuit's probability of the effect's value.

**Implementation Details:**
- Key calls: `float`, `truncated_circuit.probability`, `SimpleEvent.from_data({effect_variable: self.question.effect_value}).as_composite_set().fill_missing_variables_pure`, `SimpleEvent.from_data({effect_variable: self.question.effect_value}).as_composite_set`, `SimpleEvent.from_data`, `interventional_circuit.truncated`, `region.fill_missing_variables_pure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:509 (MutagenesisDoQuery.run)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:506 (MutagenesisDoQuery.run)`
