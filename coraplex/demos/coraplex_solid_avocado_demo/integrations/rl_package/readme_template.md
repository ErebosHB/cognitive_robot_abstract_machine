# Solid avocado for reinforcement learning

A Hass avocado of three solid parts (skin, flesh and pit) as MuJoCo models, with what it
takes to make it as firm as any avocado from just picked to past eating. It needs only
`mujoco` and `numpy`; its tests also need `pytest`.

The package holds the model, not an environment: no observations, actions, rewards or
training.

## What is in it

| Path | What it is |
|---|---|
| `whole/model.xml` | The whole avocado, $model_stage, with the meshes of pit variant `v00` |
| `whole/scene.xml` | `model.xml` above a floor, with a keyframe `resting` that lays it on its side |
| `whole/stages/<stage>.xml` | The whole avocado at the middle of each stage of ripeness: skin painted and contacts as soft as there |
| `whole/variants/v00` to `$last_variant` | $variant_count pit variants: painted part meshes, convex shapes and `inertial.json` |
| `whole/textures/` | The paintings: the skin at each stage, the skin's bumps, the flesh and the pit |
| `segmented/model.xml` | The avocado pre-split into pieces held together by welds |
| `segmented/scene.xml` | The pre-split avocado above a floor, with the keyframe `resting` |
| `segmented/planes.json` | The planes it comes apart along, their welds and their sections |
| `params/ripeness_table.json` | How every property follows firmness, with units and sources; `schema.json` is its schema |
| `avocado_physics.py` | The force laws a MuJoCo model cannot express, as numpy functions |
| `randomize.py` | Sets ripeness and pit variant on a loaded model; names and reads the package's files |
| `tests/test_package.py` | The package's tests: run `pytest` in this folder |

## The avocado

The avocado's frame has its origin at the base, on the long axis, with z along the long
axis to the stem. It is $length cm long and $width cm wide.

| Part | Lightest (g) | Mean (g) | Heaviest (g) |
|---|---|---|---|
$mass_rows

The pit variants differ in the size, tilt and place of the pit and in the cavity the
flesh leaves for it; the skin and the outside are the same in all. Every variant has the
same bodies, geoms and meshes, so a model loads any variant's meshes.

### Names

| Name | What it is |
|---|---|
| `avocado`, `avocado_free` | The whole avocado's body and its free joint |
| `avocado_skin`, `avocado_flesh`, `avocado_pit` | The parts' geoms, meshes and materials, of class `avocado_visual`: seen, never colliding, group 2 |
| `avocado_collision_<n>` | The convex shapes skin and flesh collide through, of class `avocado_collision`, group 3; they give with ripeness |
| `avocado_pit_collision` | The convex shape the pit collides through, of the class of that name, group 3; as stiff at every ripeness |
| `avocado_base`, `avocado_stem` | Sites at the bottom and the top of the long axis |
| `avocado_equator` | Site on the long axis where the avocado is widest |
| `avocado_com` | Site at the centre of mass |
| `avocado_skin_<stage>` | The skin's painting at the middle of each stage of ripeness |

The pre-split avocado is halved round the pit, and each half cut across its long axis
$cross_cuts times. Its pieces' bodies are `avocado_x_minus_<i>` and `avocado_x_plus_<i>`,
numbered from the base up, and `avocado_pit`. Each has a free joint `<body>_free` and the
geoms `<body>_skin`, `<body>_flesh` and `<body>_collision_<n>`; the pit's are
`avocado_pit` and `avocado_pit_collision`. These welds hold them together:

| Weld | Holds | To |
|---|---|---|
$weld_rows

## Ripeness

Firmness F is the force in newtons a flat probe 5 cm across reaches when pressed 10 mm
into the whole avocado at its equator. It falls from $hard_firmness N just picked to
$overripe_firmness N past eating. Ripeness runs from 0 to 1, log-linear in firmness
between the boundaries of the stages unripe, ripe and overripe, whose middles lie at about
$unripe_middle, $ripe_middle and $overripe_middle N.

Every property follows firmness log-linearly, and varies between avocados as firm:

```text
s     = ln(F_hard / F) / ln(F_hard / F_overripe), clipped to 0..1
value = hard^(1 - s) * overripe^s * exp(e),   e ~ Normal(0, spread)
```

| Property | Hard | Overripe | Unit | Spread | Source |
|---|---|---|---|---|---|
$property_rows

| Constant | Value | Unit | What it is |
|---|---|---|---|
$constant_rows

`params/ripeness_table.json` holds the formula behind every function of
`avocado_physics.py`.

## What MuJoCo simulates, and what it does not

The models hold:

- the mass and inertia of the avocado and of every piece, as explicit `<inertial>`;
- collisions through convex shapes, with friction and torsional and rolling friction;
- contacts as soft as firmness makes the avocado: a steady press sinks into any body as
  far per newton as the standard press into the whole avocado (`contact_solref`,
  `contact_solimp`);
- the welds that hold the pre-split avocado together, which `data.eq_active` releases.

Your environment applies the rest, with `avocado_physics.py`:

