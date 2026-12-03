[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.input_source`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py) (68 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 1 total functions/methods (0 active, 0 test-only, 1 unreferenced)

## Overview

Defines declarative input-source descriptors (`InputSource`, `RobotTopic`, `JointPositionSource`, `SimulatedJointPositionSource`, `BasePoseSource`, `SimulatedBasePoseSource`) that distinguish live ROS topic sources from world-simulated state.

## Contents

- **Classes:** [`InputSource`](#class-inputsource) (1 methods), [`RobotTopic`](#class-robottopic) (0 methods), [`JointPositionSource`](#class-jointpositionsource) (0 methods), [`SimulatedJointPositionSource`](#class-simulatedjointpositionsource) (0 methods), [`BasePoseSource`](#class-baseposesource) (0 methods), [`SimulatedBasePoseSource`](#class-simulatedbaseposesource) (0 methods)

## Classes

### Class `InputSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L11-L21`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L11-L21) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 2 test

Where a robot part is read from, either the world it stands in or the robot itself.

#### `InputSource.close`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L16-L21`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L16-L21) (6 LOC)

```python
def close(self) -> None
```

**Explanation:** Release the resources used to read the part.

Does nothing by default, as a source reading the world holds none.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `RobotTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L24-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L24-L32) | **Bases:** `StrEnum` | **Class references:** 2 prod, 7 test

Topics a robot publishes the state of its parts on, as spelled by every robot that
follows the ROS conventions.

> **Note:** A robot that names one of them differently spells it in its own topic enum.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointPositionSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L39-L42`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L39-L42) | **Bases:** `InputSource`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 11 test

Where the positions of a robot part's joints come from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatedJointPositionSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L46-L50`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L46-L50) | **Bases:** `JointPositionSource` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 9 test

A source that leaves the joint positions the world already holds, as the simulator
integrates them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BasePoseSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L57-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L57-L60) | **Bases:** `InputSource`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 2 test

Where the pose of a mobile base comes from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatedBasePoseSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L64-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py#L64-L68) | **Bases:** `BasePoseSource` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

A source that leaves the drive origin the world already holds, as the simulator
integrates it.

*No methods defined directly on this class (pure data/enum/marker class).*
