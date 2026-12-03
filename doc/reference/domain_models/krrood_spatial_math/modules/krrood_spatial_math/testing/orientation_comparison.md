[Master Index](../../../../../README.md) / [Package Guide (`domain_models/krrood_spatial_math`)](../../../README.md)

# Module `krrood_spatial_math.testing.orientation_comparison`

- **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py`](../../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py) (109 lines)
- **Package / Subpackage:** `domain_models/krrood_spatial_math`
- **Definitions:** 0 classes, 4 top-level functions, 4 total functions/methods (2 active, 2 test-only, 0 unreferenced)

## Overview

Provides numerical comparison helpers (`is_almost_equal`, `is_angle_almost_equal`) and rotation-equivalence assertions (`assert_same_orientation`, `assert_same_axis_angle`) for test suites. Accounts for quaternion double cover (`q == -q`), axis-angle sign-flip symmetry (`(axis, angle) == (-axis, -angle)`), angle wrapping via `shortest_angular_distance`, and arbitrary-axis identity rotations at angle zero.

> **Module docstring:** Assertions that two orientations describe the same rotation.

A quaternion and its negation, or an axis-angle pair and its flipped counterpart, are
written differently but count as the same.

## Contents

- **Top-Level Functions:** [`is_almost_equal`](#is_almost_equal), [`is_angle_almost_equal`](#is_angle_almost_equal), [`assert_same_orientation`](#assert_same_orientation), [`assert_same_axis_angle`](#assert_same_axis_angle)

## Top-Level Functions

### `is_almost_equal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:L18-L31`](../../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py#L18-L31) (14 LOC)

```python
def is_almost_equal(*, actual: Any, desired: Any, decimal: int) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `actual`: `Any` — Numbers, or a constant symbolic expression, to check.
- `desired`: `Any` — Numbers, or a constant symbolic expression, to check against.
- `decimal`: `int` — Number of decimal places that have to agree, as in `numpy.testing.assert_almost_equal`.

**Returns:** `bool` — Whether `actual` has the shape of `desired` and every element agrees with the one in `desired`.

**Implementation Details:**
- Key calls: `bool`, `np.all`, `np.abs`, `np.asarray(desired).astype`, `np.asarray`, `np.asarray(actual).astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:45 (is_angle_almost_equal)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:65 (assert_same_orientation)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:63 (assert_same_orientation)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:90 (assert_same_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:95 (assert_same_axis_angle)`
- Test references: `test/krrood_spatial_math_test/test_orientation_comparison.py:23 (test_a_scalar_is_not_almost_equal_to_a_vector)`, `test/krrood_spatial_math_test/test_orientation_comparison.py:31 (test_a_column_is_not_almost_equal_to_a_flat_vector)`, `test/krrood_spatial_math_test/test_orientation_comparison.py:41 (test_equal_vectors_are_almost_equal)`

### `is_angle_almost_equal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:L34-L45`](../../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py#L34-L45) (12 LOC)

```python
def is_angle_almost_equal(*, actual: Any, desired: Any, decimal: int) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `actual`: `Any` — Angle to check, in radians.
- `desired`: `Any` — Angle to check against, in radians.
- `decimal`: `int` — Number of decimal places that have to agree.

**Returns:** `bool` — Whether both angles describe the same direction.

**Implementation Details:**
- Key calls: `is_almost_equal`, `float`, `shortest_angular_distance`, `np.asarray(actual).astype(float).item`, `np.asarray(actual).astype`, `np.asarray`, `np.asarray(desired).astype(float).item`, `np.asarray(desired).astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:92 (assert_same_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:97 (assert_same_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:102 (assert_same_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:101 (assert_same_axis_angle)`
- Test references: `test/krrood_spatial_math_test/test_orientation_comparison.py:51 (test_angles_a_full_turn_apart_are_almost_equal)`, `test/krrood_spatial_math_test/test_orientation_comparison.py:58 (test_angles_on_either_side_of_pi_are_almost_equal)`, `test/krrood_spatial_math_test/test_orientation_comparison.py:65 (test_different_angles_are_not_almost_equal)`

### `assert_same_orientation`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:L51-L67`](../../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py#L51-L67) (17 LOC)

```python
def assert_same_orientation(actual_orientation: Any, desired_orientation: Any, decimal: int=6) -> None
```

**Explanation:** Asserts that two quaternions describe the same rotation, which a quaternion and its
negation both do.

**Parameters:**
- `actual_orientation`: `Any` — Quaternion to check, as x, y, z, w.
- `desired_orientation`: `Any` — Quaternion to check against, as x, y, z, w.
- `decimal`: `int` = `6` — Number of decimal places that have to agree.

**Returns:** `None`

**Implementation Details:**
- Key calls: `is_almost_equal`, `np.asarray(desired_orientation).astype`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:480 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:238 (test_reach_action_multi)`, `test/krrood_spatial_math_test/test_pose2d.py:146 (TestPose2DToPose.test_orientation_property)`, `test/krrood_spatial_math_test/test_spatial_types.py:2291 (TestQuaternion.test_slerp)`, `test/krrood_spatial_math_test/test_spatial_types.py:2312 (TestQuaternion.test_quaternion_multiply)` (+4 more)

### `assert_same_axis_angle`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:L70-L109`](../../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py#L70-L109) (40 LOC)

```python
def assert_same_axis_angle(actual_angle: Any, actual_axis: Any, expected_angle: Any, expected_axis: Any, decimal: int=6) -> None
```

**Explanation:** Test assertion verifying that two axis-angle pairs `(actual_angle, actual_axis)` and `(expected_angle, expected_axis)` represent the same SO(3) rotation up to `decimal` places (default 6). Accepts three equivalent forms: direct equality (mod `2*pi` via `is_angle_almost_equal`), simultaneously negated axis and angle (`(-axis, -angle)`), or both angles equivalent to zero with non-NaN axes; raises `AssertionError` otherwise. Used in `krrood_spatial_math` unit tests.

**Contract (Docstring):** Asserts that two axis-angle pairs describe the same rotation: either equal, or with
the axis flipped and the angle mirrored, or both a rotation by zero about any axis.

**Parameters:**
- `actual_angle`: `Any` — Angle to check, in radians.
- `actual_axis`: `Any` — Rotation axis to check.
- `expected_angle`: `Any` — Angle to check against, in radians.
- `expected_axis`: `Any` — Rotation axis to check against.
- `decimal`: `int` = `6` — Number of decimal places that have to agree.

**Returns:** `None`

**Implementation Details:**
- Key calls: `is_angle_almost_equal`, `np.any`, `np.isnan`, `is_almost_equal`, `np.asarray(expected_angle).astype(float).item`, `np.asarray(expected_angle).astype`, `np.asarray`, `np.asarray(actual_axis).astype`, `np.asarray(expected_axis).astype`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:434 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:199 (test_park_arms_multi)`, `test/krrood_spatial_math_test/test_spatial_types.py:336 (TestRotationMatrix.test_axis_angle_from_matrix)`, `test/krrood_spatial_math_test/test_spatial_types.py:352 (TestRotationMatrix.test_axis_angle_from_matrix2)`, `test/krrood_spatial_math_test/test_spatial_types.py:2344 (TestQuaternion.test_axis_angle_from_quaternion)` (+1 more)
