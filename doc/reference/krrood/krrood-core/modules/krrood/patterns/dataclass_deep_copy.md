[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.dataclass_deep_copy`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py) (60 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `DeepCopyOfField` (`SHARED`) and `DataclassDeepcopyMixin(Mixin, Interface)` for dataclasses that must be deep-copied by re-invoking their constructor (`self.__class__(**...)`) over `init=True` fields rather than raw `__dict__` cloning. Fields annotated with `field(metadata={DeepCopyOfField: DeepCopyOfField.SHARED})` preserve object identity across copies (preventing back-reference recursion and sharing immutable or world-level references), while all other constructor fields are deep-copied with shared `memo` tracking.

> **Module docstring:** Deep copies of dataclasses built through their constructors.

## Contents

- **Classes:** [`DeepCopyOfField`](#class-deepcopyoffield) (0 methods), [`DataclassDeepcopyMixin`](#class-dataclassdeepcopymixin) (1 methods)

## Classes

### Class `DeepCopyOfField`

**Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py:L19-L30`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py#L19-L30) | **Bases:** `Enum` | **Class references:** 3 prod, 2 test

How a deep copy by `DataclassDeepcopyMixin` treats a constructor field, given
as the field's metadata under this enum, as in ``field(metadata={DeepCopyOfField:

DeepCopyOfField.SHARED})``.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DataclassDeepcopyMixin`

**Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py:L33-L60`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py#L33-L60) | **Bases:** `Mixin`, `Interface` | **Class references:** 16 prod, 8 test

Mixin for dataclasses whose deep copy is constructed from deep copies of their
constructor fields, except those marked `DeepCopyOfField.SHARED`. An object
the copied fields reach more than once is copied once.

> **Warning:**
    A copied field that reaches back to the dataclass makes it impossible to copy,
    as the copy only exists once its constructor has run; mark such a field shared.

#### `DataclassDeepcopyMixin.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py:L44-L60`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py#L44-L60) (17 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Deep-copies a dataclass instance by iterating `fields(self)` where `field_.init` is `True` and passing each field's value to `self.__class__(**...)`. Fields carrying `field_.metadata.get(DeepCopyOfField) is DeepCopyOfField.SHARED` are forwarded by reference as-is, while all other constructor fields are copied via `copy.deepcopy(getattr(self, field_.name), memo)` so shared subgraphs within the copy are duplicated only once.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The copies already made in this deep copy, by the id of the original.

**Returns:** `Self` — A copy constructed from the constructor fields, copied or shared.

**Implementation Details:**
- Key calls: `self.__class__`, `field_.metadata.get`, `getattr`, `copy.deepcopy`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:583 (measure_conditioning)`
