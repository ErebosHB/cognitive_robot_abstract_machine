[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.field_of_view`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/field_of_view.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/field_of_view.py) (23 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `FieldOfView`, a dataclass storing horizontal and vertical angular camera extents in radians.

## Contents

- **Classes:** [`FieldOfView`](#class-fieldofview) (0 methods)

## Classes

### Class `FieldOfView`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/field_of_view.py:L9-L23`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/field_of_view.py#L9-L23) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 45 test

Represents the field of view of a camera sensor, defined by the vertical and
horizontal angles of the camera's view.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vertical_angle` | `float` | `field(default=np.pi / 2)` | The vertical angle of the camera's field of view, in radians. |
| `horizontal_angle` | `float` | `field(default=np.pi / 2)` | The horizontal angle of the camera's field of view, in radians. |

*No methods defined directly on this class (pure data/enum/marker class).*
