# HSR guide guests to free seats demo

The HSR receives the guests arriving at the door of the kitchen lab one after the other
and guides each to a free seat of the sofa, in MuJoCo or on the real robot, one guest
for every seat free at the start:

1. It starts just inside the door, facing the first guest waiting there, looks at the
   guest and sees what they wear. For every later guest it first drives back there,
   looking at the guest.
2. Following the guest's face the whole time, it describes every guest who came before
   by what they wear, so the guest can recognize them, greets the guest and asks for
   their name and favourite drink, and asks the guest to follow it to the sofa. It asks
   again only for what it did not catch, never to confirm what it understood.
3. It drives to the sofa, its head camera looking at the sofa the whole way, scans the
   two seat places for people sitting on them and offers the guest, now standing beside
   it, the first free one, without turning its head away from the sofa: the guest may
   already sit down before the head would reach them.
4. Once the guest sat down, it introduces the guest and every guest it seated before to
   each other by name and favourite drink, looking at the guest it introduces.
5. It returns to the door for the next guest.

Whenever the robot talks to a guest, except when it offers a seat, it first looks to
where the guest stands and then follows the guest's face with its head camera, for at
least 3 seconds and until the conversation ended. The guests' names and drinks come from a script here: Anna likes
iced tea, Ben likes milk. The
[introduce seated guests demo](../hsr_introduce_seated_guests/README.md) also lets you
answer for them into the microphone.

On an empty sofa:

```
Robot: Hi, I'm Toya, nice to meet you. What's your name and what is your favourite drink?
Anna: I'm Anna and I really like iced tea.
Robot: Hmmm... I can't drink iced tea, but nice to meet you, Anna.
Robot: Please follow me to the sofa.
Robot: Please take the left seat.
Robot: A guest who came before you is wearing a blue shirt.
Robot: Hi, I'm Toya, nice to meet you. What's your name and what is your favourite drink?
Ben: I'm Ben and I really like milk.
Robot: Hmmm... I can't drink milk, but nice to meet you, Ben.
Robot: Please follow me to the sofa.
Robot: Please take the right seat.
Robot: Ben, this is Anna. Their favourite drink is iced tea.
Robot: Anna, this is Ben. Their favourite drink is milk.
0:40  saw guest 1 at the door, wearing a blue shirt
2:31  looked at the sofa: left free, right free
2:46  seated guest 1 on the left seat
3:42  saw guest 2 at the door, wearing a green shirt
5:41  looked at the sofa: left taken, right free
5:57  seated guest 2 on the right seat
6:26  done
```

The robot speaks out loud with a Piper voice and prints every sentence, the guests'
scripted answers too. The written report at the end lists what each guest wore, each
scan and each seating with the time since the start.

## What the robot sees

A window shows what the HSR's head camera (the Xtion) sees in MuJoCo, every time the
seat detection looks at a seat place and every time the robot is back at the door
looking at the waiting guest. The seat places the detection finds in view are outlined in
green when free and in red when taken, the people the camera sees in light blue. In
simulation the detection reads the seats and the people from the world model, not from
the image, so the outlines show what it decided about the image it would have looked at.

## Before the first run

The voice needs the `speech` extra, PortAudio and the `piper` program. From the
repository root, in the virtual environment of `cram_suturo`:

```bash
sudo apt install libportaudio2
uv sync --extra dev --extra speech --active --inexact
uv tool install piper-tts
```

The Piper voice (`en_GB-jenny_dioco-medium`, credited as "Jenny (Dioco)") is downloaded
into `~/.cache/huggingface/hub` on the first sentence.

## In simulation

Guests are boxes queuing in front of the door, outside the room, so the robot keeps
clear of them: one for every free seat. Each box has the color of what the guest wears,
the first guest a blue shirt, the second a green one, and in simulation that is what the
robot sees at the door. When
the robot arrives at the sofa, the guest it guides appears to its right, clear of the
coffee table on its left, as if it had followed the robot; when the robot asks the guest to sit down, the guest moves onto the
seat and the queue moves up. The guests float where they are put and nothing
in MuJoCo collides with them, so they neither fall nor get pushed off the seat. The
people sitting on the sofa from the start are red boxes. Name their seat places on the
command line, as in the milestone 0 demos; case does not matter:

```bash
python guide_guests_in_mujoco.py              # empty sofa: two guests are guided
python guide_guests_in_mujoco.py right        # right seat taken: one guest
python guide_guests_in_mujoco.py LEFT RIGHT   # full sofa: no guest, nothing happens
```

## Running it

