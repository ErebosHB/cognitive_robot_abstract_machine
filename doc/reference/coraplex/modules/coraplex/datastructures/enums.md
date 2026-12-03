[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.datastructures.enums`

- **Source:** [`coraplex/src/coraplex/datastructures/enums.py`](../../../../../../coraplex/src/coraplex/datastructures/enums.py) (236 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 13 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Centralizes all enumerations used across `coraplex`, covering spatial standoff ratios (`ReachFraction`), perception backends and options (`PerceptionSource`, `DetectionTechnique`, `DetectionState`), debug RViz topics (`ActionTrialVisualization`), plan rewrite anchor placement (`InsertionPosition`), pouring geometry (`PouringSide`), kinematic joint classification (`JointType`), and tool-action trajectory options (`CuttingTechnique`, `SlicingPriority`, `ToolPathSegmentKind`, `WipingTechnique`, `MixingPattern`).

> **Module docstring:** Module holding all enums of CoraPlex.

## Contents

- **Classes:** [`ReachFraction`](#class-reachfraction) (0 methods), [`PerceptionSource`](#class-perceptionsource) (0 methods), [`ActionTrialVisualization`](#class-actiontrialvisualization) (0 methods), [`PouringSide`](#class-pouringside) (0 methods), [`JointType`](#class-jointtype) (0 methods), [`DetectionTechnique`](#class-detectiontechnique) (0 methods), [`DetectionState`](#class-detectionstate) (0 methods), [`InsertionPosition`](#class-insertionposition) (0 methods), [`CuttingTechnique`](#class-cuttingtechnique) (0 methods), [`SlicingPriority`](#class-slicingpriority) (0 methods), [`ToolPathSegmentKind`](#class-toolpathsegmentkind) (0 methods), [`WipingTechnique`](#class-wipingtechnique) (0 methods), [`MixingPattern`](#class-mixingpattern) (0 methods)

## Classes

### Class `ReachFraction`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L12-L28`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L12-L28) | **Bases:** `FloatEnum` | **Class references:** 4 prod, 2 test

How far the robot stands off what it reaches for, as a fraction of the arm's length.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PerceptionSource`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L31-L44`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L31-L44) | **Bases:** `Enum` | **Class references:** 10 prod, 19 test

The kinds of source a perception query can be answered by.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ActionTrialVisualization`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L47-L61`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L47-L61) | **Bases:** `StrEnum` | **Class references:** 3 prod, 6 test

Where the world copy an action trial runs in is published while debugging, apart
from the world it copies.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PouringSide`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L64-L70`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L64-L70) | **Bases:** `StrEnum` | **Class references:** 8 prod, 4 test

The side of a target container, as the robot sees it, that is poured from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointType`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L73-L85`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L73-L85) | **Bases:** `Enum` | **Class references:** 0 prod, 0 test

Enum for readable joint types.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DetectionTechnique`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L88-L98`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L88-L98) | **Bases:** `int`, `Enum` | **Class references:** 9 prod, 22 test

Enum for techniques for detection tasks.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DetectionState`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L101-L108`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L101-L108) | **Bases:** `int`, `Enum` | **Class references:** 2 prod, 0 test

Enum for the state of the detection task.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InsertionPosition`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L111-L124`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L111-L124) | **Bases:** `Enum` | **Class references:** 16 prod, 32 test

When the nodes a sequential insertion inserts run relative to the anchor node.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CuttingTechnique`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L127-L143`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L127-L143) | **Bases:** `Enum` | **Class references:** 8 prod, 8 test

Enum for the techniques of cutting an object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SlicingPriority`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L146-L159`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L146-L159) | **Bases:** `Enum` | **Class references:** 6 prod, 4 test

Decides which slicing parameter is kept when the requested slice thickness and
number of cuts cannot both fit the object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ToolPathSegmentKind`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L162-L202`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L162-L202) | **Bases:** `Enum` | **Class references:** 14 prod, 17 test

Enum for the geometric pattern a tool path segment follows.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WipingTechnique`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L205-L221`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L205-L221) | **Bases:** `Enum` | **Class references:** 7 prod, 7 test

Enum for the techniques of wiping a surface.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MixingPattern`

**Source:** [`coraplex/src/coraplex/datastructures/enums.py:L224-L236`](../../../../../../coraplex/src/coraplex/datastructures/enums.py#L224-L236) | **Bases:** `Enum` | **Class references:** 6 prod, 3 test

Enum for the motion patterns of mixing the contents of a container.

*No methods defined directly on this class (pure data/enum/marker class).*
