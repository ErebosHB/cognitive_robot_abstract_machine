[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.tree_components.looping`

- **Source:** [`robokudo/src/robokudo/tree_components/looping.py`](../../../../../../robokudo/src/robokudo/tree_components/looping.py) (25 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines semantic alias decorators `BlockingCondition` and `LoopingDecorator` (both subclassing `py_trees.decorators.Condition`) to make blocking and looping control-flow intent explicit in RoboKudo behavior trees.

## Contents

- **Classes:** [`BlockingCondition`](#class-blockingcondition) (0 methods), [`LoopingDecorator`](#class-loopingdecorator) (0 methods)

## Classes

### Class `BlockingCondition`

**Source:** [`robokudo/src/robokudo/tree_components/looping.py:L4-L13`](../../../../../../robokudo/src/robokudo/tree_components/looping.py#L4-L13) | **Bases:** `Condition` | **Class references:** 0 prod, 0 test

Alias class which only provides some meaning to the standard py_trees Condition
class.

As "Condition" in the BT literature is usually defined as a leaf node and not as a
decorator which can implement loop-like Behaviour, the name can cause confusion.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LoopingDecorator`

**Source:** [`robokudo/src/robokudo/tree_components/looping.py:L16-L25`](../../../../../../robokudo/src/robokudo/tree_components/looping.py#L16-L25) | **Bases:** `Condition` | **Class references:** 0 prod, 0 test

Alias class which only provides some meaning to the standard py_trees Condition
class.

As "Condition" in the BT literature is usually defined as a leaf node and not as a
decorator which can implement loop-like Behaviour, the name can cause confusion.

*No methods defined directly on this class (pure data/enum/marker class).*
