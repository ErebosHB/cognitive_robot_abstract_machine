[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.degree_of_freedom`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py) (336 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 9 classes, 0 top-level functions, 13 total functions/methods (12 active, 0 test-only, 1 unreferenced)

## Overview

Defines `DegreeOfFreedom`, `DegreeOfFreedomLimits`, `PositionLimitSide`, and symbolic `DegreeOfFreedomVariable` wrappers representing scalar world state variables, derivative bounds, and hardware-interface flags.

> **Module docstring:** Degrees of freedom of a world, their state variables and their limits.

## Contents

- **Classes:** [`DegreeOfFreedomVariableJSONKey`](#class-degreeoffreedomvariablejsonkey) (0 methods), [`DegreeOfFreedomVariable`](#class-degreeoffreedomvariable) (4 methods), [`PositionVariable`](#class-positionvariable) (0 methods), [`VelocityVariable`](#class-velocityvariable) (0 methods), [`AccelerationVariable`](#class-accelerationvariable) (0 methods), [`JerkVariable`](#class-jerkvariable) (0 methods), [`PositionLimitSide`](#class-positionlimitside) (0 methods), [`DegreeOfFreedomLimits`](#class-degreeoffreedomlimits) (4 methods), [`DegreeOfFreedom`](#class-degreeoffreedom) (5 methods)

## Classes

### Class `DegreeOfFreedomVariableJSONKey`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L28-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L28-L36) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The keys of the JSON a degree of freedom variable is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DegreeOfFreedomVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L40-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L40-L77) | **Bases:** `sm.FloatVariable` | **Decorators:** `@dataclass(eq=False, init=False)` | **Class references:** 6 prod, 0 test

A variable standing for one derivative of a degree of freedom.

It is serialized as a reference to its degree of freedom, so it is read back as the
variable of the degree of freedom with that id in the reading world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `derivative` | `ClassVar[Derivatives]` | *(required)* | The derivative of the degree of freedom this variable stands for. |
| `dof` | `DegreeOfFreedom` | `field(kw_only=True)` | Backreference. |

#### `DegreeOfFreedomVariable.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L58-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L58-L60) (3 LOC)

```python
def __init__(self, name: str, dof: DegreeOfFreedom)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` — The name of the variable.
- `dof`: `DegreeOfFreedom`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.dof`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.FloatVariable.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.FloatVariable.__init__`, `krrood.symbolic_math.symbolic_math.Scalar.__init__`

#### `DegreeOfFreedomVariable.resolve`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L62-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L62-L63) (2 LOC)

```python
def resolve(self) -> float
```

**Explanation:** Looks up and returns the current scalar float value of this symbolic DOF variable from `self.dof._world.state[self.dof.id][self.derivative]`. Currently unreferenced in production code.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DegreeOfFreedomVariable._value_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L65-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L65-L70) (6 LOC)

```python
def _value_to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to nested `to_json` calls.

**Returns:** `dict[str, Any]` — The JSON entries describing the value itself.

**Implementation Details:**
- Key calls: `WorldEntityReference(subject=DegreeOfFreedomVariableJSONKey.DEGREE_OF_FREEDOM).write`, `WorldEntityReference`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._value_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.FloatVariable._value_to_json`, `krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._value_to_json`

#### `DegreeOfFreedomVariable._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L73-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L73-L77) (5 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — The variable with the serialized id, if one was already deserialized from this document or is alive in this process, else a new one.

**Implementation Details:**
- Key calls: `WorldEntityReference(subject=DegreeOfFreedomVariableJSONKey.DEGREE_OF_FREEDOM).resolve`, `WorldEntityReference`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.FloatVariable._from_json`, `krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `PositionVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L81-L86`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L81-L86) | **Bases:** `DegreeOfFreedomVariable` | **Decorators:** `@dataclass(eq=False, init=False)` | **Class references:** 1 prod, 0 test

Describes the position of a degree of freedom.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VelocityVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L90-L95`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L90-L95) | **Bases:** `DegreeOfFreedomVariable` | **Decorators:** `@dataclass(eq=False, init=False)` | **Class references:** 1 prod, 0 test

Describes the velocity of a degree of freedom.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AccelerationVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L99-L104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L99-L104) | **Bases:** `DegreeOfFreedomVariable` | **Decorators:** `@dataclass(eq=False, init=False)` | **Class references:** 1 prod, 0 test

Describes the acceleration of a degree of freedom.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JerkVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L108-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L108-L113) | **Bases:** `DegreeOfFreedomVariable` | **Decorators:** `@dataclass(eq=False, init=False)` | **Class references:** 1 prod, 0 test

Describes the jerk of a degree of freedom.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PositionLimitSide`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L119-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L119-L133) | **Bases:** `IntEnum` | **Class references:** 5 prod, 9 test

