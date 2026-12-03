[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.contact`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py) (222 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 6 total functions/methods (5 active, 1 test-only, 0 unreferenced)

## Overview

Models surface contact physics (`ContactFriction`, `ContactStiffness`, `ContactImpedance`, `ContactParameters`) with presets such as `create_for_grasped_object` and batch application onto body collision geometries for physics simulators.

> **Module docstring:** What a shape's surface does in a contact: the friction it offers, and how stiffly and
how hard the contact resolves.

A physics engine reads these off the shape as a simulator property; a shape without them
gets the engine's own defaults.

## Contents

- **Classes:** [`ContactFriction`](#class-contactfriction) (1 methods), [`ContactStiffness`](#class-contactstiffness) (1 methods), [`ContactImpedance`](#class-contactimpedance) (1 methods), [`ContactParameters`](#class-contactparameters) (3 methods)

## Classes

### Class `ContactFriction`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L23-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L23-L48) | **Decorators:** `@dataclass` | **Class references:** 13 prod, 9 test

The friction a shape's surface offers in a contact, in the three coefficients a
physics engine resolves a contact with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sliding` | `float` | `1.0` | Friction along both axes of the tangent plane. |
| `torsional` | `float` | `0.005` | Friction around the contact normal. |
| `rolling` | `float` | `0.0001` | Friction around both axes of the tangent plane. |

#### `ContactFriction.to_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L44-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L44-L48) (5 LOC)

```python
def to_list(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The coefficients as sliding, torsional and rolling.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2987 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2985 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2980 (MujocoBuilder._build_shape)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:369 (test_place_multi)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:33 (test_contact_parameters_round_trip_through_their_list_forms)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:35 (test_contact_parameters_round_trip_through_their_list_forms)`

### Class `ContactStiffness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L52-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L52-L73) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 3 test

How stiff and how damped a contact is, as the time it takes to resolve a penetration
and the damping of that resolution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `time_constant` | `timedelta` | `timedelta(milliseconds=20)` | Time the contact takes to resolve a penetration; a smaller value is a stiffer contact. |
| `damping_ratio` | `float` | `1.0` | Damping of that resolution; `1` is critically damped. |

#### `ContactStiffness.to_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L69-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L69-L73) (5 LOC)

```python
def to_list(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The pair as time constant, in seconds, and damping ratio.

**Implementation Details:**
- Key calls: `self.time_constant.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2987 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2985 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2980 (MujocoBuilder._build_shape)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:369 (test_place_multi)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:36 (test_contact_parameters_round_trip_through_their_list_forms)`

### Class `ContactImpedance`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L77-L112`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L77-L112) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 3 test

How hard a contact pushes back as it is penetrated: the impedance rises from a
minimum at zero penetration to a maximum over a given width.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum` | `float` | `0.9` | Impedance at zero penetration, between 0 and 1; a higher value is a harder contact. |
| `maximum` | `float` | `0.95` | Impedance once the penetration reaches `width`. |
| `width` | `float` | `0.001` | Penetration, in metres, over which the impedance rises from minimum to maximum. |
| `midpoint` | `float` | `0.5` | Where along that width the rise is steepest, as a fraction of it. |
| `power` | `float` | `2.0` | How sharply the rise bends around the midpoint. |

#### `ContactImpedance.to_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L108-L112`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L108-L112) (5 LOC)

```python
def to_list(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The quintuple as minimum, maximum, width, midpoint and power.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2987 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2985 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2980 (MujocoBuilder._build_shape)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:369 (test_place_multi)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:34 (test_contact_parameters_round_trip_through_their_list_forms)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:37 (test_contact_parameters_round_trip_through_their_list_forms)`

### Class `ContactParameters`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L116-L222`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L116-L222) | **Bases:** `UniqueSimulatorProperty` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 16 test

The contact parameters a shape carries for a physical simulation: its friction and,
optionally, how stiffly and how hard its contacts resolve.

A physics engine combines the friction of two shapes in contact as the larger of the
two, so a contact is only as slippery as the grippier of its two sides.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `friction` | `ContactFriction` | *(required)* | Sliding, torsional and rolling friction. |
| `stiffness` | `ContactStiffness \| None` | `None` | How stiff and how damped the contacts are.  `None` is not "unspecified, use a default": it deliberately leaves whatever a geometry already declares untouched, so applying friction-only parameters (see `create_for_surface`) never resets a stiffness declared elsewhere. |
| `impedance` | `ContactImpedance \| None` | `None` | How hard the contacts push back as they are penetrated.  `None` is not "unspecified, use a default": it deliberately leaves whatever a geometry already declares untouched, so applying friction-only parameters (see `create_for_surface`) never resets an impedance declared elsewhere. |

#### `ContactParameters.create_for_grasped_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L149-L188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L149-L188) (40 LOC)

