# HSR look at sofa while driving demo

The HSR starts at the door of the kitchen lab and drives to the sofa in MuJoCo. Its head
camera looks at the sofa during the whole drive, and the base drives forwards around the
furniture, so the lidar at its front faces the way it drives.

Every command runs from inside this folder, with ROS sourced and the workspace's virtual
environment:

| Run | What you see |
|---|---|
| `python look_at_sofa_while_driving_in_mujoco.py` | A MuJoCo viewer. |
| `python test_look_at_sofa_while_driving.py` | No viewer; exit code 0 if the camera looks at the sofa after the drive. |
| `python look_at_sofa_while_driving_on_hsr.py` | The real robot driven by Pumas; start AMCL, Pumas and Giskard as the [guest guiding demo](../hsr_guide_guests_to_free_seats/README.md#on-the-real-robot) describes and put the robot at the door. |

The plan:

```
ParkArmsAction(all arms)
MoveTorsoAction(low)
CenterHeadAction
FaceAndLookAtAction(
    FaceAtAction(sofa),
    LookAtAction(sofa))
NavigateAndLookAtAction(
    PathPlanningNavigateAction(1.5 m in front of the sofa, facing it),
    LookAtWhileDrivingAction(sofa))
```

The scene, the drive and the physics settings are shared with the milestone 0 demos, in
`coraplex/src/coraplex/sofa_demonstrations.py`.

| Measured in MuJoCo, without a viewer | |
|---|---|
| Camera off the sofa's origin | at most 0.005 rad |
| Driving direction off the front of the base | at most 0.02 rad |

On the real robot, on the laser map `apartment_master1_e57`, it ran through once, on
2026-12-16: 53 s from the accepted goal to the end, the base 0.13 m from its goal and
facing the sofa. That run aimed the wide-angle camera in the middle of the head, as the
simulation does; `look_at_sofa_while_driving_on_hsr.py` now aims the RGB-D camera, which
RoboKudo sees with, and has not run on the robot since. Restart Giskard after changing where
the kitchen lies on the map, since Giskard keeps the kitchen between runs.
