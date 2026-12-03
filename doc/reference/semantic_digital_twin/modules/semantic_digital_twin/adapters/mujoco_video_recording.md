[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.mujoco_video_recording`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py) (374 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (7 active, 4 test-only, 0 unreferenced)

## Overview

Implements `MujocoVideoRecorder`, `RecordedVideo`, `VideoResolution`, and `_FrameCaptureCallback` to mirror a `World` into a headless EGL/OSMesa `MujocoSim` and capture offscreen RGB frames on world state changes or synchronous physics stepping.

## Contents

- **Classes:** [`VideoResolution`](#class-videoresolution) (0 methods), [`RecordedVideo`](#class-recordedvideo) (2 methods), [`_FrameCaptureCallback`](#class-_framecapturecallback) (1 methods), [`MujocoVideoRecorder`](#class-mujocovideorecorder) (8 methods)

## Classes

### Class `VideoResolution`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L29-L40`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L29-L40) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Pixel dimensions of a rendered video frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `int` | *(required)* | The frame width in pixels. |
| `height` | `int` | *(required)* | The frame height in pixels. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RecordedVideo`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L44-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L44-L83) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

The raw result of a `MujocoVideoRecorder` session, before encoding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frames` | `list[np.ndarray]` | *(required)* | The captured RGB frames, in playback order. |
| `frames_per_second` | `int` | *(required)* | The rate the frames are encoded at. |

#### `RecordedVideo.frame_timestamps`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L58-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L58-L67) (10 LOC)

```python
@property
def frame_timestamps(self) -> list[float]
```

**Explanation:** Computes per-frame timestamps in seconds on the encoded video timeline as `[i / self.frames_per_second for i in range(len(self.frames))]`. Because the world may be driven faster or slower than wall-clock time, timestamps are derived from `frames_per_second` rather than recorded from wall time.

**Contract (Docstring):** Each frame's position, in seconds, on the *encoded video's own timeline*
(`index / frames_per_second`) - not a real-world or simulated-world clock. Whatever
drove `MujocoVideoRecorder.world` (a plan, manual stepping, ...) is not
necessarily paced to real time, so these are the only timestamps that stay meaningful
once the frames are encoded into a video. Derived from `frames_per_second` rather
than stored, since it never carries information `frames_per_second` doesn't already.

**Returns:** `list[float]`

**Implementation Details:**
- Key calls: `range`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 2)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/file_reader_interface.py:203 (FileReaderInterface.__init__)`, `robokudo/src/robokudo/io/file_reader_interface.py:211 (FileReaderInterface.has_new_data)`, `robokudo/src/robokudo/io/file_reader_interface.py:214 (FileReaderInterface.has_new_data)`, `robokudo/src/robokudo/io/file_reader_interface.py:220 (FileReaderInterface.get_next_data)`, `robokudo/src/robokudo/io/file_reader_interface.py:222 (FileReaderInterface.get_next_data)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:108 (test_recorded_video_frame_timestamps_are_derived_from_frames_per_second)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:191 (test_frame_timestamps_are_positions_on_the_encoded_videos_own_timeline)`

#### `RecordedVideo.write`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L69-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L69-L83) (15 LOC)

```python
def write(self, output_path: Path) -> Path
```

**Explanation:** Encodes `frames` into a video file.

**Parameters:**
- `output_path`: `Path` — The file path the video is written to.

**Returns:** `Path` — `output_path`.

**Implementation Details:**
- Key calls: `imageio.get_writer`, `str`, `writer.append_data`, `output_path.parent.mkdir`, `len`, `EmptyVideoRecordingError`
- Raises: `EmptyVideoRecordingError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:90 (test_recorded_video_write_round_trips_frame_count_and_shape)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:101 (test_recorded_video_write_raises_on_empty_recording)`

### Class `_FrameCaptureCallback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L87-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L87-L101) | **Bases:** `StateChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Sibling callback owned by a `MujocoVideoRecorder`.

Notifies it every time
`recorder`'s world changes, at whatever pace that happens.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `recorder` | `MujocoVideoRecorder` | `field(kw_only=True)` | The recorder to notify on every state change. |

#### `_FrameCaptureCallback.on_state_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L100-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L100-L101) (2 LOC)

```python
def on_state_change(self, **kwargs)
```

**Explanation:** World state-change callback hook that forwards every `World` state notification directly to `self.recorder._on_world_state_change()` so the recorder can decimate and render offscreen MuJoCo frames.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.recorder._on_world_state_change`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`

### Class `MujocoVideoRecorder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L105-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L105-L374) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 17 test

Records a video of a `semantic_digital_twin.world.World` while it is being
mutated live (e.g. by a running plan), by mirroring it into a headless MuJoCo scene
via `semantic_digital_twin.adapters.multi_sim.MujocoSim`.

