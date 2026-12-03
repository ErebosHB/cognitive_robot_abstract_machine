[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.goal_concept`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/goal_concept.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/goal_concept.py) (15 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the marker mixin `HasGoal` inherited by goal-bearing parameter mixins so `ConflictEdges` and causal graph analyzers can recognize which ancestor nodes represent semantic goals grouping lower-level tasks.

> **Module docstring:** The concept of a node taking a goal, which the parameter mixins of goals share.

## Contents

- **Classes:** [`HasGoal`](#class-hasgoal) (0 methods)

## Classes

### Class `HasGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/goal_concept.py:L12-L15`](../../../../../../giskardpy/src/giskardpy/motion_statechart/goal_concept.py#L12-L15) | **Bases:** `Mixin` | **Class references:** 8 prod, 0 test

Marks a node taking a goal, which the motion tasks below it work towards together.

*No methods defined directly on this class (pure data/enum/marker class).*
