[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.float_enumeration`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/float_enumeration.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/float_enumeration.py) (19 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `FloatEnum(float, ReprEnum)`, a numeric enumeration base class mirroring `IntEnum` and `StrEnum` for floating-point constants such as tolerances, thresholds, and weights. Its members behave directly as `float` values in arithmetic, comparisons, and string formatting while remaining structured, searchable enum symbols.

> **Module docstring:** Enumerations of named numbers, such as limits and weights, whose members are used
wherever a float is expected.

## Contents

- **Classes:** [`FloatEnum`](#class-floatenum) (0 methods)

## Classes

### Class `FloatEnum`

**Source:** [`krrood/krrood-core/src/krrood/patterns/float_enumeration.py:L13-L19`](../../../../../../../krrood/krrood-core/src/krrood/patterns/float_enumeration.py#L13-L19) | **Bases:** `float`, `ReprEnum` | **Class references:** 11 prod, 2 test

An enumeration whose members are floats.

A member is the number it names: it compares, computes and converts to text as that
number does, like the members of `enum.IntEnum` and `enum.StrEnum`.

*No methods defined directly on this class (pure data/enum/marker class).*
