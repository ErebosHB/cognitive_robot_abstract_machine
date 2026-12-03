[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.weights`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/weights.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/weights.py) (63 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `DefaultWeights` priority scale (`WEIGHT_MAXIMUM = 10000`, `WEIGHT_ABOVE_COLLISION_AVOIDANCE = 2500`, `WEIGHT_COLLISION_AVOIDANCE = 50`, `WEIGHT_BELOW_COLLISION_AVOIDANCE = 1`, `WEIGHT_MINIMUM = 0`) and `VelocityScale` normalization constants (`TRANSLATION = 0.2`, `ROTATION = 0.4`, `JOINT = 1.0`) governing QP slack weighting.

## Contents

- **Classes:** [`DefaultWeights`](#class-defaultweights) (0 methods), [`VelocityScale`](#class-velocityscale) (0 methods)

## Classes

### Class `DefaultWeights`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/weights.py:L8-L37`](../../../../../../giskardpy/src/giskardpy/motion_statechart/weights.py#L8-L37) | **Bases:** `FloatEnum` | **Class references:** 32 prod, 47 test

The weights goals and tasks give their constraints, relative to the weight of
collision avoidance.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VelocityScale`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/weights.py:L43-L63`](../../../../../../giskardpy/src/giskardpy/motion_statechart/weights.py#L43-L63) | **Bases:** `FloatEnum` | **Class references:** 27 prod, 6 test

The speeds at which quantities typically change. A constraint on such a quantity
that is violated by this speed for the whole control horizon costs its weight,
whatever speed the constraint itself drives at.

*No methods defined directly on this class (pure data/enum/marker class).*
