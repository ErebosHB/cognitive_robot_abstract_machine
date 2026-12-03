[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.connection_properties`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py) (209 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines physical joint dynamics (`JointDynamics`: armature, dry friction, damping) and position-servo actuator specifications (`ServoGains`, `JointServo`) attached to 1-DOF joints for physics simulation adapters.

## Contents

- **Classes:** [`JointDynamics`](#class-jointdynamics) (0 methods), [`ServoGains`](#class-servogains) (0 methods), [`JointServo`](#class-jointservo) (0 methods), [`JointDrive`](#class-jointdrive) (1 methods), [`VelocityServoGains`](#class-velocityservogains) (0 methods), [`DriveServos`](#class-driveservos) (0 methods), [`DriveVelocityLimits`](#class-drivevelocitylimits) (0 methods)

## Classes

### Class `JointDynamics`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L14-L54`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L14-L54) | **Decorators:** `@dataclass` | **Class references:** 17 prod, 11 test

Represents the dynamic properties of a joint.

.. math::

   \tau = J \ddot{q} + R_\mathrm{c}\mathrm{sign}(\dot{q}) + R_\mathrm{v}\dot{q}

where

:math:`\tau` : torque applied to the joint

:math:`J` : joint armature (inertia)

:math:`\ddot{q}` : joint acceleration

:math:`R_\mathrm{c}` : dry friction coefficient

:math:`R_\mathrm{v}` : damping coefficient

:math:`\dot{q}` : joint velocity

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `armature` | `float` | `0.0` | Additional inertia associated with movement of the joint that is not due to body mass.  This added inertia is usually due to a rotor (a.k.a armature) spinning faster than the joint itself due to a geared transmission. |
| `dry_friction` | `float` | `0.0` | Dry friction coefficient of the joint. |
| `damping` | `float` | `0.0` | Viscous friction coefficient of the joint. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ServoGains`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L58-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L58-L84) | **Decorators:** `@dataclass` | **Class references:** 44 prod, 14 test

How hard a position servo pulls its joint towards the position it was given.

.. math::

   \tau = \min(\tau_\mathrm{max}, K (q_\mathrm{set} - q) - D \dot{q})

where :math:`K` is the stiffness, :math:`D` the damping, :math:`q_\mathrm{set}` the
commanded position and :math:`\tau_\mathrm{max}` the torque limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stiffness` | `float` | *(required)* | Restoring torque per radian, or newton per metre, away from the set point. |
| `damping` | `float` | *(required)* | Opposing torque per radian per second the servo itself applies, on top of the joint's own passive damping. |
| `torque_limit` | `float` | *(required)* | The largest torque, or force, the servo may exert. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointServo`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L88-L106`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L88-L106) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

What a robot part declares for one of its joints to be driven by a position servo
in a physical simulation: the servo's gains, which become a
`semantic_digital_twin.world_description.world_entity.PositionServo`
actuator on the joint's degree of freedom, and the passive dynamics of the joint
itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gains` | `ServoGains` | *(required)* | How hard the servo pulls the joint towards the commanded position. |
| `dynamics` | `JointDynamics \| None` | `None` | The joint's own inertia and friction, felt on top of the servo's torque; `None` keeps those the robot's description states. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointDrive`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L110-L145`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L110-L145) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 3 test

What drives one joint in a physical simulation: a position servo, and the motor
turning the joint through its gearbox.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gains` | `ServoGains` | *(required)* | How hard the servo pulls the joint towards the commanded position. |
| `armature` | `float \| None` | `None` | The rotor inertia the motor adds to the joint through its gearbox; `None` keeps the armature the description states. |
| `joint_damping` | `float \| None` | `None` | The joint's own passive damping, on top of the servo's; `None` keeps the damping the description states. |

#### `JointDrive.servo_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L133-L145`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L133-L145) (13 LOC)

```python
def servo_for(self, connection: ActiveConnection1DOF) -> JointServo
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The joint to drive.

**Returns:** `JointServo` — The servo driving the joint, with the passive dynamics the description gives the joint, apart from the `armature` and `joint_damping` this drive states.

**Implementation Details:**
- Key calls: `JointServo`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:521 (ServoedRobotPart._setup_servos)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_servoed_robot_parts.py:59 (test_a_drive_that_overrides_nothing_keeps_the_described_dynamics)`, `test/semantic_digital_twin_test/test_robots/test_servoed_robot_parts.py:71 (test_a_drive_overrides_only_the_armature_and_joint_damping_it_states)`, `test/semantic_digital_twin_test/test_robots/test_servoed_robot_parts.py:139 (test_every_position_servo_of_a_robot_is_the_drive_of_one_of_its_parts)`

### Class `VelocityServoGains`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L149-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L149-L170) | **Decorators:** `@dataclass` | **Class references:** 13 prod, 5 test

How hard a velocity servo pushes its joint towards the velocity it was given.

.. math::

   \tau = \min(\tau_\mathrm{max}, D (\dot{q}_\mathrm{set} - \dot{q}))

where :math:`D` is the damping, :math:`\dot{q}_\mathrm{set}` the commanded velocity
and :math:`\tau_\mathrm{max}` the torque limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `damping` | `float` | *(required)* | Torque per radian per second, or force per metre per second, the servo exerts against the difference between the commanded and the actual velocity. |
| `torque_limit` | `float` | *(required)* | The largest torque, or force, the servo may exert. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DriveServos`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L174-L192`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L174-L192) | **Decorators:** `@dataclass` | **Class references:** 11 prod, 0 test

What a mobile base declares for its drive to be moved across the floor by velocity
servos in a physical simulation: one servo on each translational velocity the drive
is commanded with, and one on its yaw. The drive's odometry is then what the
physics makes of those velocities.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `translation_gains` | `VelocityServoGains` | *(required)* | How hard the servos on the translational velocities push the base towards its commanded velocity, in newton per metre per second. |
| `rotation_gains` | `VelocityServoGains` | *(required)* | How hard the servo on yaw turns the base towards its commanded angular velocity, in newton metre per radian per second. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DriveVelocityLimits`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py:L196-L209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connection_properties.py#L196-L209) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

How fast a drive may move a mobile base across the floor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `translation` | `float` | *(required)* | The fastest the base may move along the floor, in meter per second. |
| `rotation` | `float` | *(required)* | The fastest the base may turn about its yaw, in radian per second. |

*No methods defined directly on this class (pure data/enum/marker class).*
