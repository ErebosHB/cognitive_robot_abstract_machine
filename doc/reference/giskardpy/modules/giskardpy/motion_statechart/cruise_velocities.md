[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.cruise_velocities`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/cruise_velocities.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/cruise_velocities.py) (22 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `DefaultCruiseVelocity` `FloatEnum` providing default Cartesian approach speeds used by motion tasks when unspecified (`TRANSLATION = 0.4` m/s, `ROTATION = 1.2` rad/s).

## Contents

- **Classes:** [`DefaultCruiseVelocity`](#class-defaultcruisevelocity) (0 methods)

## Classes

### Class `DefaultCruiseVelocity`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/cruise_velocities.py:L8-L22`](../../../../../../giskardpy/src/giskardpy/motion_statechart/cruise_velocities.py#L8-L22) | **Bases:** `FloatEnum` | **Class references:** 7 prod, 7 test

The speeds Cartesian tasks hold on the way to their goals, until they slow down
close to them, unless told otherwise.

*No methods defined directly on this class (pure data/enum/marker class).*
