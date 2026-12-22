# HSR introduce seated guests demo

The HSR receives the guests at the door, gets to know them, guides them to the free
seats of the sofa and introduces them to each other in MuJoCo, exactly as the
[guest guiding demo](../hsr_guide_guests_to_free_seats/README.md) does. There, the
guests' names and drinks come from a script; here, you answer for each guest into this
computer's microphone. Whisper hears the answer and the introduction model reads the
name and drink from it. The robot asks again only for what it did not catch, never to
confirm what it understood.

The sentences are those of the human-robot interaction demo of cramspeech
(`cramspeech/demo/human_robot_interaction`). The robot speaks them out loud with a Piper
voice and prints them, and a window shows what its head camera sees, as the
guest guiding demo describes.

The description of the first guest and the introductions start with the second guest,
so leave the sofa empty for them; a person on a seat from the start leaves room for one
guest only.

## Before the first run

From the repository root, in the virtual environment of `cram_suturo`:

```bash
sudo apt install libportaudio2
uv sync --extra dev --extra speech --active --inexact
uv tool install piper-tts
```

The Piper voice is downloaded into `~/.cache/huggingface/hub` on the first sentence. The
microphone demo also downloads Whisper (`small`, about 480 MB) and the introduction model
(about 1 GB) on its first run; when Whisper fails with `libcublas.so.12` missing, run it
with `CUDA_VISIBLE_DEVICES=` (empty) so it runs on the CPU.

## Running it

Every command runs from inside this folder, with ROS sourced and the virtual environment
of `cram_suturo` active (`workon suturo-cram-env`):

| Run | What you see |
|---|---|
| `python introduce_guests_from_microphone_in_mujoco.py` | A MuJoCo viewer, the camera window, the robot's voice, and the report at the end; answer for each guest when the robot asks. |
| `python test_introduce_guests.py` | No viewer, no camera window, no voice; exit code 0 if, on an empty sofa, both scripted guests of the guest guiding demo were welcomed and seated. |

An empty sofa takes about 6 to 7 minutes in MuJoCo.

## The code

`GuestGuidingDemonstration` in `coraplex/src/coraplex/guest_guiding/demonstration.py` lets its `host`
talk with each guest. The hosts that introduce the guests, `ScriptedHost` and
`ListeningHost`, are in `coraplex/src/coraplex/guest_guiding/introductions.py`; the voice that
speaks out loud is `SpokenVoice` in `coraplex/src/coraplex/voices/spoken.py`, and the
camera window is `SimulatedCameraView` in `coraplex/src/coraplex/cameras/view.py`.

Never run on the real robot.
