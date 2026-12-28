# Laboratory devices in MuJoCo

The laboratory devices #174 to #185 of `private_meshes`, one at a time in MuJoCo's viewer.
Each device sits on a lit floor. Every joint has a control slider, every loose part sits
welded in its seat and comes free when its weld is released: the probes, the tips in the
racks, the vials in the autosampler's tray and the trays themselves. The models are read from a checkout of
`private_meshes`, or downloaded at a pinned commit and checked.

## Contents

1. [Quick start](#quick-start)
2. [The devices](#the-devices)
3. [In the viewer](#in-the-viewer)
4. [The scene](#the-scene)
5. [Where the models come from](#where-the-models-come-from)
6. [What this adds to cram2](#what-this-adds-to-cram2)
7. [Tests](#tests)
8. [Limits](#limits)

## Quick start

Run it from this folder:

```bash
python demo.py bench_meter
python demo.py sample_cup --checkout ~/workspace/src/private_meshes
python demo.py --headless
```

The first command shows the bench meter until the viewer is closed. The second reads the
models from a checkout, for example to look at a model before it is published. The third
simulates every device for a second without a viewer, as CI does; `--headless` with a
device simulates only that one. `python demo.py --help` lists the devices.

## The devices

| Name on the command line | No. | What moves | Loose parts |
|---|---|---|---|
| `bottle_top_dispenser` | 174 | swivel, piston, sleeve, volume slider and lock, recirculation valve, nozzle, cap strap, nozzle cap | the dispenser, on its adapter |
| `laboratory_bottle` | 175 | nothing | cap, pouring ring |
| `adjustable_pipette` | 176 | button, volume ring, ejector, counter drums | tip |
| `pipette_tip_rack` | 177 | lid | the 96 tips |
| `refill_tip_rack` | 178 | carrier, lid | the insert with its lid; the 96 tips in it |
| `twist_button_pipette` | 179 | button, volume dial, button cap, ejector, height screw, calibration lock, counter drums | tip |
| `sample_cup` | 180 | nothing | cap |
| `disposable_syringe` | 181 | plunger | none |
| `syringe_filter` | 182 | nothing | none |
| `autosampler_syringe` | 183 | plunger | none |
| `bench_meter` | 184 | power button, arm base, lower and upper arm, tension knob | pH, conductivity and temperature probes |
| `gantry_autosampler` | 185 | x carriage, y arm, z slide, needle guide, plunger holder, cover, three drawers, terminal, jog wheel, select button | front and rear tray; four vials in the front tray, each with a cap that unscrews and lifts off |
| `gantry_autosampler_with_syringe` | 185 | as `gantry_autosampler`; the syringe #183 is fixed in the adapter and its plunger follows the plunger holder | as `gantry_autosampler` |

The pipettes are held 0.1 m above the floor, the syringes and the filter 0.05 m, as if
in a hand; the other devices stand on the floor. Each model's `README.md` in
`private_meshes` describes its joints, frames and loose parts.

## In the viewer

- **Control** (right panel): one slider for each joint, named after it. A joint coupled to
  another one, such as the counter drums or the parallel bars of the bench meter's arm,
  follows its slider.
- **Equality** (right panel, above Control): one weld for each loose part, named after
  the part. Untick it, and the part comes free: a pipette tip falls off its cone, a
  probe rests loose in its holder. A pipette's ejector stops at a tip its weld still
  holds and pushes off a released one. The unnamed entries (`equality 0`, …) couple
  joints to each other; leave them ticked.
- **Moving a part**: double-click it to select it, then drag with Ctrl and the right
  mouse button to pull it, or with Ctrl and the left one to turn it. This is how a
  released probe, tip or vial is taken out. The mouse pulls in the plane of the picture,
  so the viewer opens looking nearly level, 10 degrees down: dragging upwards pulls a
  probe straight out of its holder. Seen from far above, the pull slants, and a probe
  jams in its clip as a real one would. Drag well above the part: the pull grows with
  the distance and only lifts a part once it outweighs it.
- **Tips**: a tip in a rack touches nothing while its weld holds it, as the contacts of
  96 tips with the rack and each other would slow the simulation twenty-fold. Untick its
  weld, and it touches the rack, the floor and the other released tips, not the tips
  still in the rack. Open the lid first with `…_lid_joint`: under the closed lid a
  released tip rises 2 mm and then touches it.
- **Vials**: the front tray sits in the top drawer. Open it first with
  `gantry_autosampler_drawer_top_joint`; in the closed drawer a released vial rises 16 mm
  and then touches the housing. Each vial's cap turns with `…_vial_cap_joint` and lifts
  off with `…_vial_cap_lift_joint`, up to 50 mm, or 16 mm in the closed drawer.
- **Starting over**: load the keyframe `home` (Simulation panel, Key 0, Load key). Reset
  puts every loose part at the origin of the scene.

The demo logs the names of the sliders and the welds when it starts.

## The scene

`laboratory_devices/scene.py` sets a device up as follows:

- **Floor and light**: an infinite plane under the device, a light that casts shadows
  and a weaker one that fills them.
- **Mechanism and loose parts**: the mechanism is every part but the loose parts and
  what they hold. The simulation carries its weight, as its own joints and the stand do
  in reality; the loose parts have their weight.
- **Welds**: each loose part is a free body held to its seat by a weld with a time
  constant of 2 ms. MuJoCo's default of 20 ms lets a light part that carries a lid, or
  hangs on a moving arm, leave its seat by centimetres.
- **Servos**: each joint has a position servo, damped to close most of the way to a new
  position in 0.1 s without overshooting. A joint of the mechanism that slides its part
  has 2000 N/m. A joint of the mechanism that turns its part has 400 N·m/rad for each
  kilogram it moves, loose parts seated on it included, so a knob of a few grams is
  turned gently and the arm with its probes firmly. A joint that slides a part a loose
  part carries, such as a vial's cap lift, has 20 000 N/m for each kilogram it moves, so
  the cap sags 0.5 mm under its weight and does not shove the vial when it meets the
  housing. A joint that turns a part a loose part carries, such as the dispenser's swivel
  on its adapter or a vial's cap, has 2 N·m/rad and at most 0.05 N·m: a weld holds a
  light part only as stiffly as the part is heavy, and a stiffer or stronger servo would
  turn the loose part in its seat. The masses are counted as MuJoCo counts them, every
  body weighing at least 1 g. Only these servos are limited.
- **Contacts**: each assembly of several bodies, the mechanism and each loose part with
  what it holds, has a contact category of its own. It touches the floor and every
  other assembly, never itself, as its parts overlap where they meet. The loose parts of
  a single body share one category and touch each other too. The device's surfaces have
  a friction of 0.3 on each other; the floor keeps MuJoCo's 1.0, and two surfaces in
  contact take the larger of their two frictions. Every contact, the floor's too, pushes
  its surfaces apart with a time constant of 2 ms, as a weld pulls. With MuJoCo's
  default of 20 ms, a tip dropped 2 cm into its hole sinks 5 mm through the ledge its
  collar rests on, and a pipette's ejector sinks into the tip it pushes.
- **Contents**: the pieces a device's `contents.json` lists are loose parts welded into
  its contents holder, named after their places: the tips in the racks, as
  `pipette_tip_rack_A1_piece`, and the vials in the front tray, as
  `gantry_autosampler_front_1_vial_body`.

`laboratory_devices/inspection.py` simulates the scene with a step of 0.5 ms and the
`implicitfast` integrator, which takes the servos' damping into its step. The tip racks
solve their constraints by conjugate gradients, which hold their 96 welded tips as well
as Newton's method in a ninth of its time; the other devices use Newton's method, as
conjugate gradients let a turning vial cap blow the autosampler's scene apart. While
the viewer is open, the simulation copies MuJoCo's poses back into the world ten times a
second instead of after every step. Every device then runs faster than real time; the
refill tip rack, the slowest, takes 13 ms for a frame of 17 ms. Building a tip rack's
scene takes about 30 s.

## Where the models come from

Without `--checkout`, `PublishedModels` in `laboratory_devices/models.py` downloads the
files of a device from `https://raw.githubusercontent.com/ErebosHB/private_meshes` at the
pinned commit, the first time the device is shown. It checks every file against its
SHA-256 digest in `resources/SHA256SUMS`, refuses a file that differs, and keeps the
files in the user's cache (`~/.cache/semantic_digital_twin/laboratory_devices/<commit>`).

To pin another commit, set `PublishedModels.commit` and write the digests from a
checkout of `private_meshes` at that commit:

```bash
cd ~/workspace/src/private_meshes
find objects/laboratory/{bottle_top_dispenser,laboratory_bottle,adjustable_pipette,pipette_tip_rack,refill_tip_rack,twist_button_pipette,sample_cup,disposable_syringe,syringe_filter,autosampler_syringe,bench_meter,gantry_autosampler} \
  -type f \( -path '*/assets/*' -o -name '*.urdf' -o -name contents.json -o -name LICENSE.txt -o -name NOTICE.md \) \
  | LC_ALL=C sort | xargs sha256sum \
  > <cram2>/coraplex/demos/coraplex_laboratory_devices_demo/resources/SHA256SUMS
```

The models are BSD-3-Clause licensed; see `NOTICE.md` and `LICENSE.txt` in each model's
folder, which are downloaded with it.

## What this adds to cram2

| Where | What it adds |
|---|---|
| `coraplex/demos/coraplex_laboratory_devices_demo` (this folder) | `demo.py`, the command line; `laboratory_devices`, the devices, the models, the scene and its simulation; `resources/SHA256SUMS`; `test_demo.py`, which CI runs. |
| `semantic_digital_twin.adapters.multi_sim` | `MujocoEquality` gains `name`, by which the viewer lists it, and `solver_reference` and `solver_impedance`, how stiffly it holds. A visual mesh whose materials are flat colours, as the models' glTF files are, becomes one geom for each colour (`PaintedPart`), as a MuJoCo geom carries one colour. A physically based material of a glTF file is read as its simple equivalent when its texture is looked up. |
| `krrood_image.color` | `Color.from_linear_red_green_blue`, for the linear colours of glTF materials. |
| `physics_simulators.mujoco_simulator` | The configuration option `solver`, MuJoCo's constraint solver, Newton's method unless given. |
| `.github/workflows/examples_and_demos.yml` | The demo runs headless in CI. |

## Tests

| File | What it covers |
|---|---|
| `test/coraplex_test/test_laboratory_devices_demo.py` | Downloading, checking and keeping the published files against a stand-in server; that the digests list every device's model and contents; the scene of a stand-in device (welds, servos and their stiffness and torque limits, gravity compensation, contact categories, friction and stiffness, loose pieces and the tips that touch nothing until released, the viewer's camera, sync rate and solver); and, in CI, that every published device keeps its loose parts seated while all its joints move halfway to their limits, that each joint gets there or stops where its part meets a seated part, and that a released tip dropped into its hole comes to rest in its seat. |
| `test/coraplex_test/test_demo_scripts.py` | That `test_demo.py` reports a failing demo. |
| `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py` | Painted parts, the name and the solver parameters of an equality constraint. |
| `test/krrood_image_test/test_color_construction.py` | `Color.from_linear_red_green_blue`. |
| `test/physics_simulators_test/test_mujoco_simulator.py` | The `solver` option. |

## Limits

- No liquids, valves or seals: a pipette draws nothing, and a loose part is held by its
  weld, not by a thread, a clip or a press fit. A released cap rests on its bottle and a
  released tip falls off its cone. A vial's cap turns and lifts on its sliders, not on a
  thread.
- A released tip passes through the tips still in their rack, which touch nothing.
- The cables of the bench meter and the autosampler are rigid. A probe taken out of its
  holder leaves its cable there.
- A joint driven into an obstacle pushes against it as hard as its servo allows; lowering
  the bench meter's arm far enough presses the probes into the floor.
- The viewer's Reset puts the loose parts at the origin; load the keyframe instead.
