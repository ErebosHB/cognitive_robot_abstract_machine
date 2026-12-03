[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.definitions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py) (55 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines core state and naming enums (`JointStateType`, `GripperState`, `TorsoState`, `StaticJointState`, `JointName`) used to categorize robot joint presets and gripper commands.

## Contents

- **Classes:** [`JointStateType`](#class-jointstatetype) (0 methods), [`GripperState`](#class-gripperstate) (0 methods), [`TorsoState`](#class-torsostate) (0 methods), [`StaticJointState`](#class-staticjointstate) (0 methods), [`JointName`](#class-jointname) (0 methods)

## Classes

### Class `JointStateType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py:L4-L4`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py#L4-L4) | **Bases:** `Enum` | **Class references:** 19 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GripperState`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py:L7-L39`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py#L7-L39) | **Bases:** `JointStateType` | **Class references:** 50 prod, 50 test

The states a gripper's joint states are labelled with.

A gripper declares a `semantic_digital_twin.datastructures.joint_state.JointState`
for each state it can be commanded into; specifications and motions select them by
these members.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TorsoState`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py:L42-L45`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py#L42-L45) | **Bases:** `JointStateType` | **Class references:** 48 prod, 50 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StaticJointState`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py:L48-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py#L48-L49) | **Bases:** `JointStateType` | **Class references:** 40 prod, 22 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointName`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py:L52-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/definitions.py#L52-L55) | **Bases:** `StrEnum` | **Class references:** 31 prod, 6 test

The names a robot's description gives its joints.

*No methods defined directly on this class (pure data/enum/marker class).*
