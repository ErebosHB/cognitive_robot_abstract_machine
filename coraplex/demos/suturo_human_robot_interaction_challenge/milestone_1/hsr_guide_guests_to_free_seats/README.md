# HSR guide guests to free seats demo

The HSR guides the guests arriving at the door of the kitchen lab to the free seats of
the sofa, in MuJoCo, until the sofa is full:

1. It starts at the door and drives to the sofa, its head camera looking at the sofa
   the whole way, and scans the two seat places for people sitting on them.
2. While a seat is free, it drives back to the door looking at the door, where a guest
   waits, says which seats are free and asks the guest to follow it to the first free
   seat. It drives back to the sofa looking at that seat, asks the guest, now standing
   beside it, to sit down, and scans the sofa again.
3. Once the sofa is full, it drives back to the door, tells the waiting guest that no
   seat is left, and sums up what it found out during the run.

Whenever the robot talks to a guest, it first looks to where the guest stands and then
follows the guest's face with its head camera while it speaks, for at least 3 seconds.

```
Robot: The left seat of the sofa is free.
Robot: Please follow me to the left seat.
Robot: Please take the left seat.
Robot: I am sorry, no seat on the sofa is left for you.
Robot: I looked at the sofa 2 times. At first, one of its 2 seats was free. I guided one guest, to the left seat. No seat on the sofa is free. That took me 3 minutes.
0:51  looked at the sofa: left free, right taken
2:14  seated guest 1 on the left seat
2:29  looked at the sofa: left taken, right taken
3:00  done
```

The robot speaks through the computer's speakers with speech-dispatcher (`spd-say`) and
prints every sentence. The written report at the end lists each scan and each guest with
the time since the start.

## In simulation

Guests are blue boxes queuing in front of the door, outside the room, so the robot
keeps clear of them: one for every free seat and one more, who finds the sofa full. When
the robot arrives at the sofa, the guest it guides appears beside it, as if it had
followed the robot; when the robot asks the guest to sit down, the guest moves onto the
seat and the queue moves up. The guests float where they are put and nothing
in MuJoCo collides with them, so they neither fall nor get pushed off the seat. The
people sitting on the sofa from the start are red boxes. Name their seat places on the
command line, as in the milestone 0 demos; case does not matter:

```bash
python guide_guests_in_mujoco.py              # empty sofa: two guests are guided
python guide_guests_in_mujoco.py right        # right seat taken: one guest
python guide_guests_in_mujoco.py LEFT RIGHT   # full sofa: no guest
```

## Running it

Every command runs from inside this folder, with ROS sourced and the virtual environment
of `cram_suturo` active (`workon suturo-cram-env`):

| Run | What you see |
|---|---|
| `python guide_guests_in_mujoco.py [LEFT] [RIGHT]` | A MuJoCo viewer, the robot's voice, and the report at the end. |
| `cramera-live guide_guests_in_mujoco.py [LEFT] [RIGHT]` | The same, also published to the cramera viewer, see below. |
| `python test_guide_guests.py` | No viewer, no voice; exit code 0 if one guest is guided to the left seat with a person on the right seat. |

One guest takes about 3 minutes in MuJoCo, an empty sofa about 4; publishing to cramera adds about a minute.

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

## The plan

Each step below is a run of its own, since what follows depends on the scan. Before
every drive the robot parks its arm and turns its base to what it looks at, so the
head never has to turn round to a target behind it:

```
drive to the sofa:   ParkArmsAction, FaceAndLookAtAction(sofa),
                     NavigateAndLookAtAction(drive 1.5 m in front of the sofa, look at the sofa)
scan:                MoveTorsoAction(high), DetectSeatsAction(each seat), MoveTorsoAction(low)
return to the door:  ParkArmsAction, FaceAndLookAtAction(guest), NavigateAndLookAtAction(drive to the start, facing the door, look at the guest)
talk to the guest:   LookAtAction(guest), FollowFaceAction(guest, at least 3 s), while the robot speaks
guide the guest:     ParkArmsAction, FaceAndLookAtAction(seat), NavigateAndLookAtAction(drive 1.5 m in front of the sofa, look at the seat)
```

The robot talks to the guest at the door before guiding them, beside it at the sofa
before they sit down, and at the door once no seat is left. In simulation the face of a
guest is where its box is; following it is `FollowFaceAction` in
`coraplex/src/coraplex/robot_plans/actions/core/misc.py`.

The demonstration is `GuestGuidingDemonstration` in
`coraplex/src/coraplex/guest_guiding.py`; the scene, the drives and the scan are shared
with the milestone 0 demos and the look-at-sofa demo, in
`coraplex/src/coraplex/sofa_demonstrations.py`.

Never run on the real robot.
