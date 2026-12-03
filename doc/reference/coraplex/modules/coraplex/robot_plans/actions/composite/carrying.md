[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.composite.carrying`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/carrying.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/carrying.py) (57 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CarryAction`, a `ParallelAction` that drives the robot's mobile base via `NavigateAction` while keeping objects held by `holding_arms` upright and parking all remaining free arms. For each holding arm it instantiates GiskardPy's `KeepHeldBodyUpright` constraint (matching the held body's z-axis against `world.root`'s z-axis within `upright_threshold`), and if any arms are free it runs `ParkArmsAction` concurrently.

> **Module docstring:** Driving the robot's base with what it holds kept upright.

## Contents

- **Classes:** [`CarryAction`](#class-carryaction) (1 methods)

## Classes

### Class `CarryAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/carrying.py:L23-L57`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/carrying.py#L23-L57) | **Bases:** `ParallelAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 20 test

Drives the robot's base to a pose while every object `holding_arms` hold keeps
its z-axis pointing up and every other arm is parked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `navigate` | `NavigateAction` | *(required)* | The drive. |
| `holding_arms` | `list[Arm]` | *(required)* | The arms holding an object during the drive, even if they pick it up only just before it. |
| `upright_threshold` | `float` | `AlignPlanes.threshold` | Angle in radians between a held object's z-axis and the world's z-axis within which the object counts as upright. |

#### `CarryAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/carrying.py:L46-L57`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/carrying.py#L46-L57) (12 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `KeepHeldBodyUpright`, `ParkArmsAction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
