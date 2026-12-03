[Master Index](../../../../../../README.md) / [Package Guide (`root`)](../../../../../README.md)

# Module `.claude.skills.cram-live-session.templates.robocasa_session`

- **Source:** [`.claude/skills/cram-live-session/templates/robocasa_session.py`](../../../../../../../../.claude/skills/cram-live-session/templates/robocasa_session.py) (69 lines)
- **Package / Subpackage:** `.claude`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (0 active, 0 test-only, 1 unreferenced)

## Overview

Default session-initialization template executed in raw mode by `live_kernel.py start` to bootstrap an interactive RoboCasa kitchen simulation inside the remote IPython kernel. Across three `# %% cell` sections, it loads RoboCasa `LayoutType.LAYOUT001`/`StyleType.STYLE001` with relaxed MuJoCo version assertions, spawns a `PR2` robot (`world`, `robot`, `arm`), launches a headless stepped `MujocoSim` advanced by 1 second, defines the `run(*actions)` helper for compiling and executing `cramph.Sequence` statecharts via `PhysicallySimulatedPlanExecutor`, and initializes `session = LiveSession(simulation=simulation)` with an initial `"composed"` checkpoint snapshot.

## Contents

- **Top-Level Functions:** [`run`](#run)

## Top-Level Functions

### `run`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`.claude/skills/cram-live-session/templates/robocasa_session.py:L45-L63`](../../../../../../../../.claude/skills/cram-live-session/templates/robocasa_session.py#L45-L63) (19 LOC)

```python
def run(*actions: StatechartNode) -> PlanOutcome
```

**Explanation:** Interactive session helper defined inside the IPython kernel namespace when `templates/robocasa_session.py` is loaded via `live_kernel.py start`. Wraps one or more `cramph.node.StatechartNode` actions into a `Sequence` inside a `Statechart` backed by a `StatechartContext` with `RobotAccess(robot=robot)`, compiles and executes it against the live `MujocoSim` using `PhysicallySimulatedPlanExecutor`, closes the executor to release resources, and returns the resulting `PlanOutcome`. Although statically unreferenced in Python modules, it is invoked interactively by developers and agents in subsequent live-session cells.

**Contract (Docstring):** Perform actions one after another in the physics.

**Parameters:**
- `*actions`: `StatechartNode` — The actions.

**Returns:** `PlanOutcome` — How the plan ended.

**Implementation Details:**
- Key calls: `executor.close`, `executor.attempt`, `executor.compile`, `statechart.add_node`, `Sequence`, `list`, `Statechart`, `PhysicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
