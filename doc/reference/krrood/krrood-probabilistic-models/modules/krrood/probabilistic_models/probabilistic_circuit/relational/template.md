[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.relational.template`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/template.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/template.py) (46 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the minimal abstract base class `RelationalDistributionTemplate`, which holds a shared fitted `template_distribution` (`RelationalProbabilisticCircuit`) and provides the static `_prefix_for_part` helper. Extracts a grounded part's variable namespace prefix from `part._variable_` when the query part is an `AbstractMatchExpression`, falling back to the part's stringified positional index otherwise.

> **Module docstring:** Common interface for fitted relational distribution templates.

## Contents

- **Classes:** [`RelationalDistributionTemplate`](#class-relationaldistributiontemplate) (1 methods)

## Classes

### Class `RelationalDistributionTemplate`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/template.py:L21-L46`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/template.py#L21-L46) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

A fitted distribution template of one relation, grounded once per query part.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `template_distribution` | `RelationalProbabilisticCircuit` | *(required)* | The fitted `RelationalProbabilisticCircuit` shared by every grounded part. |

#### `RelationalDistributionTemplate._prefix_for_part`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/template.py:L32-L46`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/template.py#L32-L46) (15 LOC)

```python
@staticmethod
def _prefix_for_part(part: Match, index: int) -> str
```

**Explanation:** The namespace prefix a grounded part's variables are renamed under.

**Parameters:**
- `part`: `Match` — The query part being grounded.
- `index`: `int` — Position of the part in its parent list; used as fallback prefix when `part` does not carry a symbolic variable.

**Returns:** `str` — The prefix taken from `part`'s variable, or `str(index)` when it carries none.

**Implementation Details:**
- Key calls: `isinstance`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:131 (MarkovChainDistributionTemplate._ground_and_rename_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:158 (ExchangeableDistributionTemplate.grounded_templates_of_parts)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1146 (test_rooms_of_one_shape_share_their_grounding)`
