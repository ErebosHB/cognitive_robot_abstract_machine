[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.binding_policy`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/binding_policy.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/binding_policy.py) (22 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `GoalBindingPolicy` enum (`Bind_at_build` vs. `Bind_on_start`) paired with `ForwardKinematicsBinding` to specify whether a goal's reference frame pose is captured once during statechart build or refreshed dynamically each time the node starts.

> **Module docstring:** When a motion reads the forward kinematics a goal is given relative to.

## Contents

- **Classes:** [`GoalBindingPolicy`](#class-goalbindingpolicy) (0 methods)

## Classes

### Class `GoalBindingPolicy`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/binding_policy.py:L8-L22`](../../../../../../giskardpy/src/giskardpy/motion_statechart/binding_policy.py#L8-L22) | **Bases:** `Enum` | **Class references:** 6 prod, 22 test

This policy should be used together with
`giskardpy.motion_statechart.forward_kinematics_binding.ForwardKinematicsBinding`.

*No methods defined directly on this class (pure data/enum/marker class).*
