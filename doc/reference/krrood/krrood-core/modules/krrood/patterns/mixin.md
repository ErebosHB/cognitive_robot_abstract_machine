[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.mixin`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/mixin.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/mixin.py) (28 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Declares the `Mixin(ABC)` marker for behavior-only mixin classes and the `@dataclass(eq=False, repr=False, kw_only=True)` `ParameterMixin(Mixin)` base class for reusable parameter bundles that inject consistently named and typed dataclass fields into action and specification hierarchies (such as `coraplex` actions).

> **Module docstring:** Markers for classes that add behaviour or parameters to the classes inheriting them.

## Contents

- **Classes:** [`Mixin`](#class-mixin) (0 methods), [`ParameterMixin`](#class-parametermixin) (0 methods)

## Classes

### Class `Mixin`

**Source:** [`krrood/krrood-core/src/krrood/patterns/mixin.py:L13-L17`](../../../../../../../krrood/krrood-core/src/krrood/patterns/mixin.py#L13-L17) | **Bases:** `ABC` | **Class references:** 50 prod, 6 test

Marks a class as a mixin: a class that adds behaviour to its subclasses without
deciding what they are.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParameterMixin`

**Source:** [`krrood/krrood-core/src/krrood/patterns/mixin.py:L24-L28`](../../../../../../../krrood/krrood-core/src/krrood/patterns/mixin.py#L24-L28) | **Bases:** `Mixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 3 test

Marks a mixin that adds parameters, as dataclass fields, to the classes inheriting
it, so that a parameter has the same name, type and meaning in each of them.

*No methods defined directly on this class (pure data/enum/marker class).*