Frames are captured on world state changes rather than on a wall-clock timer: whatever
drives the world (a Giskard-ticked plan, or manual stepping via
`advance_simulation`) is not paced to real time, so a wall-clock timer would mostly
just sample whatever state the world had already settled into by the time it fired.
Since the changes are not evenly spaced in real (or simulated) time either, the resulting
`RecordedVideo` timestamps each kept frame by its position in the *encoded video*
instead (see `RecordedVideo.frame_timestamps`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world to record.  Must already contain at least one body with geometry. |
| `frames_per_second` | `int` | `30` | The rate the encoded video plays back at. |
| `capture_every_n_state_changes` | `int` | `1` | Only every Nth world state change is captured as a frame.  Raise this to shorten the video for a world that changes state very often per unit of meaningful motion. |
| `resolution` | `VideoResolution` | `field(default_factory=lambda: VideoResolution(width=640, height=480))` | The pixel resolution of the captured frames. |
| `camera` | `MujocoCamera \| None` | `None` | An existing camera, already attached to `world`, to record from.  If `None`, a fixed overview camera framing the world's bounding box is attached automatically on construction, and this field is replaced with it. |
| `_multi_sim` | `MujocoSim \| None` | `field(init=False, default=None, repr=False)` | The live MuJoCo mirror of `world`, present only while recording. |
| `_frame_capture_callback` | `_FrameCaptureCallback \| None` | `field(init=False, default=None, repr=False)` | Notifies on every world state change, present only while recording. |
| `_state_change_count` | `int` | `field(init=False, default=0, repr=False)` | Number of world state changes observed since `start`. |
| `_frames` | `list[np.ndarray]` | `field(init=False, default_factory=list, repr=False)` | Frames captured since the last `start`. |
| `_renderer` | `mujoco.Renderer \| None` | `field(init=False, default=None, repr=False)` | Renders the frames of the current recording, present only while recording. |
| `_auto_attached_camera` | `MujocoCamera \| None` | `field(init=False, default=None, repr=False)` | The overview camera construction attached to `world`, if `camera` was not given; removed again by `stop` so repeated recordings of the same world don't accumulate same-named cameras. |

#### `MujocoVideoRecorder.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L191-L203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L191-L203) (13 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates that `frames_per_second` and `capture_every_n_state_changes` are strictly positive (raising `InvalidVideoRecordingRateError` otherwise). When no `camera` is provided, it automatically attaches a default overview `MujocoCamera` via `_attach_overview_camera()` and tracks it in `_auto_attached_camera` for cleanup on `stop()`.

**Implementation Details:**
- Mutates state: `self._auto_attached_camera`, `self.camera`
- Key calls: `self._attach_overview_camera`, `InvalidVideoRecordingRateError`
- Raises: `InvalidVideoRecordingRateError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MujocoVideoRecorder.start`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L205-L242`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L205-L242) (38 LOC)

```python
def start(self) -> None
```

**Explanation:** Initializes a headless `MujocoSim` mirror of `self.world` (forcing `MUJOCO_GL=egl` unless `egl`/`osmesa` is already set) with unthrottled synchronization and non-threaded stepping/rendering. It raises `VideoRecordingAlreadyStartedError` if already running, registers `_FrameCaptureCallback` on `self.world`, and immediately captures the initial frame.

**Contract (Docstring):** Builds a headless MuJoCo mirror of `world` and starts capturing a frame on
every subsequent state change.

The mirror's own physics stepping is not run in a background thread: for a world
driven by a plan, MuJoCo only needs to mirror the poses Giskard already computed
(see `_on_world_state_change`, which refreshes the derived kinematics
itself); for a world with nothing else driving it, advance it explicitly with
`advance_simulation`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._frame_capture_callback`, `self._multi_sim`, `self._state_change_count`
- Key calls: `self._on_world_state_change`, `_FrameCaptureCallback`, `self._multi_sim.simulator.start`, `MujocoSim`, `os.environ.get('MUJOCO_GL', '').lower`, `os.environ.get`, `VideoRecordingAlreadyStartedError`
- Raises: `VideoRecordingAlreadyStartedError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (11 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:166 (test_recorder_captures_frames_at_the_configured_resolution)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:185 (test_frame_timestamps_are_positions_on_the_encoded_videos_own_timeline)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:201 (test_captured_frame_count_tracks_frames_kept_so_far)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:230 (test_many_short_advances_still_respect_the_configured_frame_rate)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:252 (test_start_twice_raises)` (+6 more)

#### `MujocoVideoRecorder.stop`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L244-L275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L244-L275) (32 LOC)

```python
def stop(self) -> RecordedVideo
```

**Explanation:** Stops frame capture and tears down the headless MuJoCo mirror, raising `VideoRecordingNotStartedError` if not started. It unregisters the state-change callback, closes the offscreen renderer, stops the simulator, removes any auto-attached overview camera from its recorded body, clears `_frames`, and returns a `RecordedVideo`.

**Contract (Docstring):** Stops capturing frames and tears down the MuJoCo mirror.

**Returns:** `RecordedVideo` — The frames captured since `start`.

**Implementation Details:**
- Mutates state: `self._auto_attached_camera`, `self._frame_capture_callback`, `self._frames`, `self._multi_sim`, `self._renderer`, `self.camera`
- Key calls: `RecordedVideo`, `self._auto_attached_camera.body.simulator_additional_properties.remove`, `self._multi_sim.simulator.stop`, `self._renderer.close`, `self._frame_capture_callback.stop`, `VideoRecordingNotStartedError`
- Raises: `VideoRecordingNotStartedError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (11 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:119 (test_stop_without_start_raises)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:170 (test_recorder_captures_frames_at_the_configured_resolution)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:189 (test_frame_timestamps_are_positions_on_the_encoded_videos_own_timeline)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:210 (test_captured_frame_count_tracks_frames_kept_so_far)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:239 (test_many_short_advances_still_respect_the_configured_frame_rate)` (+6 more)

#### `MujocoVideoRecorder.advance_simulation`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L277-L303`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L277-L303) (27 LOC)

```python
def advance_simulation(self, duration: float) -> None
```

**Explanation:** Synchronously steps the headless MuJoCo mirror forward by `duration` simulated seconds when no external plan is driving `self.world`. It temporarily sets `capture_every_n_state_changes` to `round((1 / fps) / step_size)` so rendering matches `frames_per_second` instead of every millisecond physics step, restoring the original decimation in a `finally` block.

**Contract (Docstring):** Steps the MuJoCo mirror's own physics (gravity, contacts, ...) forward by
`duration` simulated seconds, capturing frames along the way.

Use this when nothing else (e.g. a coraplex plan) is already driving
`world`; it single-steps the mirror synchronously so capturing stays
deterministic regardless of how fast the host machine can step MuJoCo. A physics
step is far finer-grained than a usable video frame (often 1 ms), so
`capture_every_n_state_changes` is temporarily raised to match
`frames_per_second` for the duration of this call - otherwise every single
step would trigger an expensive render.

**Parameters:**
- `duration`: `float` — How many simulated seconds to advance.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.capture_every_n_state_changes`
- Key calls: `range`, `max`, `round`, `self._multi_sim.simulator.step`, `VideoRecordingNotStartedError`
- Raises: `VideoRecordingNotStartedError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:168 (test_recorder_captures_frames_at_the_configured_resolution)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:187 (test_frame_timestamps_are_positions_on_the_encoded_videos_own_timeline)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:206 (test_captured_frame_count_tracks_frames_kept_so_far)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:236 (test_many_short_advances_still_respect_the_configured_frame_rate)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:305 (test_a_recording_renders_all_its_frames_with_one_renderer)` (+1 more)

#### `MujocoVideoRecorder.captured_frame_count`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L306-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L306-L310) (5 LOC)

```python
@property
def captured_frame_count(self) -> int
```

**Explanation:** The number of frames captured (and kept) since `start`.

**Returns:** `int` — Returns `len(self._frames)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:208 (test_captured_frame_count_tracks_frames_kept_so_far)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:207 (test_captured_frame_count_tracks_frames_kept_so_far)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:204 (test_captured_frame_count_tracks_frames_kept_so_far)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:237 (test_many_short_advances_still_respect_the_configured_frame_rate)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:271 (test_recording_the_same_world_twice_does_not_accumulate_cameras)`

#### `MujocoVideoRecorder._on_world_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L312-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L312-L333) (22 LOC)

