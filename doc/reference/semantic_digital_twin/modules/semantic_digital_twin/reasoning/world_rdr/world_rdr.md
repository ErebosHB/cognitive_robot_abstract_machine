[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.reasoning.world_rdr.world_rdr`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py) (19 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (0 active, 1 test-only, 0 unreferenced)

## Overview

Generated top-level Ripple Down Rules dispatcher module exposing `classify(case: World, **kwargs)` which wraps `World` in a `Case` and delegates to `general_rdr_classify(classifiers_dict, case, **kwargs)`.

## Contents

- **Top-Level Functions:** [`classify`](#classify)

## Top-Level Functions

### `classify`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py:L16-L19`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py#L16-L19) (4 LOC)

```python
def classify(case: World, **kwargs) -> Dict[str, Any]
```

**Explanation:** Top-level Ripple Down Rules (RDR) entry point that wraps `case` (`World`) in a `Case` with `max_recursion_idx=3` if needed and delegates to `general_rdr_classify(classifiers_dict, case, **kwargs)` to evaluate all registered world RDR classifiers.

**Parameters:**
- `case`: `World`
- `**kwargs`

**Returns:** `Dict[str, Any]`

**Implementation Details:**
- Key calls: `general_rdr_classify`, `isinstance`, `create_case`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:262 (test_generated_semantic_annotations)`
