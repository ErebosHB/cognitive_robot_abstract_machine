[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.called_positionally`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/called_positionally.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/called_positionally.py) (25 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides the zero-overhead `@called_positionally` identity decorator marking methods that external frameworks or Python itself invoke with positional arguments (such as custom decorators or callback hooks). Recognized by `krrood check`'s `PositionalParametersChecker` across `46` cross-package production sites in `coraplex`, `cramph`, `giskardpy`, `semantic_digital_twin`, and skills scripts to exempt those methods from the keyword-only parameter rule.

> **Module docstring:** The marker for methods that a caller outside the repository's control calls with
positional arguments.

## Contents

- **Top-Level Functions:** [`called_positionally`](#called_positionally)

## Top-Level Functions

### `called_positionally`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/called_positionally.py:L16-L25`](../../../../../../../krrood/krrood-core/src/krrood/patterns/called_positionally.py#L16-L25) (10 LOC)

```python
def called_positionally(method: MarkedMethod) -> MarkedMethod
```

**Explanation:** No-op identity decorator returning `method` unchanged at runtime while serving as an AST marker inspected by `krrood check`'s `PositionalParametersChecker`. Applied at `46` cross-package production call sites across `coraplex`, `cramph`, `giskardpy`, `semantic_digital_twin`, and live-session scripts for methods that third-party frameworks or Python invoke positionally.

**Contract (Docstring):** Marks *method* as taking its parameters positionally, such as a method applied as a
decorator, which Python calls with the decorated function. The keyword-only parameter
check of `krrood check` skips marked methods.

**Parameters:**
- `method`: `MarkedMethod` — The method to mark.

**Returns:** `MarkedMethod` — *method* unchanged.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (46 sites) (cross-pkg: 46, intra-pkg: 12, dynamic: 0, tests: 37)
- Cross-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:82 (KernelOutputLog.log_message)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:176 (FailureDiagnoser.diagnose_reported_runs)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:190 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:207 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:228 (FailureDiagnoser._)`, `cramph/src/cramph/plotters/interactive_graph.py:108 (StatechartGraphVisualizer._node_details)` (+40 more)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:310 (PositionalParametersChecker.may_be_called_positionally)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:305 (PositionalParametersChecker.may_be_called_positionally)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:89 (CodeStyleRules)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:195 (StoredObjectRow.insert_rows_of_new_objects)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:433 (StoredObjectRowHolder.register_owner_of_unloaded_parts)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/row_kernel_mixture.py:56 (RowKernelMixture.fit)` (+6 more)
- Test references: `test/coraplex_test/test_perception.py:546 (RecordedQueryServer.execute_callback)`, `test/cramph_test/test_executor/test_pacer.py:220 (SimulationOfSettlingJoints.step_simulation)`, `test/cramph_test/test_executor/test_pacer.py:229 (SimulationOfSettlingJoints.get_actuators_lengths)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1410 (CollisionCheckCountingObserver.on_compute_collisions)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1414 (CollisionCheckCountingObserver.on_world_model_update)` (+32 more)
