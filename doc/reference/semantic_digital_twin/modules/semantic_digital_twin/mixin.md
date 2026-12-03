[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.mixin`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py) (137 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines `SimulatorAttributeName`, `SimulatorAdditionalProperty`, `UniqueSimulatorProperty`, and `HasSimulatorProperties` for attaching backend-specific physics/simulator attributes to world entities and shapes.

## Contents

- **Classes:** [`SimulatorAttributeName`](#class-simulatorattributename) (0 methods), [`SimulatorAdditionalProperty`](#class-simulatoradditionalproperty) (2 methods), [`UniqueSimulatorProperty`](#class-uniquesimulatorproperty) (0 methods), [`HasSimulatorProperties`](#class-hassimulatorproperties) (3 methods)

## Classes

### Class `SimulatorAttributeName`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L12-L21`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L12-L21) | **Bases:** `FieldMetadata` | **Decorators:** `@dataclass` | **Class references:** 16 prod, 2 test

Marks a field of a simulator property whose attribute the simulator spells
differently than the field is named.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_name` | `str` | *(required)* | The simulator's own name for the attribute. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorAdditionalProperty`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L25-L50`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L25-L50) | **Decorators:** `@dataclass` | **Class references:** 15 prod, 2 test

Class representing an additional property for a simulator.

#### `SimulatorAdditionalProperty.to_dict`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L30-L41`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L30-L41) (12 LOC)

```python
def to_dict(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The fields as a dictionary, each under the simulator's own name for it if the field declares one (see `SimulatorAttributeName`), else under its own.

**Implementation Details:**
- Key calls: `self._attribute_name`, `getattr`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2518 (MujocoPositionServoConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2534 (MujocoVelocityServoConverter._post_convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_simulator_property_dict.py:30 (test_fields_appear_under_the_simulators_name_where_one_is_declared)`, `test/semantic_digital_twin_test/test_adapters/test_simulator_property_dict.py:38 (test_a_geom_carries_its_masks_under_mujocos_names)`

#### `SimulatorAdditionalProperty._attribute_name`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L44-L50`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L44-L50) (7 LOC)

```python
@classmethod
def _attribute_name(cls, field_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_name`: `str` — One of this property's fields.

**Returns:** `str` — The simulator's name for it.

**Implementation Details:**
- Key calls: `SimulatorAttributeName.of_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/mixin.py:37 (SimulatorAdditionalProperty.to_dict)`

### Class `UniqueSimulatorProperty`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L54-L64`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L54-L64) | **Bases:** `SimulatorAdditionalProperty` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 0 test

A simulator property an entity carries at most one of, such as the physical
settings of one body or one geometry; a simulator reads exactly one and would
silently ignore the rest.

Properties an entity may carry several of, such as cameras or lights, are plain
`SimulatorAdditionalProperty`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasSimulatorProperties`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L77-L137`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L77-L137) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 0 test

Mixin class to add simulator additional properties to a data class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator_additional_properties` | `list[SimulatorAdditionalProperty]` | `field(default_factory=list, kw_only=True, repr=False)` | A list of additional properties for the simulator, it can contain properties of multiple simulators. Extend it with `add_simulator_property`, which keeps a `UniqueSimulatorProperty` from being attached twice. |

#### `HasSimulatorProperties.add_simulator_property`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L91-L102`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L91-L102) (12 LOC)

```python
def add_simulator_property(self, simulator_property: SimulatorAdditionalProperty) -> None
```

**Explanation:** Attach a property to this entity.

**Parameters:**
- `simulator_property`: `SimulatorAdditionalProperty` — The property to attach.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.simulator_additional_properties.append`, `self.check_simulator_property_attachable`
- Raises: `DuplicateSimulatorPropertyError` (If the property is a `UniqueSimulatorProperty` and one of its type is attached already.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 12, tests: 18)
- Overridden by: `semantic_digital_twin.world.World.add_simulator_property`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:772 (MJCFParser.parse_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:373 (MujocoVideoRecorder._attach_overview_camera)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1412 (World.add_simulator_property)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:307 (test_a_camera_is_built_into_the_body_it_is_attached_to)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:286 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:467 (test_builder_writes_a_light_attached_to_a_body)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:556 (test_builder_writes_a_geoms_contact_bitmasks)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:644 (test_contact_declarations_and_gravity_compensation_survive_a_round_trip)` (+13 more)

#### `HasSimulatorProperties.check_simulator_property_attachable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L104-L119`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L104-L119) (16 LOC)

```python
def check_simulator_property_attachable(self, simulator_property: SimulatorAdditionalProperty) -> None
```

**Explanation:** Check that `add_simulator_property` can attach a property to this entity,
without attaching it.

**Parameters:**
- `simulator_property`: `SimulatorAdditionalProperty` — The property to check.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.get_simulator_property_of_type`, `DuplicateSimulatorPropertyError`, `type`, `isinstance`
- Raises: `DuplicateSimulatorPropertyError` (If the property is a `UniqueSimulatorProperty` and one of its type is attached already.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/mixin.py:101 (HasSimulatorProperties.add_simulator_property)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1931 (World.merge_world)`

#### `HasSimulatorProperties.get_simulator_property_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/mixin.py:L121-L137`](../../../../../semantic_digital_twin/src/semantic_digital_twin/mixin.py#L121-L137) (17 LOC)

```python
def get_simulator_property_of_type(self, property_type: type[TUniqueSimulatorProperty]) -> TUniqueSimulatorProperty | None
```

**Explanation:** The property of `property_type` this entity carries.

**Parameters:**
- `property_type`: `type[TUniqueSimulatorProperty]` — The type of property to look up.

**Returns:** `TUniqueSimulatorProperty | None` — The property, or `None` if none of that type is attached.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 3, tests: 14)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2500 (MujocoGeneralActuatorConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2940 (MujocoBuilder._build_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2978 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2988 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3424 (MujocoBuilder._build_mujoco_body)`, `semantic_digital_twin/src/semantic_digital_twin/mixin.py:118 (HasSimulatorProperties.check_simulator_property_attachable)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:227 (test_a_geom_offers_only_the_friction_its_contact_dimensions_let_act)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:655 (test_contact_declarations_and_gravity_compensation_survive_a_round_trip)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:658 (test_contact_declarations_and_gravity_compensation_survive_a_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:57 (test_contact_parameters_reach_every_collision_geometry)`, `test/semantic_digital_twin_test/test_geometry/test_contact.py:75 (test_a_surface_leaves_the_geometrys_own_stiffness_and_impedance)` (+9 more)
