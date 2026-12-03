[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.interface`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/interface.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/interface.py) (38 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `Interface(ABC)`, CRAM's explicit nominal interface marker replacing `typing.Protocol` (which is banned by `krrood check`). Its `__new__` hook enforces via `Interface.is_interface(class_=cls)` (`Interface in class_.__bases__`) that any class directly declaring `Interface` as a base cannot be instantiated directly (raising `InterfaceInstantiationError`), while concrete subclasses implementing its declared attributes as fields or properties instantiate normally.

> **Module docstring:** Classes that declare what their subclasses provide without providing it.

## Contents

- **Classes:** [`Interface`](#class-interface) (2 methods)

## Classes

### Class `Interface`

**Source:** [`krrood/krrood-core/src/krrood/patterns/interface.py:L16-L38`](../../../../../../../krrood/krrood-core/src/krrood/patterns/interface.py#L16-L38) | **Bases:** `ABC` | **Class references:** 27 prod, 10 test

A class that declares the typed attributes and methods its subclasses provide, but
not how they are stored: each subclass decides whether an attribute is a field or a
property. It cannot be instantiated.

> **Note:**
    Never make an interface a dataclass, which turns its declarations into fields.
    Only a class naming `Interface` among its own bases is an interface.

#### `Interface.__new__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/interface.py:L27-L30`](../../../../../../../krrood/krrood-core/src/krrood/patterns/interface.py#L27-L30) (4 LOC)

```python
def __new__(cls, *args: Any, **kwargs: Any) -> Self
```

**Explanation:** Intercepts object allocation for `Interface` subclasses and checks `Interface.is_interface(class_=cls)` (`Interface in cls.__bases__`), raising `InterfaceInstantiationError(interface=cls)` if an interface itself is instantiated directly. Concrete subclasses that inherit from an interface without listing `Interface` among their own direct bases proceed to `super().__new__(cls)` normally.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `Self`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__new__`, `super`, `Interface.is_interface`, `InterfaceInstantiationError`
- Raises: `InterfaceInstantiationError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 18, tests: 12)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:220 (WorldEntityWithID._from_json)`
- Test references: `test/living_worlds.py:208 (LivingWorlds.create_and_record)`, `test/robokudo_test/test_camera_interface_observation.py:516 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:547 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:588 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:628 (test_rgbd_reader_stores_camera_observation)` (+7 more)

#### `Interface.is_interface`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/interface.py:L33-L38`](../../../../../../../krrood/krrood-core/src/krrood/patterns/interface.py#L33-L38) (6 LOC)

```python
@staticmethod
def is_interface(*, class_: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_`: `type` — The class to check.

**Returns:** `bool` — Whether the class names `Interface` among its own bases.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/interface.py:28 (Interface.__new__)`, `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:147 (SubClassSafeGeneric._is_declared_by_an_interface)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:234 (ORMatic.field_typed_interfaces)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:227 (ORMatic.field_typed_interfaces)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:301 (ORMatic._create_wrapped_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:896 (WrappedTable.is_interface)`
- Test references: `test/krrood_test/test_utils/test_object_reference.py:32 (test_an_identifier_and_a_name_are_interfaces)`
