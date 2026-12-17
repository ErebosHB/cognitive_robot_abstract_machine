# The solid avocado

An avocado that robots can cut, peel, slice, scoop and reason about in simulation. Like
a real one it has three parts, skin, flesh and pit, held as exact solids in one MuJoCo
body. A knife cuts it exactly where its blade goes through, a spoon scoops exactly what
its bowl holds, and neither cuts the pit. How hard each tool has to push, how firmly the
pit and the skin stick, how far the fruit gives under a press and how easily it bruises
all follow from how ripe it is. Every piece is mirrored into a `semantic_digital_twin`
world, which can be published on ROS 2, stored in a database and told to KnowRob, and
the pieces can be written to USD for Isaac Sim, painted and labelled.

This folder holds five demonstrations and everything they are built from, and writes the
avocado as a package of its own for reinforcement learning. This README
also covers what the branch adds elsewhere in the repository.

## Contents

1. [What this adds to cram2](#what-this-adds-to-cram2)
2. [The avocado](#the-avocado)
3. [What it can be used for](#what-it-can-be-used-for)
4. [Quick start](#quick-start)
5. [The demonstrations](#the-demonstrations)
6. [The physics](#the-physics)
7. [The world of the pieces](#the-world-of-the-pieces)
8. [Publishing the pieces on ROS 2](#publishing-the-pieces-on-ros-2)
9. [Watching in cramera](#watching-in-cramera)
10. [What KnowRob knows and can answer](#what-knowrob-knows-and-can-answer)
11. [Opening the pieces in Isaac Sim](#opening-the-pieces-in-isaac-sim)
12. [Running the demonstrations in Isaac Sim](#running-the-demonstrations-in-isaac-sim)
13. [Handing it over to reinforcement learning](#handing-it-over-to-reinforcement-learning)
14. [How it works](#how-it-works)
15. [Tests](#tests)
16. [Limits](#limits)

## What this adds to cram2

| Where | What it adds |
|---|---|
| `coraplex/resources/objects/solid_avocado` | The avocado's MuJoCo model, `model.xml`. Its three watertight meshes are not in this repository: they are the produce avocado of `private_meshes` (`objects/produce/avocado`), which `demos/avocado_model.py` downloads at a pinned commit, checks and keeps in the user's cache. It is BSD-3-Clause licensed; see `NOTICE.md` and `LICENSE.txt` there. |
| `coraplex/demos/coraplex_solid_avocado_demo` (this folder) | The cuttable fruit, its texture over ripening, the forces of knife and spoon, adhesion and bruising, its paintings, twelve demonstrations, eight of them with the Tracy robot, the world of the pieces, publishing it on ROS 2, asking KnowRob about it, writing it to USD and handing it over to reinforcement learning as a package. The [file table](#files) lists every module. |
| `semantic_digital_twin.semantic_annotations` | The annotation `AvocadoPiece`. `Peel`, `Flesh` and `Pit` gain the qualities of how they give way, and `Fruit` a firmness. Two mixins: `IsCuttable`, for what a knife can cut (peel and flesh), and `IsAdherent`, for what sticks to what. |
| `semantic_digital_twin.semantic_annotations.qualities` | `PhysicalQuantity`, a quality of one positive quantity in a stated unit, which `MassDensity` and `PhysicalThickness` now build on. Seven qualities, each with a `Has…` mixin: `Firmness`, `CuttingResistance`, `ScoopingResistance`, `PeelStrength`, `ReleaseTorque`, `BruisingPressure` and `WorstBruisePressure`. `RipenessStage.holds`, whether a value lies in a stage. |
| `semantic_digital_twin.adapters.knowrob` | `KnowRobBridge`, which keeps an embedded KnowRob knowledge base knowing the semantic annotations of any world, not only the avocado's, and `KnowRobSession`. Its settings file ships as package data (`semantic_digital_twin/pyproject.toml`). |
| `test/coraplex_test/test_avocado_cutting.py` | 201 tests of the avocado. |
| `test/coraplex_test/test_avocado_rl_package.py` | 12 tests of the force laws as numpy functions and of the package for reinforcement learning. |
| `test/semantic_digital_twin_test` | `test_semantic_annotations/test_food_qualities.py` for the new qualities and mixins, and `test_adapters/test_knowrob_bridge.py` for the bridge. |
| `.github/workflows/examples_and_demos.yml` | The first four demonstrations run headless in CI. |
| `.gitignore` | The USD stages and paintings the export scripts write into this folder. |

No dependency is added. MuJoCo, manifold3d, trimesh, SciPy, scikit-image and Pillow are
already dependencies of the workspace. `usd-core` (an optional dependency of
`semantic_digital_twin`), ROS 2 Jazzy and KnowRob, built from source, are needed only for
writing USD, publishing and asking KnowRob.

## The avocado

### The real fruit

An avocado, here the Hass variety, has three parts:

- **Skin** (exocarp): a thin, waxy, pebbled rind over a layer of lignified stone cells,
  so it barely softens while the fruit ripens.
- **Flesh** (mesocarp): the part that is eaten. While the fruit ripens, enzymes break
  down the pectin and hemicellulose of its cell walls, and the flesh turns from firm to
  buttery; its firmness falls by one to two orders of magnitude.
- **Pit** (seed): two large cotyledons in a thin seed coat, too hard for a kitchen
  knife. In a ripe fruit it comes free when the halves are twisted.

By mass, a Hass avocado is 61–78 % flesh, 11–30 % pit and 7–15 % skin. Its skin turns
from green to purple-black as it ripens, but its colour does not tell its ripeness
reliably. Firmness does, which is why firmness sets everything here.

### The model

The model in `coraplex/resources/objects/solid_avocado` is one MuJoCo body of three
watertight meshes, about 11 cm long and 6.8 cm across. The meshes come from the produce
avocado of `private_meshes`, whose glTF parts are painted, y up and split at the seams
of their paintings; `AvocadoMeshes` in `demos/avocado_model.py` downloads them the first
time the model is loaded, checks their SHA-256 digests, turns them z up, joins them at
their seams and keeps them as OBJ files in the user's cache (the
`semantic_digital_twin/solid_avocado` folder of `platformdirs`' cache directory), one
folder for each commit. The first run therefore needs the network.

| Part  | Mass            | Density    |
|-------|-----------------|------------|
| Skin  | 34.6 g (13.4 %) | 1050 kg/m³ |
| Flesh | 190.6 g (74.0 %) | 960 kg/m³ |
| Pit   | 32.3 g (12.5 %) | 1150 kg/m³ |
| Whole | 257.6 g         |            |

The skin is about 1.5 mm thick and the pit about 4 cm long. The frame has its origin at
the base and its z axis along the long axis to the stem. The parts are only seen and
weighed: the fruit collides through convex shapes, and the pit, which is nearly convex,
as it is. The scene steps every 2 ms with MuJoCo's implicit-fast integrator and
elliptic friction cones.

Every run varies the avocado in three ways, all from one seed:

- **A different pit.** The pit gets a random size (85–110 % of the model's), position
  (up to 4 mm along the fruit and 2 mm across) and tilt (up to about 20°), and the cavity
  in the flesh is reshaped to fit it. A pit that would come closer than 1 mm to the skin
  is drawn again. Each run prints its seed, and `--seed` repeats that pit; in code,
  `random_pit=None` keeps the model's own pit.
- **A ripeness.** Its firmness is drawn between 200 N and 7 N, unless `--firmness` sets
  it; see [The physics](#the-physics).
- **A look.** It is painted from noise, so no two seeds look alike; see below.

### How it looks

Each demonstration paints its avocado (`appearance.py`). The skin is pebbled, with pale
dots while it is green, and turns from green to purple-black as the avocado ripens. The
flesh is bright green just under the skin and turns yellow-green and then pale yellow
deeper in, with fibres running from the stem to the base. The pit is brown, with lighter
patches and darker veins. The colour of each avocado strays a little from what its
ripeness gives, as real avocados do.

Where a point of a piece lies in its material's painting follows from where it lies in
the fruit: on the skin and the pit by its turn round the long axis and its height, in
the flesh by its depth under the skin. So a cut face shows the green rim and the yellow
middle wherever the knife went, and a piece keeps the look of the part of the fruit it
was cut from. Points are added inside cut faces, on rings in from their outline, so
that the colour can change across them. `appearance=None` gives each part one plain
colour.

## What it can be used for

- **Learning to cut, scoop, peel and pit.** The knife and the spoon meet forces that
  depend on ripeness. A tool that moves under forces stalls in the fruit when it pushes
  less hard than the material holds, so a policy has to learn from what it feels how hard
  to push. Every episode can draw another pit, ripeness and look from its seed. A cut
  that is never finished or a simulation that becomes unstable raises a named exception,
  a ready signal of failure. The demonstrations lead their tools by hand (mocap), which
  only reports the forces; for learning, put the tool under forces. To build learning
  environments without this workspace, `integrations/export_rl_package.py` writes the
  avocado as a package that needs only MuJoCo and numpy; see
  [Handing it over to reinforcement learning](#handing-it-over-to-reinforcement-learning).
- **Planning with knowledge about food.** The world of the pieces says what each piece
  is, which piece holds the pit, how ripe and firm the fruit is and how hard its parts
  are to cut, scoop or peel. KnowRob answers the same as queries, so a plan can ask, for
  example, which part a knife can cut or whether the pit still sticks in a half before
  it decides how to go on.
- **Perception and synthetic images.** In Isaac Sim every piece and part carries a
  segmentation label (`avocado_piece`, `peel`, `flesh`, `pit`). The paintings differ
  with every seed and ripeness, so images of many different avocados, whole or cut, come
  with their labels.
- **Testing robot programs.** The world can be shared over ROS 2 with any process that
  has `semantic_digital_twin`, and stored in a database through its ORM.
- **Matching a real robot.** Every property is one field of `AvocadoTexture`, which
  round-trips through JSON, so values measured on the robot replace the estimates without
  a change to the code; see [Where the numbers come from](#where-the-numbers-come-from).

## Quick start

The demos need the CRAM workspace's Python environment, with `coraplex` and
`semantic_digital_twin` installed. Run them as modules from this folder:

```bash
cd coraplex/demos/coraplex_solid_avocado_demo
python -m demos.cutting_demo
```

A MuJoCo viewer opens on a cutting board in a small studio, plays the demonstration in
real time and closes on its own 3 s after the last step. Every demo takes the same
options:

| Option              | Effect                                                               |
|---------------------|----------------------------------------------------------------------|
| `--headless`        | Run without a viewer, as fast as the machine allows.                 |
| `--speed X`         | Simulated seconds shown per second; `0.5` is half speed, `4` faster. |
| `--seed N`          | Use the random pit, ripeness and look of seed `N` again.             |
| `--firmness F`      | Make the avocado `F` N firm, from 200 (hard) to 7 (overripe).        |
| `--no-prepare-cuts` | Work out a cut only once the knife is through; it pauses longer.     |

At the end each demo prints the seed and what the avocado's material put up against the
tools, for example:

```text
The avocado came from seed 3.
The avocado was 150 N firm (unripe); its material put up at most 83.5 N against the knife, and was bruised in 0 places.
```

If something goes wrong, for example a cut is never finished or the simulation becomes
unstable, a demo stops with one of the exceptions in `fruit/exceptions.py` or
`demos/exceptions.py`, which says what happened and what to try. `test_<demo>.py` runs a
demo headless, the way CI does.

## The demonstrations

The demonstrations are short examples, each showing one thing once:

| Demo                   | What happens                                                      | Length |
|------------------------|-------------------------------------------------------------------|--------|
| `cutting_demo.py`      | Halve the avocado round the pit, lay a half aside, lift the pit out. | 11 s |
| `skin_peeling_demo.py` | Score the skin into strips, peel two off and lay them on the board. | 45 s |
| `slicing_demo.py`      | Halve the avocado and cut the held half into four slices.         | 22 s   |
| `scooping_demo.py`     | Halve the avocado and take one spoonful of flesh out of a half.   | 22 s   |
| `tracy_cutting_demo.py` | Tracy presses the avocado onto the board with its left hand and turns it under the knife in its right. | 63 s |
| `tracy_opening_demo.py` | Tracy halves the avocado, twists the upper half off and sets it down as far from the lower one as the board leaves room. | 87 s |
| `tracy_pit_removal_demo.py` | Tracy opens the avocado, strikes the knife into the pit, twists it out and lays it aside. | 113 s |
| `tracy_dicing_demo.py` | Tracy opens the avocado, lays the pit half aside and dices the upper half near the middle of the board with straight cuts down, crosswise. | 267 s |
| `tracy_scooping_demo.py` | Tracy takes the pit out, scores a grid into the lower half down to the skin and scoops the dice out with a spoon. | 363 s |
| `tracy_knife_peeling_demo.py` | Tracy picks the avocado up lengthwise by its base and peels it in the air like an apple, one strip per stroke, turning it between strips. | 153 s |
| `tracy_squeezing_demo.py` | Tracy squeezes the avocado gently with its fingertips and tells how ripe it is. | 41 s |
| `tracy_bruising_demo.py` | Tracy grips an overripe avocado too hard, halves and opens it; the bruises show brown on the cut faces. | 103 s |

Every demo begins by halving the avocado round its pit, except the two peeling demos:
the knife goes
round the pit just clear of it, the upper half is laid aside cut face up and the pit is
lifted out.

### Cutting (`cutting_demo.py`)

The avocado lies on its side on the board, held in place while the knife halves it, as
a hand would hold it.

### Tracy cutting (`tracy_cutting_demo.py`)

The board lies on the table of Tracy, the dual UR10e robot, 0.75 m in front of it and
between its arms. Tracy holds a kitchen knife by its handle in its right gripper. Its
left hand comes down onto the avocado and presses it onto the board from above, its
fingertips closed. Its right hand brings the knife in level with the board from Tracy's
side. The left hand then turns the avocado once round under the knife, and a little
more, about the vertical through its tip, as a cook turns an avocado against the knife.
The knife's edge follows the outline round the pit. The knife stays on its side and
only moves in and out. The halves stay where they lie, and the arms go back to where
they started.

The stroke is level with the board however the avocado lies (`LevelStrokeAroundPit`),
so the left arm turns it with its last wrist joint, by about 6.6 rad; at each step the
other joints only correct how the hand holds it, in the same single posture. The left
hand starts that joint turned to leave it room.

The motions between are planned with `giskardpy` before the scene is shown
(`demos/motion_planning.py`): the left hand onto the avocado, the knife to 10 cm from
where it comes in, and the left hand back. The plans avoid collisions with Tracy itself,
its table, the knife's blade and handle, the spoon while the left hand holds it, a box
round the board and the convex hull of each piece of the avocado where it lies, and they
keep the arms 2 cm apart. The knife glides
the last 10 cm in and out straight. While its hand holds something, an arm follows it
by inverse kinematics (`demos/robot_in_scene.py`), within a micrometre. A motion may
touch only the board, the pieces its hand is to reach, those the hand holds or carries
and those it already reaches into as it starts, and only with the hand or what it
holds; the rest of the arm keeps clear, the board included, nothing touches the table,
and the other hand may go on touching what it holds. Every step checks Tracy's arms
against the board and its table, and the knife against the table, and a demo stops
with `ArmReachesIntoObstacle` where one would go into them, planned or not.

In MuJoCo and Isaac Sim the knife, the spoon and Tracy's moving links touch the
avocado's pieces, so a piece they come against is pushed. A piece held in place cannot
push back on them, so the planned motions and glides keep them out of it. They pass
only through what they are cutting, the piece the hand holds or the
gripper closes on, and the dice the spoon scoops through or carries, and through any
piece they still reach into once that ends, until they have come clear of it.

The left gripper closes 2 mm narrower than the piece it takes is wide where its pads
first touch the shapes the piece collides through, worked out with the pads where they
swing to as they close, so they press only about a millimetre into it.

While the left hand comes down, every step compares the avocado's pose with the one
the motions were planned for. If it has moved more than 1 cm, or turned more than
0.1 rad, Tracy plans all its motions again from where its arms are, at most five times
(`replanning_distance`, `replanning_angle`, `replanning_limit`). An avocado pushed
3 cm while the hand comes down is pressed where it then lies, 3 mm from where the hand
presses one that was never pushed. Without replanning, the hand would land 3 cm off.

The planned motions keep to the 0.2 rad/s that `Tracy._setup_velocity_limits` allows
the real robot. Turning the avocado, the wrist turns at up to 2.7 rad/s, within the
UR10e's own limits but above that.

It needs Tracy's description (`iai_tracy_description`) and the knife's mesh,
`iai_objects/objects/big-knife.stl` from [iai_maps](https://github.com/code-iai/iai_maps)
(branch `ros-jazzy`), as installed ROS packages:

```bash
cd ~/workspace/src/ros_ws/src/iai_maps && git pull
cd ~/workspace/src/ros_ws && colcon build --merge-install --packages-select iai_objects
source install/setup.bash
python -m demos.tracy_cutting_demo --seed 7                        # MuJoCo
python -m integrations.run_in_isaac_sim tracy_cutting --seed 7     # Isaac Sim
```

### Tracy's other demos

The other seven Tracy demos build on halving (`demos/tracy_demonstration.py` holds what
they share). A hand moves to a pose by inverse kinematics and a planned joint motion
(`move_tip_to`). The kinematics walk the tip there in waypoints, so a far turn is
reachable too.

- **Opening** (`tracy_opening_demo.py`): after halving, the lower half, which keeps the
  pit, is held as a second hand would hold it. The left gripper comes over the upper
  half, slides straight down round it, stopping where its fingertips would reach the
  board, closes round it at half its height, twists it by 0.4 rad and back, and sets it
  down as far from the lower half as it finds room (`room_offset`): lifted 2 cm above
  every other piece, carried level and lowered, on a 1 cm grid, 1 cm inside the board's
  edge, 2 cm clear of every other piece and of the places a demo keeps free, where the
  left arm reaches without going into the board or the table.
- **Pit removal** (`tracy_pit_removal_demo.py`): after opening, the knife comes down edge
  first above the middle of the pit, its handle raised as in dicing, and bites 3 mm into
  it. The pit comes away from the flesh and sticks to the blade. The right hand turns
  the knife 0.4 rad and back about the line along its edge through the pit's centre,
  the way that lifts its wrist, so the pit turns in its hollow and the arm stays clear
  of the table. It lifts the pit straight out, carries it level and lowers it onto the
  board on Tracy's right, where its arm reaches without strain. The pit never sinks into
  the flesh, at any ripeness.
- **Dicing** (`tracy_dicing_demo.py`): after opening, the left hand makes room: it
  carries the lower half, which keeps the pit, held at 0.7 of its height, as far from
  where the upper half is to be diced as it finds room, and then the upper half straight
  across to 9 cm beyond the board's centre and 4 cm to Tracy's right of it, where the
  right forearm keeps clear of the camera pole. Both are carried sideways to the grip. The knife then
  cuts the upper half straight down, 16 mm apart, first along the board and then across
  it, and never passes through the lower half. Its handle is raised 0.244 rad, so the
  gripper stays 2 cm above the board: the tip goes down first, and the knife is then
  drawn back along its edge until the whole edge has passed through the half, as a
  slicing cut does. The handle is at the end of the edge that turns the tip and the
  hand's approach farthest away from Tracy, so the right hand always holds the knife
  from Tracy's side: the cuts along the board point the tip away from Tracy, those
  across it point the tip to Tracy's right with the handle on its left. Where the arm
  would follow the knife into the board or the table from the posture it reaches the
  cut's start in, it takes the cut with its wrist turned over. Before each cut the
  planned motion brings the knife 3 cm above where the cut starts, and the knife glides
  straight down from there, and back up after the cut, so it never passes through a
  piece on its way. Each slice is held where it lies once it is cut, so
  the next cut goes through it. The edge reaches 5 mm past the half on one side and
  over it on the other, on the side nearer the knife of those where it passes over no
  other piece.
- **Scooping** (`tracy_scooping_demo.py`): after the pit is out, the knife's tip, its
  handle leaning back 0.5 rad, is drawn along the inside of the lower half's skin, 1 mm
  into it (`FleshScoringStroke`). It scores the flesh down to the skin, 16 mm apart in
  both directions, and leaves the skin whole; the dice stick to the skin. The left hand
  then picks up the serving spoon `iai_objects/objects/spoon.stl` from iai_maps and runs
  it five times along the half's length, however the half lies, 8 mm apart across it. Its bowl rests on the
  skin at its tip and on the highest skin behind it, rolls with the skin's sideways
  slope, and slides off the skin where it would go into it. It tilts and rolls no
  faster than 0.5 rad/s, so it tilts early where the skin ahead is steep. A die comes
  loose once the space the bowl has passed under on its ways holds half of it
  (`CuttableFruit.loosen`). The loose dice ride on the bowl out of the half, the spoon
  no longer turning so that they do not swing into the dice still stuck to the skin,
  and Tracy lets them fall onto the board, each planned motion of the spoon ending
  gliding straight to where it was meant to. The spoon's bowl, 8 cm long and 4.7 cm wide, does not
  fit the half's narrow end or its rims, so the dice there stay in the skin: with seed
  7, 14 of 22 dice come out. The search for room keeps the spoon's place and the place
  the dice fall onto clear, and the right arm parks its shoulder turned 0.3 rad out of
  the left arm's way. The planned motion brings the spoon above the start of each way,
  2 cm above the half, and the spoon glides down into it from there. Tracy carries
  each way's loose dice to the place nearest `dice_place` where they lie 2 cm clear of
  every other piece and the spoon is over none, and lowers them until they or the
  spoon are 1 mm above the board. The pit is laid at (0.05, -0.1), clear of where the
  left hand comes down with the spoon. The spoon touches the pieces as 17 convex parts that follow its surface,
  its outline cut into 8 along its length and 3 across (`touching_parts_along`,
  `touching_parts_across`), rather than as its convex hull, which fills the space under
  its curved handle.
- **Knife peeling** (`tracy_knife_peeling_demo.py`): the whole avocado lies with its
  stem toward the right arm and its base 4 cm out over the board's left edge. The left
  gripper comes in along the avocado's long axis from beyond its base, closes round it
  12 mm from the base and lifts it into the air, like a fruit in a lathe. As an apple is
  peeled, each stroke of the knife goes from the stem toward the hand on the side facing
  the right arm, flat and just under the skin. It is pitched along the flesh between
  47 mm and 104 mm from the base, 1 mm under it there, and takes one strip of skin and
  flesh off, which falls onto the board. Between strokes the left wrist turns the
  avocado by 30°, 12 times once round. The skin near the hand stays on. Tracy then sets
  the peeled avocado back down where it lay and draws the open hand back along its axis
  before lifting it (`PeelingStroke`).
- **Squeezing** (`tracy_squeezing_demo.py`): the links of the left gripper collide with
  the avocado. The hand comes down at 1 mm/s until its fingertips press with 5 N
  together. Each fingertip gives a firmness: its force times the standard press depth
  divided by how far the hand went since that fingertip touched. Tracy states the mean
  firmness and the stage of ripeness it gives. Squeezing an unripe, a ripe and an
  overripe avocado gives the right stage each time, within half of the true firmness.
- **Bruising** (`tracy_bruising_demo.py`): an overripe avocado, 7 N firm. The left
  gripper closes round it across its width, at the height the knife will cut. It closes
  until each pad presses with 235 N, the most a Robotiq 2F-85 grips with. Tracy then
  halves and opens it. Wherever a press goes past the flesh's yield stress, the flesh
  shows brown on the cut faces. Whether a grip bruises depends on the fruit: the 235 N
  grip bruises the overripe avocados of seeds 0 and 2, not those of most other seeds.

```bash
python -m demos.tracy_opening_demo --seed 7
python -m demos.tracy_scooping_demo --seed 7
python -m demos.tracy_bruising_demo --seed 0
```

### The held avocado

In the other three demos, the avocado lies on its side on two thin poles standing on the
board. The poles' tips are stuck into its underside, clear of the pit and of every path
of the knife. A piece that a pole reaches into is held in place; a piece cut off clear
of the poles falls freely.

- **Peeling (`skin_peeling_demo.py`).** The knife scores the skin lengthwise into eight
  strips, cutting through the skin only. The two highest strips the poles do not pierce
  are cut across into segments joined by hinges; each comes off the flesh from its stem
  end, straightens as it comes, and is laid flat on the board, where it rests as a strip
  that bends.
- **Slicing (`slicing_demo.py`).** After halving, the half on the poles is cut crosswise
  into four slices, which fall onto the board and stay where they land.
- **Scooping (`scooping_demo.py`).** After halving, a spoon is led down into the half on
  the poles beside the pit's hollow and up again. The flesh its bowl held on the way
  comes out with it and rises with the spoon; the rest stays in the skin. The bowl
  slides along the skin and the pit instead of cutting into them, and where they would
  stop it, the spoon backs out the way it came.

## The physics

The pieces stay rigid MuJoCo bodies. Ripeness acts through force laws on top of MuJoCo's
contacts, not through a finite-element model of the tissue. That keeps the step at 2 ms
and a whole demonstration under a minute, at the price of pieces that never visibly
squash (see [Limits](#limits)).

### One number sets everything: firmness

Firmness `F` is the force in newtons a flat probe 5 cm across reaches when pressed 10 mm
into the whole fruit at its equator, as postharvest research measures it. Each run
draws it log-uniformly from the seed between 200 N (just picked) and 7 N (overripe),
unless `--firmness` sets it. That one number sets everything else (`texture.py`). How
far the fruit has softened is

```text
softening = ln(200 N / F) / ln(200 N / 7 N), clipped to 0…1
```

and each property runs log-linearly from its value in a hard fruit to its value in an
overripe one, varied a little from fruit to fruit:

```text
value = value_hard^(1 − softening) · value_overripe^softening · e^ε,   ε ~ Normal(0, spread)
```

The spread is 0.2 for the measured properties and 0.3 for the estimates.

| Behaviour | Hard → overripe | Where |
|---|---|---|
| The knife meets the skin's and flesh's cutting resistance over the length of edge in each, less when it slices sideways | flesh 1000 → 90 N/m, skin 1500 → 1000 N/m | `resistance.py` (`CuttingResistance`) |
| The spoon meets the flesh's scooping resistance on the face of its bowl | 400 → 10 kPa | `resistance.py` (`ScoopingResistance`) |
| A press sinks into the fruit, and into every piece cut from it, as far per newton as the standard press does, and stiffens beyond it | from the firmness | `CuttableFruit.contact_time_constant` |
| A press harder than the flesh's yield stress bruises it | 1.02 → 0.10 MPa | `CuttableFruit.record_bruises` |
| The halves cut round the pit stick together, and the pit sticks in them, until twisted or pulled apart | 1 → 0.02 N·m | `adhesion.py`, `CuttableFruit.stuck_to_pit` |
| Scored skin sticks to the flesh until peeled off | 400 → 20 N/m | `CuttableFruit.stick_peel` |

The firmness also places the avocado on the ripeness scale of `semantic_digital_twin`,
from 0 to 1, log-linearly between 200 N (0), 40 N (1/3), 10 N (2/3) and 7 N (1). So its
stage is right: unripe above 40 N, ripe below it (firm enough to slice, an estimate),
overripe below 10 N (Jeong and Huber 2004). `AvocadoTexture.ripeness` gives the ripeness
of a firmness, and `AvocadoTexture.firmness` the firmness of a ripeness. In code, pass
`firmness=` to a demonstration, or `texture=None` for an avocado of no particular
ripeness, whose contacts keep the model's own stiff settings and which puts up no
forces.

### Giving under a press

Each convex shape a piece collides through gets a soft MuJoCo contact. Its time
constant is chosen so that a steady press sinks in as far per newton as the standard
press sinks into the whole fruit:

```text
compliance   c = 10 mm / F
time constant τ = √(c · m · d / (1 − d)),  no faster than 2 steps (4 ms)
```

Here `m` is the piece's mass and `d = 0.9` the share of a light press the contact
resists at once (`solimp`). Beyond the depth of the standard press the share rises to
0.99, so the fruit stiffens. A light piece gets a faster contact, so every piece cut
from the fruit gives as far per newton as the whole fruit did. The fruit's `solref`
and `solimp` outweigh those of whatever it touches 1000 to 1 (`solmix`,
`softness_weight`), so it gives the same against a fingertip as against the board.

### The knife

The knife's edge is sampled every millimetre. The material at each sample, in the
blade's plane, says how much edge is in skin and how much in flesh. The force against
the blade is

```text
force = fading(pushing speed) · (1 − 0.4 · drawing speed / (drawing speed + pushing speed))
        · (skin resistance · edge in skin + flesh resistance · edge in flesh)
```

- **Fading** is `tanh(speed / 1 mm/s)`. Like dry friction, the material resists with its
  full strength while the blade moves, and with less as the blade comes to rest, so a
  blade pushed less hard than the material holds stops in it.
- **Slicing**, drawing the blade along its edge while it pushes, saves up to 40 % of the
  force, as DiSECt found.
- The force is capped at what brings the tool and the piece to the same speed within one
  step, so it never throws the blade back.
- It acts on the tool, where the tool moves under forces, at the middle of the edge in
  the fruit, and its reaction acts on the piece, where the piece is free.
- A blade lying along a face it cut before, within 1 mm, has nothing left to cut and
  meets no force.

The pit is never cut: it stops the blade, and the strokes go round it. In
`cutting_demo.py --seed 9 --firmness 15`, the skin and flesh put up at most 60.5 N
against the knife.

The knife's speed follows the force it meets, as a cutting robot's feed follows its
load. It puts at most `cutting_power`, 2 W, into cutting, so it goes through the fruit
at `cutting_power / force`, never faster than `stroke_speed`, 5 cm/s, nor slower than
`slowest_stroke_speed`, 5 mm/s, and changes its speed by at most
`stroke_acceleration`, 0.5 m/s². Halving the avocado of seed 7 takes the knife 2.7 s
in its material when it is 150 N firm, 1.6 s at 40 N and 1.5 s at 12 N.

### The spoon

The flesh resists the bowl of a spoon pushing through it:

```text
force = fading(speed) · scooping resistance · bowl face · share of flesh ahead
```

The bowl face is the area of the bowl (an ellipsoid) seen along its way. The share of
flesh ahead is how much of the room the bowl pushes into within the next millimetre is
flesh. The skin and the pit do not resist the spoon; they block it. The bowl slides along
them, and where they would stop it, the spoon backs out. A scoop lying in the bowl puts
up nothing.

### Sticking: the pit and the peel

Pieces that stick together are joined by a MuJoCo weld (`adhesion.py`) that breaks once
it carries more than its break force or break torque. It also tears once the two pieces
drift 2 mm or turn 0.05 rad apart, as when a hand that no force stops moves one away.

- **The pit.** When the knife halves the fruit round the pit, the halves stick together
  through the pit, which sticks in the flesh round it. The break torque is the fruit's
  release torque, and the break force that torque over the pit's radius. A piece cut
  from a stuck piece goes on sticking where the pit still touches it.
- **The peel.** A strip of scored skin sticks to the flesh with the peel strength times
  the strip's width, and a torque of that force times half the width. Flesh scored down
  to the skin sticks to the skin the same way. A piece cut from a stuck piece goes on
  sticking only where it touches the other piece's other material, so dice cut apart
  stick to the skin and not to each other.

A broken weld is removed, and the pieces it held collide with each other again.

### Bruising

After each step, every contact patch of a piece with something outside the fruit, such
as the board or a gripper, is checked. The fruit's surface, taken with a radius of
curvature `R` of 3 cm, flattens against what presses it as Hertz describes:

```text
contact radius a = (3 · force · R / (4 · E*))^(1/3),   E* = E / (1 − ν²)
mean pressure  p = force / (π a²)
```

`E` is the flesh's elastic modulus and `ν = 0.35` its Poisson ratio. Where `p` exceeds
the flesh's bruising pressure, its yield stress, a bruise is recorded at the patch, in
the fruit's frame. A press within 4 mm of a bruise deepens it to the higher pressure. The
worst bruise pressure reaches the flesh's annotation, and so KnowRob. A painted piece cut
afterwards shows its flesh within 4 mm of a bruise in brown (`AvocadoAppearance.bruise`),
darkest just under the skin. So far only in MuJoCo.

### Where the numbers come from

| Property | Hard → overripe | Source |
|---|---|---|
| Firmness | 200 → 7 N | Ngubane et al. 2024 |
| Stages | ripe below 40 N, overripe below 10 N | estimate; Jeong and Huber 2004 |
| Elastic modulus of the flesh | 2.29 → 0.16 MPa | Fariñas et al. 2021, picking to eating ripe |
| Bruising pressure (yield stress) | 1.02 → 0.103 MPa | Baryeh 2000, 0 and 20 days after harvest |
| Poisson ratio of the flesh | 0.35 | within the 0.27–0.41 measured on avocados |
| Cutting resistance of the flesh | 1000 → 90 N/m | estimate, falling like Baryeh's rupture stress |
| Cutting resistance of the skin | 1500 → 1000 N/m | estimate; the lignified skin barely softens |
| Scooping resistance | 400 → 10 kPa | estimate |
| Peel strength | 400 → 20 N/m | estimate |
| Release torque of the pit | 1 → 0.02 N·m | estimate |
| Slicing relief | up to 40 % | DiSECt |

Nobody has published the cutting toughness of avocado skin and flesh, knife friction,
pit and peel adhesion or the resistance to a spoon, so those are estimates. They are to
be replaced by measurements on the robot with its force-torque sensor: the standard
press, the knife pushed and drawn, the halves twisted off the pit, a spoon at a fixed
depth, strips of skin pulled off, and presses with a small probe to find the pressure
that bruises. A texture with measured values can be written to JSON and read back with
`krrood.adapters.json_serializer` (`to_json`, `from_json`) and passed to a
demonstration as `texture=`.

## The world of the pieces

The demonstrations are dataclasses. Build one, run it, and read the pieces from its
`semantic_digital_twin` world afterwards, or while it runs:

```python
from demos.slicing_demo import AvocadoSlicingDemonstration

demonstration = AvocadoSlicingDemonstration(headless=True, pit_seed=9)
demonstration.run()

world = demonstration.fruit_world.world
for body in world.bodies:
    position = world.compute_forward_kinematics_np(world.root, body)[:3, 3]
    print(body.name.name, position.round(3))
```

The world, built by `integrations/fruit_world.py`, holds:

- a root body `world`, in the frame of the MuJoCo scene;
- one body per piece, named like its MuJoCo body (`avocado` before the first cut,
  `avocado_piece_<n>` after it). It hangs from the root by a free 6-DoF connection,
  has the piece's mass, centre of mass and inertia, and collides through the same
  convex shapes, with the same friction, as the piece in MuJoCo;
- below each piece, one body per part it contains, `<piece>_skin`, `<piece>_flesh` and
  `<piece>_pit`, shaped and coloured like the part and weightless, as the piece carries
  the mass.

Each piece's body is annotated with what it is, using the annotations of
`semantic_digital_twin.semantic_annotations`: the whole avocado before the first cut as
an `Avocado` (a `Fruit`), every piece cut or taken out of it as an `AvocadoPiece`. Its
`peel`, `flesh` and `pit` fields hold the `Peel`, `Flesh` and `Pit` annotations of the
part bodies it has, and are `None` for a part it lacks. Peel and flesh are `IsCuttable`,
the pit is not, and a piece lists in `adheres_to` the pieces it sticks to.

The annotations also state the texture, with the qualities of
`semantic_digital_twin.semantic_annotations.qualities`. The avocado and every piece have
their `Ripeness` and `Firmness`, and every part its `MassDensity`. The peel, flesh and
pit state how their material gives way: `CuttingResistance`, `ScoopingResistance`,
`PeelStrength`, `BruisingPressure`, `MaterialElasticity` and `ReleaseTorque`. The flesh
gets its `WorstBruisePressure` once bruised. The qualities hold their values in single
precision.

```python
from semantic_digital_twin.semantic_annotations.semantic_annotations import AvocadoPiece

for piece in world.get_semantic_annotations_by_type(AvocadoPiece):
    if piece.pit is not None:
        print(piece.root.name.name, "holds the pit")
```

When a cut is finished, the cut piece's bodies and annotations leave the world and the
new pieces' bodies and annotations join it. The poses follow the simulation every 0.05 s
of simulated time (`world_update_interval`) and once more at the end of a run. The
world, annotations included, can be stored in a database through the
`semantic_digital_twin` ORM. Pass `fruit_world=None` to a demonstration to keep no
world. The world's own collision detector is paused, as MuJoCo checks the collisions;
see the docstring of `FruitWorld.world` to resume it.

> **Note:** A piece's frame is the frame of the whole avocado it was cut from, carried
> along with the piece: its origin is where the avocado's base was, not the piece's
> centre. The meshes are given in that frame.

## Publishing the pieces on ROS 2

`publish_on_ros.py` runs a demonstration while it publishes the avocado's world on ROS 2,
for KnowRob or any other process to follow. It takes the demos' options:

```bash
source /opt/ros/jazzy/setup.bash
python -m integrations.publish_on_ros scooping --seed 9
```

| Published on                          | What                                                              |
|---------------------------------------|-------------------------------------------------------------------|
| `/semantic_digital_twin/world_sync`   | Every change: pieces and annotations added or removed, poses.     |
| `/semantic_digital_twin/fetch_world`  | A service handing out the whole world, to join it at any time.    |
| `tf`                                  | The frame of each piece.                                          |
| `tf_static`                           | The frame of each part, fixed to its piece.                       |

When the demonstration has ended, the script keeps publishing the pieces it ended with
until Enter is pressed. A process with `semantic_digital_twin` joins the world, and
from then on keeps it in step, like this:

```python
from semantic_digital_twin.adapters.ros.background_node import get_node, init_node
from semantic_digital_twin.adapters.ros.world_fetcher import join_shared_world
from semantic_digital_twin.semantic_annotations.semantic_annotations import AvocadoPiece

init_node("avocado_listener")
world = join_shared_world(get_node())
for piece in world.get_semantic_annotations_by_type(AvocadoPiece):
    print(piece.root.name.name, piece.pit is not None)
```

The meshes travel with the world, so the listener needs neither these demos nor their
files.

## Watching in cramera

[cramera](https://github.com/AICOR-Solutions/cramera), CRAM's viewer, shows a run in
the browser, live or replayed. `publish_on_cramera.py` runs a demonstration while it
serves the avocado's world to cramera: the painted pieces as the knife or spoon makes
them, and the board, the knife, the spoon and the poles, each where the simulation has
it. When the demonstration ends, the pieces stay served until Enter is pressed; the run
is then saved as a recording the viewer can replay.

```bash
cramera --no-browser &
python -m integrations.publish_on_cramera cutting --seed 0
# open http://127.0.0.1:8711/?live=http://127.0.0.1:8765
```

It needs cramera-bridge in the environment the demonstration runs in; cramera's
`scripts/install_stack.py` installs it beside this workspace. The run keeps to real time
(`--speed` as for the demos) without MuJoCo's viewer; `--mujoco` opens that as well.
`--no-wait` saves the recording as soon as the demonstration ends, and `--name NAME`
saves it under that name, listed as "Solid avocado" and the demonstration with its seed
and simulator (such as "Cutting, seed 0, MuJoCo");
without it, save it with the viewer's "Save this run…". One viewer serves any number of
runs, one at a time, as each serves on port 8765: press Enter to end one before starting
the next, and the open page follows each.

### Starting the demonstrations from the page

cramera's Runs tab (the cramera-scene-runs plugin) starts the runs a catalog file names,
follows each live and replays its recording. `cramera_runs.py` writes that catalog, one
run per demonstration, each with a new seed and saved under the name the tab gives it:

```bash
python -m integrations.cramera_runs ~/.virtualenvs/cramera/cramera_runs.json
CRAMERA_SCENE_RUNS=~/.virtualenvs/cramera/cramera_runs.json cramera
# open the Runs tab and press Start beside a demonstration
```

The catalog names this Python and this folder, so write it again after moving either.

The tools come from `MirroredEquipment`, which a `FruitWorld` keeps in step with the
pieces when it is given one. It reads the demonstration's scene, not the simulator, so
it works for MuJoCo and Isaac Sim alike: each shape fixed in the scene (the board, each
pole) becomes a body of its own, and each tool (the knife, the spoon) one body moved
where the simulation leads it, every shape in its studio material's colour. The studio's
floor is left out, as cramera brings a floor of its own. Without it the world holds the
pieces alone, as for ROS 2 and KnowRob. Each part's mesh carries its painting, bumps and roughness as
glTF, so it looks the same in any viewer that reads its file.

A replay shows every piece at the moments it existed, the whole fruit before the first
cut and each piece from the cut that made it until a later cut replaced it. That needs
cramera-bridge to keep the objects that left the world before the run ended, as the
`cram-main-compat` branch of https://github.com/ErebosHB/cramera does; with an older
cramera, a replay shows only the pieces the run ended with, and those from its start.

## What KnowRob knows and can answer

[KnowRob](https://github.com/knowrob/knowrob) is a knowledge base for robots. It holds
what it knows as statements over ontologies, such as SOMA's and DUL's, and answers
queries in a Prolog-like language, reasoning along their class hierarchies.
`KnowRobBridge` (`semantic_digital_twin.adapters.knowrob.bridge`) keeps a KnowRob
knowledge base knowing what the semantic annotations of a world are. It tells KnowRob
about every annotation when the bridge starts and whenever the world changes, and makes
it forget an annotation that leaves the world. So while the avocado is cut, KnowRob
always knows the pieces there are now.

### What you can ask

| Question | Query |
|---|---|
| Which pieces are there? | `rdf:type(?piece, sdt:'AvocadoPiece')` |
| Which piece holds the pit? | `dul:hasPart(?piece, ?pit), rdf:type(?pit, sdt:'Pit')` |
| Where is a piece? | `rdf:type(?food, sdt:'Food'), knowrob:frameName(?food, ?frame)`, the tf frame that carries its pose |
| How heavy is each piece? | `dul:hasRegion(?piece, ?mass), rdf:type(?mass, soma:'MassAttribute'), soma:hasMassValue(?mass, ?kilograms)` |
| Is it ripe? | `dul:hasRegion(?piece, ?stage), rdf:type(?stage, sdt:'Ripe')` |
| How firm is it? | `dul:hasRegion(?piece, ?firmness), rdf:type(?firmness, sdt:'Firmness'), dul:hasRegionDataValue(?firmness, ?newtons)` |
| What can a knife cut? | `soma:hasDisposition(?part, ?disposition), rdf:type(?disposition, soma:'Cuttability')` |
| How hard is the flesh to cut? | `rdf:type(?flesh, sdt:'Flesh'), dul:hasRegion(?flesh, ?resistance), rdf:type(?resistance, sdt:'CuttingResistance'), dul:hasRegionDataValue(?resistance, ?newtons_per_metre)` |
| How hard is the pit to twist free? | `rdf:type(?pit, sdt:'Pit'), dul:hasRegion(?pit, ?torque), rdf:type(?torque, sdt:'ReleaseTorque'), dul:hasRegionDataValue(?torque, ?newton_metres)` |
| How slippery is a piece? | `dul:hasRegion(?piece, ?surface), rdf:type(?surface, soma:'FrictionAttribute'), soma:hasFrictionValue(?surface, ?coefficient)` |
| What sticks to what? | `soma:isLinkedTo(?piece, ?other)` |
| How badly is the flesh bruised? | `dul:hasRegion(?flesh, ?bruise), rdf:type(?bruise, sdt:'WorstBruisePressure'), dul:hasRegionDataValue(?bruise, ?pascals)` |

For example, after `cutting_demo.py --seed 9 --firmness 15` KnowRob answers three
pieces: the two halves, of 129 g and 90 g, and the pit, `avocado_piece_3`, of 39 g. Every
piece is 15 N firm and ripe, with a friction of 0.6. The peel and the flesh of both
halves can be cut, and the pit cannot. The flesh resists the knife with 267 N/m, and the
pit comes free at 0.04 N·m. What sticks to what is answered while pieces stick, for
example after halving and before the pit is out. Once nothing sticks, KnowRob warns that
it knows no such statement and answers nothing.

### Asking from the terminal

`ask_knowrob.py` joins the world `publish_on_ros.py` publishes, keeps KnowRob knowing
what the pieces are while they are cut, and answers the queries typed in, one per line.
Start the publisher first, then, in a second terminal:

```bash
source /opt/ros/jazzy/setup.bash
python -m integrations.ask_knowrob
```

```text
dul:hasPart(?piece, ?pit), rdf:type(?pit, sdt:'Pit')
  ?piece = https://github.com/cram2/.../world#avocado_piece_3, ?pit = https://github.com/cram2/.../world#avocado_piece_3_pit
1 answers.
```

### Asking from code, about any world

```python
from semantic_digital_twin.adapters.knowrob.bridge import KnowRobBridge, KnowRobSession

bridge = KnowRobBridge(_world=world, session=KnowRobSession.start())
for answer in bridge.session.ask(query="rdf:type(?piece, sdt:'AvocadoPiece')"):
    print(answer["?piece"])
bridge.stop()
```

KnowRob runs inside the bridge's process with its in-memory storage, so it knows the
world only while the bridge runs, and `stop` makes it forget everything told.

### What the bridge tells

| Statement | Meaning |
|---|---|
| `rdf:type(world:avocado_piece_3, sdt:'AvocadoPiece')` | The annotation is of its class, and of each class above it (`sdt:'Food'`). |
| `rdfs:subClassOf(sdt:'AvocadoPiece', sdt:'Food')` | The classes of the annotations and the class above each. |
| `dul:hasPart(world:avocado_piece_3, world:avocado_piece_3_pit)` | A piece has each part it has. |
| `knowrob:frameName(world:avocado_piece_3, 'avocado_piece_3')` | The tf frame the body is published under, which carries the pose. |
| `dul:hasRegion(world:avocado_piece_3, ?r), rdf:type(?r, soma:'MassAttribute'), soma:hasMassValue(?r, ?kg)` | The mass of a piece, in kilograms; its parts have none of their own, as the piece's holds theirs. |
| `dul:hasRegion(?e, ?r), rdf:type(?r, soma:'FrictionAttribute'), soma:hasFrictionValue(?r, ?mu)` | The sliding friction of a body's surface, where its collision shapes declare one. |
| `dul:hasRegion(?avocado, ?r), rdf:type(?r, sdt:'Ripe')` | The stage of ripeness, `sdt:'Unripe'`, `sdt:'Ripe'` or `sdt:'Overripe'`, each below `sdt:'RipenessStage'`, which is below `sdt:'Ripeness'`. |
| `dul:hasRegion(?e, ?r), rdf:type(?r, sdt:'Firmness'), dul:hasRegionDataValue(?r, ?n)` | A quality of the annotation, in the unit its class states, likewise `sdt:'Ripeness'`, `'MassDensity'`, `'CuttingResistance'`, `'ScoopingResistance'`, `'PeelStrength'`, `'BruisingPressure'`, `'WorstBruisePressure'` and `'ReleaseTorque'`, and the elasticity as `sdt:'YoungsModulus'` and `sdt:'PoissonsRatio'`. A value known only as a range, such as a ripeness known only by its stage, is left out. |
| `soma:hasDisposition(?part, ?d), rdf:type(?d, soma:'Cuttability')` | A knife can cut the part: peel and flesh, never the pit. |
| `soma:isLinkedTo(world:avocado_piece_1, world:avocado_piece_2)` | The piece sticks to the other, until it is twisted, pulled or peeled off. |

`sdt` and `world` are the prefixes of the annotations' classes and of the annotations
themselves (`Namespace` in the bridge's module). The bridge states physics with SOMA's
terms where SOMA has them, and with classes of its own below `dul:'PhysicalAttribute'`
where it has none. KnowRob answers only properties its ontologies declare, so no new
property is made up.

### Installing KnowRob

KnowRob 2 has no ROS 2 interface, so the bridge uses its Python module. It is built
from source; on Ubuntu 24.04 with ROS 2 Jazzy, four system packages are missing:

```bash
sudo apt install -y libmongoc-dev libraptor2-dev librdf0-dev swi-prolog-nox
git clone --branch dev https://github.com/knowrob/knowrob.git ~/knowrob
cd ~/knowrob && mkdir build && cd build
cmake .. -DCATKIN=OFF -DCMAKE_BUILD_TYPE=Release -DPython3_EXECUTABLE=/usr/bin/python3 \
    -DPYTHON_MODULE_LIBDIR=dist-packages -DCMAKE_INSTALL_PREFIX=$HOME/.local/knowrob
make -j10 knowrob knowrob_py knowrob-terminal && cmake --install .
echo "$HOME/.local/knowrob/lib/python/dist-packages" \
    > "$(python -c 'import site; print(site.getsitepackages()[0])')/knowrob_local.pth"
```

The last line makes `import knowrob` work in the active Python environment. Keep
`~/knowrob`, as KnowRob reads its ontologies and Prolog files from there. The KnowRob
tests in `test_avocado_cutting.py` and in
`test/semantic_digital_twin_test/test_adapters/test_knowrob_bridge.py` are skipped where
KnowRob is not installed.

## Opening the pieces in Isaac Sim

`export_to_usd.py` runs a demonstration headless and writes the pieces it ends with to a
USD file. It needs `usd-core` (`pip install usd-core`, an optional dependency of
`semantic_digital_twin`):

```bash
python -m integrations.export_to_usd slicing --seed 9                 # writes avocado_slicing.usda
python -m integrations.export_to_usd peeling --output peel.usd         # binary USD instead of text
```

Start Isaac Sim (installed with pip, it is the `isaacsim` command of its Python
environment), open the file with *File → Open* and press *Play*. The stage is in metres
with z up, lit from all round and from one side, and has a physics scene with gravity
and a static floor at the height of the cutting board. Under `/World`, each piece is a
rigid body with its mass, centre of mass and inertia:

- **Parts** are meshes that are only seen, with normals smooth over the fruit's own
  surface and sharp along cut edges. Each is bound to a preview surface material
  (`/World/looks`) showing its material's painting, and the skin's bumps as a normal map.
  The paintings are written as PNG files into a folder named after the stage next to it,
  such as `avocado_slicing_paintings/`.
- **Labels:** every piece and part carries what it is as a semantic label of the
  taxonomy `class` (`avocado_piece`, `peel`, `flesh`, `pit`), which Isaac Sim's synthetic
  data uses to segment its images. It also carries its annotation's class and qualities as
  `sdt:` attributes, such as `sdt:firmness`, `sdt:ripeness` and `sdt:ripenessStage`, which
  cramera reads.
- **Collisions:** the collision shapes are convex-hull meshes with the purpose *guide*,
  so they collide but are not drawn. They are bound to a physics material as slippery as
  the avocado, whose PhysX compliant contact sinks in as far per newton as the standard
  press does into the avocado (stiffness = firmness ÷ 10 mm), critically damped for the
  piece's mass. Each convex shape has a core, the shape shrunk inward by those 10 mm,
  bound to a material ten times stiffer: a press that sinks in deeper meets a stiffer
  fruit, as MuJoCo's contacts stiffen past the press depth, instead of pushing the piece
  through what it lies on.
- **Sticking:** pieces stuck together, such as halves round the pit, are joined by a
  fixed joint (`/World/adhesions`) that breaks under the force and the torque they stick
  with.

To write the pieces at any other moment, from your own code:

```python
from pathlib import Path
from integrations.fruit_stage import FruitStage

FruitStage(
    fruit_world=demonstration.fruit_world, fruit=demonstration.fruit, floor_height=0.02
).write(path=Path("pieces.usda"))
```

Without `fruit`, the parts get one plain colour each and the stage has no physics
materials and no joints.

cramera's `cramera-import` reads such a stage, adhesions included. The semantic digital
twin's `USDComponentParser` reads it only while no pieces stick together: it rejects a
stage with a physics joint outside every component, and an adhesion joins two pieces,
each a component of its own. A stage saved from Isaac Sim with `--save-usd` holds the
tools, and the hinges and adhesions left at the end of a run, so the same applies.

Only the pieces go into the file: the knife, the poles and the spoon do not, so pieces
the poles held fall onto the floor once the simulation plays, and the segments of a
peeled strip are no longer joined by hinges.

### Every stage of ripeness side by side

To look at the avocado itself at every ripeness, `integrations/export_ripeness_to_usd.py`
writes a whole avocado for each stage of ripeness in a row on one floor, from unripe to
overripe, each as firm as the middle of its stage (about 89, 20 and 8 N):

```bash
python -m integrations.export_ripeness_to_usd            # writes avocado_ripeness.usda
python -m integrations.export_ripeness_to_usd --seed 3   # another pit and look, the same for all three
```

Open `avocado_ripeness.usda` in Isaac Sim. The avocados lie under `/World/unripe`,
`/World/ripe` and `/World/overripe`; select one in the *Stage* panel and press *F* over
the viewport to bring it into view. Each is a stage of its own in the folder
`avocado_ripeness/` next to it, which can also be opened alone. All three grow from one
seed, so only their ripeness tells them apart: the colour of the skin, their labels and
how softly they collide.

## Running the demonstrations in Isaac Sim

The demonstrations also run live in Isaac Sim's PhysX instead of MuJoCo: the same
avocado, cuts, scoops, hinges, resistances and bruising, with the knife, the board, the
poles and the spoon on the stage. `integrations/run_in_isaac_sim.py` starts Isaac Sim
and runs one, in Isaac Sim's window or headless:

```bash
source ~/env_isaacsim_avocado/bin/activate
export OMNI_KIT_ACCEPT_EULA=YES
python -m integrations.run_in_isaac_sim cutting --seed 7
python -m integrations.run_in_isaac_sim slicing --headless
python -m integrations.run_in_isaac_sim slicing --headless --save-usd slicing.usda
python -m integrations.run_in_isaac_sim slicing --headless --record-usd slicing_run.usd
python -m integrations.run_in_isaac_sim peeling --ros    # source ROS 2 first
python -m integrations.run_in_isaac_sim cutting --cramera
python -m integrations.run_in_isaac_sim tracy_cutting --headless --record-usd tracy.usd
```

- `--save-usd` writes Isaac Sim's stage as the run leaves it, the board, the knife, the
  poles and the spoon with the pieces, and the paintings into a folder named after it
  next to it (`slicing_paintings/`). Isaac Sim opens and simulates it as it is.
  Each piece is a component labelled with what it is, its parts too, as the USD export
  labels them, so cramera's `cramera-import` reads it with its `sdt:` attributes.
- `--record-usd` records the run to a USD file, and the paintings into a folder named
  after it next to it. Isaac Sim plays it back on its timeline at the speed it was
  simulated, smoothly, however long a cut took to compute: every piece the run ever had
  is in it, shown only while it existed and where it was, 30 frames a second, without
  physics, so nothing falls on its own. Open it in Isaac Sim and press Play. It cannot be
  combined with `--save-usd`.
- `--ros` publishes the world of the pieces on ROS 2 while the demonstration runs, as
  `publish_on_ros.py` does, and keeps publishing it until Enter is pressed.
- `--cramera` serves the pieces, the board and the tools to cramera while the
  demonstration runs, as `publish_on_cramera.py` does, until Enter is pressed;
  `--name NAME` then saves the recording under that name, listed as, for example,
  "Cutting, seed 7, Isaac Sim". It needs cramera-bridge in Isaac Sim's environment too
  (`pip install --no-deps -e` cramera's `packages/protocol`, `packages/viewer` and
  `packages/bridge`, and the workspace's `segmind`).

It needs a Python environment with both Isaac Sim and the workspace's packages. Keep it
apart from the workspace's `.venv` and from a plain Isaac Sim environment: the workspace
needs mujoco 4, while Isaac Sim pins mujoco 3.8 (for its Newton backend, which this does
not use) and websockets 12. One way to make it is to copy an Isaac Sim 6.0.1 environment
and install the workspace's packages into the copy as editables, constrained to the
versions Isaac Sim already has (`pip freeze`, without mujoco and websockets).

From code, a demonstration takes the studio to build its scene in:

```python
from isaacsim import SimulationApp

app = SimulationApp({"headless": True})
from demos.demonstrations import Demonstration          # only once Isaac Sim runs
from integrations.isaac_studio import IsaacStudio

Demonstration.SLICING.create(headless=True, pit_seed=7, studio=IsaacStudio(app=app)).run()
```

How it differs from MuJoCo:

- **Scene:** `IsaacStudio` reads the avocado from its MuJoCo model, random pit and convex
  shapes included, and builds the scene on Isaac Sim's stage with the prims
  `integrations/fruit_prims.py` writes, which the USD export writes too.
- **Bodies:** PhysX takes new bodies and joints while it simulates, so a cut does not
  rebuild the scene. A held or gripped piece and the tools are kinematic rigid bodies.
- **Sticking:** an adhesion is a joint free on every axis whose drives pull the pieces
  back together as fast as the adhesion's time constant: a soft weld that stretches
  under load as MuJoCo's does, and tears when stretched too far. A rigid fixed joint
  would drag the half along with the pit. Its load is worked out from the stretch, as
  PhysX reports no joint's load.
- **Hinges:** a peeled strip's segments are joined by revolute joints, as stiff as PhysX
  makes them.
- **Contacts:** PhysX's compliant contacts are linear, so each convex shape of a piece
  has a stiffer core 10 mm inside it, as in the USD export. An overripe avocado pressed
  onto the board with 800 N sinks about 27 mm in Isaac Sim, against 13 mm in MuJoCo, and
  is bruised in both.
- **Speed:** the demonstrations run three to five times slower than in MuJoCo, headless:
  cutting about 38 s, scooping 63 s, slicing 88 s, peeling 165 s, Tracy cutting 156 s.

The tests in `test/coraplex_test/test_avocado_isaac_sim.py` skip where Isaac Sim is not
installed. In Isaac Sim's environment, run them without the test folders' conftest,
which loads every package's database interface:

```bash
python -m pytest test/coraplex_test/test_avocado_isaac_sim.py --noconftest
```

## Handing it over to reinforcement learning

`integrations/export_rl_package.py` writes the avocado as a folder that needs only
`mujoco` and `numpy`, to build learning environments on. From this folder:

```bash
python -m integrations.export_rl_package --out avocado_rl --variants 16 --seed 0
```

It holds the whole avocado with 16 pit variants and a model per stage of ripeness, the
avocado pre-split round the pit and across into pieces held by welds an environment
releases (`--cross-cuts`, 4 cuts across each half by default), the parameters over
ripening, the force laws of `avocado_physics.py`, and its own tests and README, which
describes it all. Its `randomize.py` sets the ripeness and the pit variant of a loaded
model without compiling it again, for one simulation or a batch. `--usd` also writes the
whole avocado at each stage of ripeness to USD. The package holds no environment,
rewards or training.

`avocado_physics.py` lies in this folder, not in `fruit/`, because the package ships it
next to `randomize.py`, which imports it as a module of its own; the texture, the
cuttable fruit and the resistances call the same functions, so the package and the
demonstrations share one set of force laws.

## How it works

`cutting.py` (`CuttableFruit`) keeps each part as an exact solid (`manifold3d`). When
the knife's edge has gone past the whole section of a piece in the blade's plane, it
cuts those solids along the plane, removes the piece's body from the simulation and adds
one body per new piece. Each new body carries on from the pose and velocity of the body
it was cut from and collides through convex shapes that stay out of the other pieces.

The fruit never calls a simulator itself. It asks a `FruitSimulation`
(`fruit/simulation.py`) for poses, forces, contacts and constraints, and to add and
remove bodies. `MuJoCoFruitSimulation` (`fruit/mujoco_simulation.py`) is the one there is
now. MuJoCo cannot split a body while it simulates, so it edits the scene's `MjSpec` and
recompiles it with `MjSpec.recompile` once a change is committed. The demonstrations
describe their scene (`demos/studio.py`: the avocado's pose, the board, the poles, and
the knife and spoon led by hand) without naming a simulator, and a `Studio` builds that
scene in its simulator: `MuJoCoStudio` (`demos/mujoco_studio.py`) by default.

- **Knife strokes** (`knife_strokes.py`): straight down, round the pit (as a cook turns
  the fruit against the knife), round the pit level with the board however the fruit
  lies, and scoring the skin to a set depth. The pit stops the
  blade, and flesh within 1.5 mm of the pit need not be cut, as it tears away from a
  real pit.
- **Scooping:** the space the spoon's bowl holds is added up along its real path, every
  2 mm. The flesh in it comes out once the bowl, having been at least 90 % full, comes
  out of the flesh, so a different spoon path gives a different scoop.
- **Peeling:** a strip is cut into segments joined by hinge constraints. While it is
  peeled off, the segments are turned about the hinge lines so that the strip lays
  itself flat.
- **Holding:** a piece reaching into a pole is fixed in place; a gripped piece is led
  by hand (a mocap body in MuJoCo).
- **Forces:** before each step, the resistances of `resistance.py` apply their forces
  to the tools and the pieces through the simulation (`xfrc_applied` in MuJoCo). After
  it, the welds that carry too much are broken and the bruises recorded.
- **Painting:** each part's texture coordinates are worked out from where its points lie
  in the fruit, so a cut needs to carry nothing over. The flesh's depth under the skin
  comes from a distance transform of the whole fruit.
- **Mirroring:** `fruit_world.py` brings the `semantic_digital_twin` world up to date
  with the pieces. The KnowRob bridge, the ROS 2 publisher and the USD stage all read
  that world.

### Files

| File                                      | Contents                                                 |
|-------------------------------------------|----------------------------------------------------------|
| `fruit/cutting.py`                        | The cuttable fruit: pieces, parts, cuts, scoops, hinges, adhesions, bruises. |
| `fruit/appearance.py`                     | How the avocado looks, and where each piece lies in its paintings. |
| `fruit/fruit_material.py`                 | What the parts are made of.                              |
| `fruit/texture.py`                        | How the avocado's texture depends on its firmness.       |
| `fruit/resistance.py`                     | The force the material puts up against knife and spoon.  |
| `fruit/adhesion.py`                       | Pieces that stick together until pulled apart.           |
| `fruit/knife_strokes.py`                  | The paths the knife's blade takes.                       |
| `fruit/random_pit.py`                     | The random pit and the cavity fitted to it.              |
| `fruit/simulation.py`                     | What the fruit asks of a simulator, and a viewer of it.  |
| `fruit/mujoco_simulation.py`              | The fruit simulated in MuJoCo, and MuJoCo's viewer.      |
| `integrations/isaac_simulation.py`        | The fruit simulated in Isaac Sim's PhysX, and its window. |
| `integrations/isaac_studio.py`            | The scene built on Isaac Sim's stage.                    |
| `integrations/run_in_isaac_sim.py`        | Run a demonstration in Isaac Sim.                        |
| `integrations/stage_recording.py`         | A run recorded for Isaac Sim to play back on its timeline. |
| `integrations/fruit_prims.py`             | The prims of the pieces on a USD stage, live or in a file. |
| `fruit/exceptions.py`                     | The errors the fruit model raises.                       |
| `avocado_physics.py`                      | The force laws as numpy functions, shared by the demos and the package for reinforcement learning. |
| `demos/solid_avocado_demonstration.py`    | What every demo shares: scene, viewer, laying aside.     |
| `demos/held_avocado_demonstration.py`     | The avocado on poles, and halving it.                    |
| `demos/studio.py`                         | The scene, described apart from any simulator.           |
| `demos/mujoco_studio.py`                  | The scene built in MuJoCo.                               |
| `demos/demonstrations.py`                 | The twelve demonstrations, chosen by name.               |
| `demos/*_demo.py`                         | The twelve demonstrations.                               |
| `demos/tracy_demonstration.py`            | What Tracy's demos share: the knife, turning the avocado, gripping, moving a hand to a pose, the left hand touching the avocado. |
| `demos/robot_in_scene.py`                 | A robot in the scene: its arms' kinematics, what their hands hold, their links as shapes and tools. |
| `demos/motion_planning.py`                | A robot's arm motions planned with `giskardpy`, clear of obstacles and of its other arms. |
| `demos/exceptions.py`                     | The errors the demonstrations raise.                     |
| `demos/avocado_model.py`                  | The avocado's model, its meshes fetched from `private_meshes`. |
| `integrations/fruit_world.py`             | The pieces as a `semantic_digital_twin` world.           |
| `integrations/fruit_stage.py`             | The pieces of that world as a USD stage for Isaac Sim.   |
| `integrations/export_to_usd.py`           | Run a demonstration and write its pieces to USD.         |
| `integrations/export_ripeness_to_usd.py`  | Write a whole avocado at each stage of ripeness to USD.  |
| `integrations/export_rl_package.py`       | Write the avocado as a package for reinforcement learning. |
| `integrations/rl_package/`                | The package's own files: its module, tests, schema, parameter descriptions and README. |
| `integrations/fruit_world_publisher.py`   | The pieces' world published on ROS 2.                    |
| `integrations/publish_on_ros.py`          | Run a demonstration and publish its pieces on ROS 2.     |
| `integrations/mirrored_equipment.py`      | The board and the tools as bodies of the pieces' world.  |
| `integrations/exceptions.py`              | The errors of handing the scene to other systems.        |
| `integrations/publish_on_cramera.py`      | Run a demonstration and show it in cramera.              |
| `integrations/cramera_runs.py`            | The demonstrations as runs of cramera's Runs tab.        |
| `integrations/ask_knowrob.py`             | Join the published world and ask KnowRob about it.       |
| `resources/studio.xml`                    | The sky, floor, lights and materials of the scene.       |
| `test_*_demo.py`                          | Each demonstration run headless, as CI runs it.          |

## Tests

| Test file | What it covers |
|---|---|
| `test/coraplex_test/test_avocado_cutting.py` | Cutting, holding, separating, scooping, hinges, gripping, the random pit, the texture over ripening, adhesion, bruising, the knife's and spoon's resistance, how the avocado looks, the world, its annotations, storing it in a database, publishing it on ROS 2, bridging it to KnowRob, the USD stage, which the semantic digital twin's USD parser reads back, the avocado at every stage of ripeness side by side, meshes in the scene, an arm's kinematics, planning Tracy's arm motions, Tracy pressing and turning the avocado under the knife, also after it is pushed, opening it, taking the pit out, dicing, peeling with the knife, squeezing it to tell how ripe it is, bruised flesh showing on a cut face, fetching the avocado's meshes from `private_meshes`, how the demos draw MuJoCo's viewer, and their command line. |
| `test/coraplex_test/test_avocado_rl_package.py` | The force laws as numpy functions against the demos' own results, and the package for reinforcement learning: its own tests, and its contacts and fruits against the demos'. |
| `test/semantic_digital_twin_test/test_semantic_annotations/test_food_qualities.py` | The new qualities and the mixins for what can be cut and what sticks. |
| `test/semantic_digital_twin_test/test_adapters/test_knowrob_bridge.py` | What the bridge tells KnowRob and makes it forget. |

The USD and KnowRob tests are skipped where `usd-core` or KnowRob is not installed, and
Tracy's where its description or the knife's mesh is not. The first four demos also run headless in the CI matrix of
`.github/workflows/examples_and_demos.yml`. The tests that load the avocado download its
meshes the first time, as the demonstrations do; the tests of the download itself serve
the files from memory.

From the repository's root:

```bash
python -m pytest test/coraplex_test/test_avocado_cutting.py
python -m pytest test/coraplex_test/test_avocado_rl_package.py
```

## Limits

- MuJoCo cannot add or remove bodies while it runs, so every finished cut, scoop, grip
  or release rebuilds the scene, and the viewer shows "Loading…" while it loads the new
  model. The demos rebuild 5 (cutting) to 14 (peeling) times; a model the viewer already
  shows is not loaded again.
- The meshes of the world's bodies are written to temporary files that are deleted when
  the process exits.
- The knife, the board, the poles and the spoon are not in the `semantic_digital_twin`
  world; only the avocado's pieces are.
- The pieces stay rigid: an overripe avocado does not visibly squash or smear, and its
  give under a press is the contacts' softness.
- The fruit softens evenly, though a real one stays firmer at the apex than near the
  pit, and its firmness stays the same throughout a run.
- The demos lead the knife and spoon by hand (mocap), so they never stall.
- Scored skin of the held avocado stays held until gripped, so only a hand-led
  gripper peels it; its adhesion tears once it is moved.
- Bruising takes the fruit's own curvature only, so a fingertip, which presses on a
  smaller area, bruises less easily than it should.
- Only what presses the fruit from outside bruises it, never its own pieces pressing on
  each other: their convex shapes may overlap where they bridge a cavity, such as a
  half's pit pressing into the other half.
- MuJoCo's own viewer shows the paintings' colours but not the skin's bumps, which only
  the USD stage carries. The world's bodies keep one plain colour per part.
- The compliant contacts and the joints of the USD stage follow the MuJoCo model; how
  softly PhysX lets a piece sink in, when it presses through several contact points at
  once, has not been checked in Isaac Sim itself.
- The semantic digital twin's USD parser refuses joints between its components, so it
  reads back only a stage whose pieces stick nowhere.
- KnowRob keeps what it is told in memory, so it knows the pieces only while the bridge
  runs.
