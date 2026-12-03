[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.reasoning.reasoner`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py) (66 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (1 active, 0 test-only, 1 unreferenced)

## Overview

Defines `ReasoningResult` (`UserDict`) and `CaseReasoner`, a lightweight wrapper around `krrood.ripple_down_rules.rdr.GeneralRDR` that loads the RDR model for a case's class name from `model_directory` and executes `rdr.classify(case=self.case, modify_case=True)`.

## Contents

- **Classes:** [`ReasoningResult`](#class-reasoningresult) (0 methods), [`CaseReasoner`](#class-casereasoner) (2 methods)

## Classes

### Class `ReasoningResult`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:L13-L13`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py#L13-L13) | **Bases:** `UserDict[str, Any]` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CaseReasoner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:L17-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py#L17-L66) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Uses Ripple Down Rules to infer concepts about a case.

The rules are read from the model directory and applied to the case, inferring every
concept they have a rule for:

>>> reasoner = CaseReasoner(case)
>>> inferred_concepts = reasoner.reason()
>>> inferred_attribute_values = inferred_concepts['attribute_name']

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `case` | `Any` | *(required)* | The case instance on which the reasoning is performed. |
| `result` | `ReasoningResult \| None` | `field(init=False, default=None)` | The latest result of the `reason` call. |
| `model_directory` | `str` | `field(default_factory=lambda: dirname(__file__))` | The directory where the rdr model folder is located. |

#### `CaseReasoner.rdr`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:L45-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py#L45-L55) (11 LOC)

```python
@cached_property
def rdr(self) -> GeneralRDR
```

**Explanation:** The Ripple Down Rules instance that is used for reasoning on the case concepts.

> **Note:** Each reasoner reads its own, since the rules keep the last case they
    classified in memory for as long as they are kept.

**Returns:** `GeneralRDR` — Returns `GeneralRDR(save_dir=self.model_directory, model_name=f'{self.case.__class__.__name__.lower()}_rdr')`.

**Implementation Details:**
- Key calls: `GeneralRDR`, `self.case.__class__.__name__.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:65 (CaseReasoner.reason)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:63 (WorldReasoner.reason)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:73 (test_each_reasoner_applies_rules_of_its_own)`

#### `CaseReasoner.reason`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:L57-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py#L57-L66) (10 LOC)

```python
def reason(self) -> dict[str, Any]
```

**Explanation:** Perform rule-based reasoning on the current semantic annotation and infer all
possible concepts.

**Returns:** `dict[str, Any]` — The inferred concepts as a dictionary mapping concept name to all inferred values of that concept.

**Implementation Details:**
- Mutates state: `self.result`
- Key calls: `self.rdr.classify`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
