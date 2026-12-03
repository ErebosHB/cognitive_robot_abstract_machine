[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.composite.facing`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/facing.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/facing.py) (28 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FaceAndLookAtAction`, a minimal two-step `SequentialAction` that turns the robot's base toward a target via `FaceAtAction` and then orients the robot's camera onto the target via `LookAtAction`. Used as a shared building block in `MoveAndPickUpAction`, `MoveAndPlaceAction`, and `MoveAndOpenAction`.

## Contents

- **Classes:** [`FaceAndLookAtAction`](#class-faceandlookataction) (1 methods)

## Classes

### Class `FaceAndLookAtAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/facing.py:L12-L28`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/facing.py#L12-L28) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 10 prod, 15 test

Turns the robot's base towards a target, then looks at it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `face_at` | `FaceAtAction` | *(required)* | The turn of the base towards the target. |
| `look_at` | `LookAtAction` | *(required)* | The look at the target once the base faces it. |

#### `FaceAndLookAtAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/facing.py:L27-L28`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/facing.py#L27-L28) (2 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
