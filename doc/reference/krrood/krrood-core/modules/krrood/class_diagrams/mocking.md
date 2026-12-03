[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.mocking`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/mocking.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/mocking.py) (22 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides lightweight base markers `MockedModule` and `MockedClass` (whose `__new__` always raises `MockedClassInstantiationError`) used to represent non-instantiable placeholder classes and modules during diagramming and tests.

## Contents

- **Classes:** [`MockedModule`](#class-mockedmodule) (0 methods), [`MockedClass`](#class-mockedclass) (1 methods)

## Classes

### Class `MockedModule`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/mocking.py:L7-L10`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/mocking.py#L7-L10) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Base class for mocking modules.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MockedClass`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/mocking.py:L14-L22`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/mocking.py#L14-L22) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 1 test

Base class for mocking classes.

Cannot be instantiated (will raise an error).

#### `MockedClass.__new__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/mocking.py:L21-L22`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/mocking.py#L21-L22) (2 LOC)

```python
def __new__(cls, *args, **kwargs)
```

**Explanation:** Always raises `MockedClassInstantiationError` to guarantee that placeholder `MockedClass` subclasses can never be instantiated at runtime.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `MockedClassInstantiationError`
- Raises: `MockedClassInstantiationError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 19, tests: 12)
- Polymorphic/dynamic production references: `cramph/src/cramph/data_types.py:83 (LifeCycleValue.__new__)`, `cramph/src/cramph/data_types.py:135 (ObservationStateValue.__new__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:245 (SpatialType._copy_with_data)`, `krrood/krrood-core/src/krrood/patterns/interface.py:30 (Interface.__new__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:82 (Symbol.__new__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:271 (SymbolicExpression._node_for_new_position_)` (+13 more)
- Test references: `test/living_worlds.py:208 (LivingWorlds.create_and_record)`, `test/robokudo_test/test_camera_interface_observation.py:516 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:547 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:588 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:628 (test_rgbd_reader_stores_camera_observation)` (+7 more)
