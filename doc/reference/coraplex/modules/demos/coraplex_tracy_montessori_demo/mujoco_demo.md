[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_tracy_montessori_demo.mujoco_demo`

- **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py) (104 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Stepped-physics runner (`MujocoRunner`) for the Tracy Montessori shape-sorting demo. Configures `MujocoSim` with 1 ms steps, elliptic friction cones, `impratio=10.0`, and `noslip_iterations=10`, settles the pieces for 1 second, and executes `ShapeSortingPlan` through `PhysicallySimulatedPlanExecutor`.

> **Module docstring:** The montessori demo carried out against MuJoCo physics, in a MuJoCo viewer.

Run it from this folder::

    python mujoco_demo.py

The physics is stepped from the control loop rather than from a thread of its own: every
tick of the controller writes its command into the world, the servos take it as their set
point, and the physics advances one cycle before the next tick reads the world back. That
is what `coraplex.plans.executors.PhysicallySimulatedPlanExecutor` has every
motion of a plan do.

## Contents

- **Classes:** [`MujocoRunner`](#class-mujocorunner) (1 methods)

## Classes

### Class `MujocoRunner`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:L31-L100`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py#L31-L100) | **Bases:** `DemoRunner` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Carries the sorting plan out against MuJoCo physics.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `headless` | `bool` | `False` | Whether the physics runs without a viewer. |
| `step_size` | `float` | `0.001` | How long one physics step lasts, in seconds. |
| `friction_cone` | `mujoco.mjtCone` | `mujoco.mjtCone.mjCONE_ELLIPTIC` | The friction cone the contacts use: the elliptic cone is the exact one, where the default pyramid only approximates it and lets a squeezed piece creep between the pads. |
| `impedance_ratio` | `float` | `10.0` | How much harder sliding is than pressing in: MuJoCo's own guidance for grasping with an elliptic cone; at the default of 1 a held piece slides out under its own weight despite a firm squeeze. |
| `no_slip_iterations` | `int` | `10` | Passes spent removing the slip soft contacts leave, so a held piece stays where the pads hold it. |
| `settling_duration` | `timedelta` | `timedelta(seconds=1)` | How long the pieces are left to come to rest on the table before the robot reaches for them. |

#### `MujocoRunner.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:L72-L100`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py#L72-L100) (29 LOC)

```python
def run(self) -> None
```

**Explanation:** Entry point for the stepped MuJoCo Tracy Montessori demo: builds Tracy's scene world, creates and starts a stepped `MujocoSim` with elliptic friction and no-slip settings, settles physics for `self.settling_duration`, compiles and executes `ShapeSortingPlan` via `PhysicallySimulatedPlanExecutor`, and unconditionally stops the simulation in `finally`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `simulation.step_simulation`, `PhysicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `executor.compile`, `ShapeSortingPlan(scene=self.scene).build`, `ShapeSortingPlan`, `executor.execute`, `executor.close`, `simulation.stop_simulation` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:104 (<module>)`