Which of the two position limits of a degree of freedom is meant, valued by the
direction of motion that crosses it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DegreeOfFreedomLimits`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L137-L209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L137-L209) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

A class representing the limits of a degree of freedom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower` | `DerivativeMap[T]` | `field(default=None)` | Lower limits of the degree of freedom. |
| `upper` | `DerivativeMap[T]` | `field(default=None)` | Upper limits of the degree of freedom. |

#### `DegreeOfFreedomLimits.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L152-L154`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L152-L154) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that replaces `None` `lower` or `upper` fields with empty `DerivativeMap()` instances. This guarantees callers can safely index derivative bounds without null checks.

**Implementation Details:**
- Mutates state: `self.lower`, `self.upper`
- Key calls: `DerivativeMap`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DegreeOfFreedomLimits.from_position_range_and_speed`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L157-L181`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L157-L181) (25 LOC)

```python
@classmethod
def from_position_range_and_speed(cls, lower_position: T | None=None, upper_position: T | None=None, maximum_speed: T | None=None) -> Self
```

**Explanation:** Factory classmethod that builds a `DegreeOfFreedomLimits` instance with `lower_position` and `upper_position` bounds on the position derivative and symmetric `-maximum_speed` / `+maximum_speed` bounds on the velocity derivative. Higher derivatives (acceleration, jerk) are left unbounded (`None`). Heavily used by connection factories and URDF/MJCF parsers.

**Contract (Docstring):** Create limits that keep the position between the two bounds and the velocity within
the maximum speed in either direction.

**Parameters:**
- `lower_position`: `T | None` = `None` — The lowest position allowed, or `None` for no lower bound.
- `upper_position`: `T | None` = `None` — The highest position allowed, or `None` for no upper bound.
- `maximum_speed`: `T | None` = `None` — The largest absolute velocity allowed, which bounds the velocity in both directions, or `None` for no velocity bound.

**Returns:** `Self` — The limits with every other derivative left unbounded.

**Implementation Details:**
- Key calls: `cls`, `DerivativeMap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (18 sites) (cross-pkg: 0, intra-pkg: 18, dynamic: 0, tests: 37)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:862 (GazeboParser.parse_limits)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:735 (MJCFParser.parse_dof)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:729 (Sage10kDoor._create_hinge_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:725 (Sage10kDoor._create_hinge_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:132 (urdf_joint_to_limits)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:882 (USDStageParser._describe_joint)` (+12 more)
- Test references: `test/conftest.py:794 (_elevator_world_setup)`, `test/conftest.py:774 (_elevator_world_setup)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:269 (_elevator_navigation)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:256 (_elevator_navigation)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2475 (TestDiffDriveBaseGoal.test_a_base_moved_onto_a_lift_drives_relative_to_the_lift)` (+32 more)

#### `DegreeOfFreedomLimits.reached_position_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L183-L204`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L183-L204) (22 LOC)

```python
def reached_position_limits(self, *, position: float, range_fraction: float) -> list[PositionLimitSide]
```

**Explanation:** Determines which position bounds (`PositionLimitSide.LOWER` and/or `PositionLimitSide.UPPER`) a given `position` has reached within a tolerance of `range_fraction * (upper - lower)`. Returns an empty list immediately if either `lower.position` or `upper.position` is `None`. Used by robot/gripper controllers and tests to detect joint limit contact.

**Parameters:**
- `position`: `float` — A position of the degree of freedom these limits bound.
- `range_fraction`: `float` — How close to a position limit `position` counts as at that limit, as a fraction of the range between the two position limits.

**Returns:** `list[PositionLimitSide]` — Every position limit `position` lies at, none if one is missing.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:549 (StillProgressing.find_blocked_position_limits)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1627 (test_a_locked_degree_of_freedom_lies_at_both_position_limits)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1642 (test_limits_missing_a_position_limit_are_never_reached)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1654 (test_a_position_within_the_range_fraction_of_a_limit_lies_at_it)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1657 (test_a_position_within_the_range_fraction_of_a_limit_lies_at_it)`

#### `DegreeOfFreedomLimits.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L206-L209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L206-L209) (4 LOC)

```python
def __deepcopy__(self, memo)
```

**Explanation:** Creates an independent deep copy of `DegreeOfFreedomLimits` by deep-copying both its `lower` and `upper` `DerivativeMap` objects. Used when cloning DOFs or copying a `World`.

**Parameters:**
- `memo`