```python
def _on_world_state_change(self) -> None
```

**Explanation:** Captures a frame if this is the Nth world state change since the last capture
(see `capture_every_n_state_changes`).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._state_change_count`
- Key calls: `mujoco.mj_forward`, `self._renderer_for`, `renderer.update_scene`, `self._frames.append`, `renderer.render`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:101 (_FrameCaptureCallback.on_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:242 (MujocoVideoRecorder.start)`

#### `MujocoVideoRecorder._renderer_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L335-L350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L335-L350) (16 LOC)

```python
def _renderer_for(self, model: mujoco.MjModel) -> mujoco.Renderer
```

**Explanation:** The renderer of `resolution` for `model`, kept across frames and built
anew only when the simulator has recompiled its model.

**Parameters:**
- `model`: `mujoco.MjModel` — The model the next frame is rendered from.

**Returns:** `mujoco.Renderer` — A renderer bound to `model`.

**Implementation Details:**
- Mutates state: `self._renderer`
- Key calls: `mujoco.Renderer`, `self._renderer.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:331 (MujocoVideoRecorder._on_world_state_change)`

#### `MujocoVideoRecorder._attach_overview_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L352-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py#L352-L374) (23 LOC)

```python
def _attach_overview_camera(self) -> MujocoCamera
```

**Explanation:** Computes and attaches a fixed camera framing `world`'s bounding box to its
root body.

**Returns:** `MujocoCamera` — The newly attached camera.

**Implementation Details:**
- Key calls: `self.world.root.add_simulator_property`, `MujocoCamera`, `pose.position.to_np()[:3].tolist`, `pose.position.to_np`, `float`, `pose.quaternion.to_np().tolist`, `pose.quaternion.to_np`, `MujocoCamera.overview_pose`, `np.asarray`, `EmptyWorldVideoRecordingError` (+1 more)
- Raises: `EmptyWorldVideoRecordingError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:202 (MujocoVideoRecorder.__post_init__)`