Every command runs from inside this folder, with ROS sourced and the virtual environment
of `cram_suturo` active (`workon suturo-cram-env`):

| Run | What you see |
|---|---|
| `python guide_guests_in_mujoco.py [LEFT] [RIGHT]` | A MuJoCo viewer, the camera window, the robot's voice, and the report at the end. |
| `cramera-live guide_guests_in_mujoco.py [LEFT] [RIGHT]` | The same, also published to the cramera viewer, see below. |
| `python guide_guests_in_recordings.py --guest <door> <sofa> ...` | MuJoCo with RoboKudo perceiving recordings of the head camera, see [With recordings of the real head camera](#with-recordings-of-the-real-head-camera). |
| `python guide_guests_on_hsr.py` | The real robot, see [On the real robot](#on-the-real-robot). |
| `python test_guide_guests.py` | No viewer, no camera window, no voice; exit code 0 if, with a person on the right seat, Anna is welcomed and guided to the left seat. |

An empty sofa takes about 6 minutes in MuJoCo, about 3 per guest; publishing to cramera adds about a minute.

### Watching it in cramera

`cramera-live` runs the demo unchanged and publishes the world, the plan and the
statecharts on `http://127.0.0.1:8765` until Ctrl+C. Start a viewer in a second
terminal and open it on the live publisher:

```bash
cramera --no-browser
# then open http://127.0.0.1:8711/?live=http://127.0.0.1:8765
```

The viewer follows the robot, the guests moving from the queue to the sofa, and the plan
of each drive and scan. The robot's sentences are not shown there; they are spoken and
printed in the terminal of `cramera-live`.

### Saving a run

`cramera-onboard` runs the demo and saves its run as a scene bundle in
`~/.cramera/scenes`, which replays in the viewer without ROS, MuJoCo or Python:

```bash
cramera-onboard guide_guests_in_mujoco.py --name hsr_guide_guests_empty_sofa
```

Arguments after the options go to the demo, such as `right`. While watching with
`cramera-live`, the **Live** tab of the viewer stops and saves the recording too; do it
before Ctrl+C, which leaves without saving.

## With recordings of the real head camera

`guide_guests_in_recordings.py` runs the same plan in MuJoCo, but RoboKudo perceives the
guests and the sofa in `ros2 bag` recordings of the real HSR's head camera, as on the
real robot: it remembers the face it sees at the door, the robot looks at where that
face is and follows it, and RoboKudo checks the seats in the sofa recording. The robot
receives and guides the guests as the real HSR does: it raises its torso and looks for
the face at 1.7 m and 1.3 m above the floor, turns only its head to the sofa before it
drives there, and moves its head into its default position at the end. It neither waits
for a guest to sit down, since the sofa recording does not change, nor drives with
Pumas. Give a door and a sofa recording for every guest, in the order they arrive:

| Recording | Shows | When it plays |
|---|---|---|
| door | the guest the robot talks to at the door, standing, face visible, with the robot's `/tf` and `/tf_static` | from when the robot is about to look for the guest's face until it reaches the sofa |
| sofa | the sofa as the robot finds it when it arrives with that guest, from about 2.15 m in front, as in the [milestone 0 recordings](../../milestone_0/hsr_door_to_sofa/README.md#simulation-from-a-recording) | from the arrival at the sofa until the next guest is at the door |

The camera of a recording stays where it is put when the recording starts, so the face
and the seats keep their place in the world while the head turns to them. A door
recording's camera is put where the recording's own tf placed it on the real robot's
base, so the guest stands around the simulated robot as they stood around the real one,
wherever the simulated head looks. A sofa recording's camera is put where the head
camera is, after the robot lowered its torso and looked at the middle of the seats, as
the sofa recordings were taken. The guests are not drawn in MuJoCo: they are the people
in the recordings.

1. Start RoboKudo with the pipeline answering face and seat queries:

   ```bash
   python -m robokudo.scripts.main _ae guest_guiding
   ```

2. Run the demo from this folder, for example with the door recordings in
   `~/workspace/src/bags`, where `13` shows a person standing 1.5 m in front of the robot
   and `19` one standing 3 m in front, and the sofa recordings in `~/workspace/src/kinect`,
   where `05` shows the empty sofa and `07` a person on its left seat:

   ```bash
   python guide_guests_in_recordings.py \
       --guest ~/workspace/src/bags/13_face_1p_stand_1.5m_front ~/workspace/src/kinect/05 \
       --guest ~/workspace/src/bags/19_face_1p_stand_3m_front ~/workspace/src/kinect/07
   ```

   The first guest is offered the left seat, the second the right one, since the left
   one is taken in `07`.

The guests' answers come from the script, as in `guide_guests_in_mujoco.py`. The
recordings in `~/workspace/src/bags` are named for how many people they show, whether
they sit or stand, how far away and in which direction from the robot; take one of a
standing person for the door, since a guest waits there standing. The recordings in
`~/workspace/src/kinect` hold no tf of the robot, so they can only be sofa recordings: as
a door recording, the demo stops with `RecordedCameraNotOnBase`.

The replay publishes the recorded images stamped with `head_rgbd_sensor_rgb_frame`, the
frame RoboKudo takes the camera pose from, whatever frame they were recorded with. RoboKudo keeps the faces it remembered in
`~/.local/share/robokudo/known_faces`: when the same person appears in several
recordings, it may name them as an earlier guest. The demonstration is
`RecordedGuestGuidingDemonstration` in `coraplex/src/coraplex/guest_guiding/recordings.py`,
the replay `CameraRecordingReplay` in `coraplex/src/coraplex/cameras/recordings.py`.

## The plan

Each step below is a run of its own, since what follows depends on the scan. Before
every drive the robot parks its arm, lowers its torso, moves its head into the default position and turns its base to what it looks at, so the
head never has to turn round to a target behind it:

```
return to the door:  ParkArmsAction, MoveTorsoAction(low), CenterHeadAction, FaceAndLookAtAction(guest), NavigateAndLookAtAction(drive to the start, facing the door, look at the guest); not for the first guest
see the guest:       LookAtAction(guest)
talk to the guest:   LookAtAction(guest), FollowFaceAction(guest, 3 s), repeated while the conversation goes on
guide the guest:     ParkArmsAction, MoveTorsoAction(low), CenterHeadAction, FaceAndLookAtAction(sofa), NavigateAndLookAtAction(drive 1.5 m in front of the sofa, look at the sofa)
scan:                MoveTorsoAction(low), DetectSeatsAction(each seat), MoveTorsoAction(low)
offer the seat:      no run; the robot only speaks, its camera still on the sofa
```

The robot scans with its torso low: a higher torso lifts the parked arm into the view
of the head camera, where it covers the seats. In simulation the face of a guest is
where its box is; following it is `FollowFaceAction` in
`coraplex/src/coraplex/robot_plans/actions/core/misc.py`.

The demonstration is `GuestGuidingDemonstration` in
`coraplex/src/coraplex/guest_guiding/demonstration.py`; the scene, the drives and the scan are shared
with the milestone 0 demos and the look-at-sofa demo, in
`coraplex/src/coraplex/guest_guiding/sofa.py`.

## On the real robot

Ran through with two guests on 2026-12-16, with `--without-microphone`; asking the guests
for their name and drink has not been tried in the whole demo yet. `guide_guests_on_hsr.py` runs the same plan with `PumasPlanExecutor`
from `coraplex/src/coraplex/pumas_navigation.py`: Pumas drives every path-planned drive
to its target, planning the path on its laser map, while Giskard keeps the head camera
on the sofa or on the guest. Giskard then turns the base on the spot. See the
[Pumas navigation demo](../../../coraplex_hsr_pumas_navigation_demo/README.md).

The kitchen is placed on the laser map `apartment_master1_e57` at the same `map_T_scene` as
in the [milestone 0 demo](../../milestone_0/hsr_door_to_sofa/README.md). The door, the
waiting guest and the spot beside the robot are given in the kitchen's frame, so they
follow it onto the map.

1. Sync the robot clock, stop the TMC localization, start AMCL on `apartment_master1_e57`,
   set the start pose in RViz and start Pumas (`~/start_pumas_live.sh`), as the
   *Pumas HSR Übergabe* handover describes.
2. In every further terminal, `source ~/ros_clean_env.sh` first, so all processes use the
   robot's RMW, then start Giskard:
   `$PY -m giskardpy.middleware.ros2.scripts.iai_robots.hsr.hsr_velocity`
3. Start RoboKudo with the pipeline answering both the seat queries and the face
   queries: `$PY -m robokudo.scripts.main _ae guest_guiding`. The `seat_place_occupancy`
   and `face_tracking` pipelines each answer only one of them, and only one pipeline can
   serve RoboKudo's query action at a time.
4. Put the robot 1 m inside the room, facing out of the door, with the first guest waiting
   outside, about 0.6 m in front of the door. Closer than that, the head cannot tilt up to
   the face of a tall guest. Connect a microphone to the computer running the demo.
5. Run `guide_guests_on_hsr.py` with the repository's `.venv`, which holds `cramspeech`:
   `../../../../../.venv/bin/python guide_guests_on_hsr.py`. It takes the options of the
   [human-robot interaction demo](../../../../../cramspeech/demo/human_robot_interaction/README.md),
   such as `--list-devices`, `--device`, `--guest-count`, `--voice loudspeaker` and
   `--echo-duration`, which mutes the microphone longer after each sentence when the robot
   hears the end of its own question as the guest's name.

Without a microphone, add `--without-microphone`: the robot then asks the guests nothing,
says what it does and what the guest should do where it has not just said so, and introduces the guests
to each other as guest 1 and guest 2. No speech model is loaded.

After the conversation at the door, the robot turns only its head to the sofa and drives
there; Pumas turns the base on the way. Once the last guest is introduced, the head moves
into its default position.

Before the first sentence, the demo waits until RoboKudo has fetched the world with the
kitchen from Giskard, which takes about 20 seconds after a fresh start. Restart RoboKudo
whenever Giskard was restarted, since it keeps the world it fetched.

### One step at a time

To try the demo's steps on the robot one by one, set up steps 1 to 3 above, then run one
of these. Each does exactly what the whole demo does in that step:

| Step | Run | Where the robot starts | Needs |
|---|---|---|---|
| Seat detection | `$PY scan_sofa_on_hsr.py` (this folder) | about 1.5 m in front of the sofa, facing it | AMCL, Giskard, RoboKudo |
| Driving to the sofa, looking at it | `$PY look_at_sofa_while_driving_on_hsr.py` (in [`../hsr_look_at_sofa_while_driving`](../hsr_look_at_sofa_while_driving/README.md)) | at the door | AMCL, Pumas, Giskard |
| Looking at and following a face | `$PY follow_guest_face_on_hsr.py` (this folder) | at the door, facing out, a person outside | AMCL, Giskard, RoboKudo |
| Conversation | `$PY cramspeech/demo/human_robot_interaction/demo.py --voice loudspeaker` (from the repository root) | anywhere; the robot does not move | a microphone and a loudspeaker, no ROS |

- The seat detection parks the arm, lowers the torso, looks at each seat place, says
  which seats are free and prints the report.
- The face following looks at the guest at `face_height`, remembers the largest face
  in view and follows it for 30 seconds (`following_duration` of `FaceFollowingStep`)
  without saying anything.
- The conversation is the human-robot interaction demo of cramspeech, the same
  conversation the demo holds at the door; see its
  [README](../../../../../cramspeech/demo/human_robot_interaction/README.md) for the
  microphone options. `--voice robot` speaks with the HSR's speaker instead.

`SofaScanningStep` and `FaceFollowingStep` are in
`coraplex/src/coraplex/guest_guiding/steps.py`.

Differences from the simulation with boxes, most of them in
`coraplex/src/coraplex/guest_guiding/real_robot.py`: `PerceivedGuestGuidingDemonstration`
holds what the simulation with recordings shares, receiving and guiding guests who are
people, and `RealGuestGuidingDemonstration` adds Pumas, the map and the wait for a guest
to sit down:

- Before it greets a guest, the robot raises its torso and looks for their face at 1.7 m and
  1.3 m above the floor in turn (`searched_face_heights`), up to 5 times, until RoboKudo sees
  one. It greets the guest anyway if it sees none.
- The robot introduces the guests to each other once RoboKudo sees the second one sitting, or
  after scanning the sofa 4 times for them (`seating_check_count`).
- It looks with the RGB-D camera, the one RoboKudo sees with.
- The guests are people; the demo puts no boxes into the world and moves none.
- Two guests are guided. When the robot finds no free seat it says so to the guest.
- The robot cannot tell what a guest wears: RoboKudo has no perception of clothing, so
  it does not describe the guests who came before. The report only notes that it saw
  each guest.
- The guests answer into the microphone, as in the
  [introduce seated guests demo](../hsr_introduce_seated_guests/README.md), and the
  robot speaks with the HSR's own speaker, the microphone muted meanwhile.
- The robot looks for the face of a standing guest at a height above the floor, not at the
  top of a box. When it first follows the guest's face at the
  door, it has RoboKudo remember the largest face in view under the guest's name and
  then follows the face RoboKudo identifies by that name, at the door and on the sofa.
  The name is `guest_<number>_<run_label>`, as RoboKudo keeps the faces of earlier runs
  in `~/.local/share/robokudo/known_faces`; delete old ones there from time to time.
- The robot checks the seats with the people RoboKudo sees sitting on them.