```python
@classmethod
def create_for_grasped_object(cls, sliding_friction: float=0.3, torsional_friction: float=0.05, rolling_friction: float=0.001, resolution_time_constant: timedelta=timedelta(milliseconds=8), minimum_impedance: float=0.96, maximum_impedance: float=0.99) -> ContactParameters
```

**Explanation:** Factory classmethod that returns a `ContactParameters` preset tuned for stable friction-based grasping in physics simulators. It constructs `ContactFriction` (elevated torsional `0.05` and rolling `0.001` friction with `0.3` sliding friction), stiff `ContactStiffness` (`8ms` penetration resolution time constant), and high `ContactImpedance` (`0.96` to `0.99`) so pinched objects do not sink into or pivot between gripper pads.

**Contract (Docstring):** The parameters that let a gripper pick an object up and hold it by friction.

The contacts are stiffer and harder than a physics engine's defaults, since a
soft contact lets a pinched object sink into the fingers and slip back out as
the arm lifts. The torsional and rolling friction are raised above the defaults
to keep a held object from pivoting between the pads.

**Parameters:**
- `sliding_friction`: `float` = `0.3` — The sliding friction coefficient; `0.3` approximates painted wood or plastic.
- `torsional_friction`: `float` = `0.05` — Friction around the contact normal, ten times the default so the object does not spin between the pads.
- `rolling_friction`: `float` = `0.001` — Friction around the tangent axes, ten times the default so the object does not roll out of the pads.
- `resolution_time_constant`: `timedelta` = `timedelta(milliseconds=8)` — How long a contact takes to resolve a penetration; 8ms is a stiff contact the fingers cannot sink into.
- `minimum_impedance`: `float` = `0.96` — How hard the contact pushes back at zero penetration.
- `maximum_impedance`: `float` = `0.99` — How hard it pushes back once fully penetrated.

**Returns:** `ContactParameters` — The parameters.

**Implementation Details:**
- Key calls: `cls`, `ContactFriction`, `ContactStiffness`, `ContactImpedance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:184 (MilkTransportDemonstration.populate_scene)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:420 (MontessoriScene._stand_piece)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:642 (test_contact_declarations_and_gravity_compensation_survive_a_round_trip)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:674 (test_a_shape_with_contact_parameters_resolves_all_of_its_friction)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:52 (test_contact_parameters_reach_every_collision_geometry)`, `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:366 (_carton_between_the_open_fingers)`

#### `ContactParameters.create_for_surface`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L191-L199`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L191-L199) (9 LOC)

```python
@classmethod
def create_for_surface(cls, sliding_friction: float=0.3) -> ContactParameters
```

**Explanation:** The friction of a surface loose objects rest on, with the default torsional and
rolling friction, since a surface is never pinched between fingers.

**Parameters:**
- `sliding_friction`: `float` = `0.3` — The sliding friction coefficient.

**Returns:** `ContactParameters` — The parameters.

**Implementation Details:**
- Key calls: `cls`, `ContactFriction`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_geometry/test_contact.py:73 (test_a_surface_leaves_the_geometrys_own_stiffness_and_impedance)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:86 (test_a_body_without_collision_geometry_is_skipped)`

#### `ContactParameters.apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L201-L222`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py#L201-L222) (22 LOC)

```python
def apply_to(self, bodies: Iterable[Body]) -> None
```

**Explanation:** Applies these contact parameters in place to every collision `Shape` of each `Body` in `bodies` that has collision geometry. If a geometry lacks a `ContactParameters` simulator property, a shallow dataclass copy (`replace(self)`) is attached; if one already exists, its `friction` is overwritten and its `stiffness` and `impedance` are updated only when non-`None` on `self`. Used across `coraplex` demos and simulation setups to configure graspable objects.

**Contract (Docstring):** Declare these parameters on every collision geometry of every body that has
collision geometry, in place: a geometry without contact parameters gets a copy
of these, one that has some keeps its own stiffness and impedance where these
leave them open.

**Parameters:**
- `bodies`: `Iterable[Body]` — The bodies to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `body.has_collision`, `geometry.get_simulator_property_of_type`, `geometry.add_simulator_property`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 4, tests: 68)
- Cross-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:184 (MilkTransportDemonstration.populate_scene)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:320 (MontessoriScene.build_world)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:362 (MontessoriScene._stand_the_board)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:419 (MontessoriScene._stand_piece)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:332 (setup_multi_robot_apartment)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:444 (physically_simulated_block_context)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:666 (tracy_turning_its_tool)`, `test/coraplex_test/test_tracy_montessori_demo.py:60 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/cramph_test/test_statechart/test_reported_node_states.py:154 (test_the_reported_states_reach_the_nodes_of_the_copy)` (+63 more)