**Implementation Details:**
- Key calls: `DegreeOfFreedomLimits`, `deepcopy`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DegreeOfFreedom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L213-L336`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L213-L336) | **Bases:** `WorldEntityWithID`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A class representing a degree of freedom in a world model with associated
derivatives and limits.

This class manages a variable that can freely change within specified limits,
tracking its position, velocity, acceleration, and jerk. It maintains symbolic
representations for each derivative order and provides methods to get and set limits
for these derivatives.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `limits` | `DegreeOfFreedomLimits[float]` | `field(default=None)` | Lower and upper bounds for each derivative. |
| `variables` | `DerivativeMap[sm.FloatVariable]` | `field(default_factory=DerivativeMap, init=False)` | Symbolic representations for each derivative. |
| `has_hardware_interface` | `bool` | `False` | Whether this DOF is linked to a controller and can therefore respond to control commands.  E.g. the caster wheels of a PR2 have dofs, but they are not directly controlled. Instead a the omni drive connection is directly controlled and a low level controller translates these commands to commands for the caster wheels. A door hinge also has a dof that cannot be controlled.  > **Warning:** In a world, change it only through     `World.set_dofs_has_hardware_interface`: a direct assignment is not     recorded, published or rolled back, and a block holding only it changes nothing. |

#### `DegreeOfFreedom.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L251-L256`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L251-L256) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that ensures `self.limits` defaults to an empty `DegreeOfFreedomLimits()` and validates that `limits.lower.position <= limits.upper.position` when both are specified. Raises `InvalidConnectionLimits` if the lower position bound exceeds the upper bound.

**Implementation Details:**
- Mutates state: `self.limits`
- Key calls: `InvalidConnectionLimits`, `DegreeOfFreedomLimits`
- Raises: `InvalidConnectionLimits`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `DegreeOfFreedom.create_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L258-L275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L258-L275) (18 LOC)

```python
def create_variables(self)
```

**Explanation:** Creates a variable for each derivative, that refer to the corresponding values
of this dof.

**Implementation Details:**
- Key calls: `JerkVariable`, `str`, `PrefixedName`, `AccelerationVariable`, `VelocityVariable`, `PositionVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:356 (WorldState.add_degree_of_freedom)`

#### `DegreeOfFreedom.has_position_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L277-L283`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L277-L283) (7 LOC)

```python
def has_position_limits(self) -> bool
```

**Explanation:** Returns `True` if at least one of `self.limits.lower.position` or `self.limits.upper.position` is not `None`, and `False` otherwise (including if a `KeyError` occurs). Used cross-package by motion planners and kinematics utilities to distinguish continuous from bounded joints.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 4, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:48 (JointPositionReached.build_artifacts)`, `giskardpy/src/giskardpy/qp/dof_limits.py:503 (DegreeOfFreedomLimitProfiler.resolve_limits)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:171 (TestJointGoals.test_joint_goal)`

#### `DegreeOfFreedom.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L285-L297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L285-L297) (13 LOC)

```python
def __deepcopy__(self, memo)
```

**Explanation:** Returns a cloned `DegreeOfFreedom` preserving its `id`, `has_hardware_interface`, `_world` reference, and symbolic `variables` (since symbols with the same name are unique), while deep-copying its `name` and `limits`. Enables safe world/entity cloning without duplicating symbolic variables.

**Parameters:**
- `memo`

**Implementation Details:**
- Key calls: `DegreeOfFreedom`, `DegreeOfFreedomLimits`, `deepcopy`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DegreeOfFreedom._overwrite_dof_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L299-L336`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py#L299-L336) (38 LOC)

```python
def _overwrite_dof_limits(self, new_lower_limits: DerivativeMap[float], new_upper_limits: DerivativeMap[float])
```

**Explanation:** Tightens the DOF's lower and upper limits across all derivatives from `Derivatives.position` through `Derivatives.jerk` using `new_lower_limits` and `new_upper_limits`. For each derivative, non-`None` incoming bounds replace missing limits or tighten existing ones via `max` (for lower) and `min` (for upper); raises `MimicDofLimitOverwriteError` if `self.variables.position` is not a `FloatVariable` (i.e., a mimic expression).

**Contract (Docstring):** Overwrites the degree-of-freedom (DOF) limits for a range of derivatives.

This updates lower and upper limits based on the given new limits. For each
derivative, if the new limit is provided and it is more restrictive than the
original limit, the limit will be updated accordingly.

**Parameters:**
- `new_lower_limits`: `DerivativeMap[float]` — A mapping of new lower limits for the specified derivatives. If a new lower limit is None, no change is applied for that derivative.
- `new_upper_limits`: `DerivativeMap[float]` — A mapping of new upper limits for the specified derivatives. If a new upper limit is None, no change is applied for that derivative.

**Implementation Details:**
- Key calls: `Derivatives.range`, `max`, `min`, `isinstance`, `MimicDofLimitOverwriteError`
- Raises: `MimicDofLimitOverwriteError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1553 (AbstractRobot.tighten_dof_velocity_limits_of_1dof_connections)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1594 (AbstractRobot.tighten_dof_velocity_limits_proportionally)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1672 (test_overwrite_dof_limits)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1686 (test_overwrite_dof_limits)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1734 (test_overwrite_dof_limits_mimic)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1738 (test_overwrite_dof_limits_mimic)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1776 (test_overwrite_dof_limits_mimic)`