- when a press bruises the flesh: `bruise_pressure`, `is_bruise`;
- how hard the flesh and skin resist a knife: `cutting_force`, with the edge lengths of
  `segmented/planes.json`;
- how hard the flesh resists a spoon: `scooping_force`;
- when the pit or scored skin lets go: `pit_adhesion_limits`, `peel_adhesion_limits`,
  against the load the weld carries.

## Examples

Run them in the package's folder.

### Load the avocado at a random ripeness

```python
import mujoco
import numpy as np

import randomize

model = mujoco.MjModel.from_xml_path("whole/scene.xml")
data = mujoco.MjData(model)
rng = np.random.default_rng(0)
fruit = randomize.apply_ripeness(
    model, firmness=randomize.sample_firmness(rng=rng), variant=3, rng=rng
)
mujoco.mj_resetDataKeyframe(model, data, model.key("resting").id)
print(fruit.stage, fruit.properties["bruising_pressure"])
```

`apply_ripeness` only writes into the model's fields, so call it at every reset. Without
`variant` the model keeps its weight; with it, the whole avocado weighs as that variant.

### Load a pit variant's meshes

```python
import randomize

spec = randomize.whole_avocado_spec(variant=7, stage="overripe")
model = spec.compile()
```

The spec can also be attached into a scene of your own with `mujoco.MjSpec.attach`.

### Many simulations at once

```python
import mujoco
import numpy as np

import randomize

model = mujoco.MjModel.from_xml_path("whole/model.xml")
rng = np.random.default_rng(0)
batch = randomize.batch_ripeness(
    model, firmness=randomize.sample_firmness(rng=rng, size=1024), rng=rng
)
print(batch.fields.geom_solref.shape)
```

Each of `batch.fields` has the shape of the model's field of the same name, with a
leading axis over the simulations: set them on an MJX or MuJoCo Warp model and map over
that axis.

### Let the halves come apart

```python
import mujoco

import randomize

model = mujoco.MjModel.from_xml_path("segmented/scene.xml")
data = mujoco.MjData(model)
mujoco.mj_resetDataKeyframe(model, data, model.key("resting").id)
planes = randomize.split_planes()
planes.planes[0].release(model=model, data=data)
for weld in planes.pit_adhesions[:1]:
    data.eq_active[model.equality(weld.name).id] = 0
```

The first plane halves the avocado round the pit; the others cut across it, from the base
up.

### How hard a knife is held back

```python
import numpy as np
import avocado_physics
import randomize

planes = randomize.split_planes()
sections = planes.planes[1].sections
depths = planes.depth_step * np.arange(len(sections["flesh"].edge_length))
fruit = randomize.ripeness_table().fruit_properties(firmness=20.0, rng=None)
force = avocado_physics.cutting_force(
    edge_in_skin=np.interp(0.012, depths, sections["skin"].edge_length),
    edge_in_flesh=np.interp(0.012, depths, sections["flesh"].edge_length),
    push_speed=0.02, draw_speed=0.05,
    skin_cutting_resistance=fruit["skin_cutting_resistance"],
    flesh_cutting_resistance=fruit["flesh_cutting_resistance"],
)
```

Here the knife's edge lies 12 mm deep in the cut across the long axis nearest the base.

### When a press bruises

Go on from the first example, after some steps:

```python
import mujoco
import numpy as np

import avocado_physics

wrench = np.zeros(6)
for index in range(data.ncon):
    mujoco.mj_contactForce(model, data, index, wrench)
    pressure = avocado_physics.bruise_pressure(
        force=wrench[0], radius=0.03, elastic_modulus=fruit.properties["elastic_modulus"]
    )
    bruising = fruit.properties["bruising_pressure"]
    if avocado_physics.is_bruise(pressure=pressure, bruising_pressure=bruising):
        print("bruised at", data.contact[index].pos)
```

0.03 m is the table's `contact_radius`, how curved the avocado is where it is pressed.

## Limits

- The pre-split avocado comes apart along its fixed planes only, and is cut from variant
  `v00`. MuJoCo cannot add bodies to a model while it runs, so a cut anywhere else needs
  the cutting simulation of the repository this package was written from.
- Its pieces' convex shapes keep 0.5 mm from every cut, so that welded pieces do not
  touch; pieces that rest on each other once released lie that far apart. Around the pit
  it takes many convex shapes, so it simulates about as fast as real time on one core.
- Contacts give and spring back: a press leaves no dent, and a bruise is only worked out,
  not shown.
- Only the skin's painting changes with ripeness; flesh and pit look the same at every
  stage.
- The MJX and MuJoCo Warp tests only check that the models load.
- Values whose source says estimate were not measured.

## Regenerating the package

In the repository the package was written from, with its environment:

```bash
python coraplex/demos/coraplex_solid_avocado_demo/export_rl_package.py --out <folder> --variants $variant_count --seed 0
```

`--cross-cuts` sets how often each half is cut across, and `--usd` also writes the whole
avocado at each stage of ripeness to `usd/` for Isaac Sim.
