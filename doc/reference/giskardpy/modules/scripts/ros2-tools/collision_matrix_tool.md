[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.scripts.ros2-tools.collision_matrix_tool`

- **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py) (982 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 12 classes, 4 top-level functions, 63 total functions/methods (59 active, 0 test-only, 4 unreferenced)

## Overview

Standalone PyQt5 + ROS 2 GUI application (`self_collision_matrix_updater`) for interactively computing, inspecting, editing, and saving a robot's self-collision matrix (SRDF). It parses a URDF into a `semantic_digital_twin.world.World`, publishes collision-only RViz markers via `VizMarkerPublisher`, runs `SelfCollisionMatrixRule` sampling over random joint configurations, and lets operators toggle per-link or pairwise allowed collisions while highlighting selected link pairs in RViz.

## Contents

- **Top-Level Functions:** [`get_readable_color`](#get_readable_color), [`handle_sigint`](#handle_sigint), [`announce_ready`](#announce_ready), [`quit_when_requested`](#quit_when_requested)
- **Classes:** [`DisableCollisionReason`](#class-disablecollisionreason) (0 methods), [`SelfCollisionMatrixInterface`](#class-selfcollisionmatrixinterface) (16 methods), [`ReasonCheckBox`](#class-reasoncheckbox) (5 methods), [`CollisionMatrixTable`](#class-collisionmatrixtable) (11 methods), [`ProgressBarWithText`](#class-progressbarwithtext) (1 methods), [`HorizontalLine`](#class-horizontalline) (1 methods), [`ComputeSelfCollisionMatrixParameterDialog`](#class-computeselfcollisionmatrixparameterdialog) (3 methods), [`ClickableLabel`](#class-clickablelabel) (1 methods), [`DisableBodyItem`](#class-disablebodyitem) (5 methods), [`DisableBodiesDialog`](#class-disablebodiesdialog) (1 methods), [`Application`](#class-application) (15 methods), [`StatusMessage`](#class-statusmessage) (0 methods)

## Top-Level Functions

### `get_readable_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L411-L416`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L411-L416) (6 LOC)

```python
def get_readable_color(red: float, green: float, blue: float) -> tuple[int, int, int]
```

**Explanation:** Computes perceptual relative luminance `(0.299 * red + 0.587 * green + 0.114 * blue) / 255` for an RGB background color and returns black `(0, 0, 0)` when luminance exceeds `0.5` or white `(255, 255, 255)` otherwise. Used in `Application._create_legend_box_layout` to keep legend label text legible against each reason's background color.

**Parameters:**
- `red`: `float`
- `green`: `float`
- `blue`: `float`

**Returns:** `tuple[int, int, int]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:767 (Application._create_legend_box_layout)`

### `handle_sigint`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L931-L946`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L931-L946) (16 LOC)

```python
def handle_sigint(sig, frame)
```

**Explanation:** POSIX `SIGINT` signal handler registered at script startup that sets the module-level `quit_requested = True` flag and requests `QApplication.quit()`. Intentionally avoids calling `background_node.shutdown()` inside the signal handler (which would unsafely join spinner threads mid-Qt-loop), deferring ROS teardown until after `app.exec_()` returns.

**Contract (Docstring):** Handler for the SIGINT signal.

Only records the request and asks the event loop to quit -- background_node.shutdown() joins
the spinner thread and destroys the rclpy node, which is unsafe to run from a signal
handler interrupting Qt's event loop. The single background_node.shutdown() call after
app.exec_() returns handles it instead, whether the loop ended via this signal or a
normal window close.

Qt ignores a quit issued before `exec_()` starts, so the flag is what makes a
signal arriving during start-up take effect: `quit_when_requested` delivers it
on the first tick of the running loop.

**Parameters:**
- `sig`
- `frame`

**Implementation Details:**
- Key calls: `QApplication.quit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:967 (<module>)`

### `announce_ready`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L949-L953`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L949-L953) (5 LOC)

```python
def announce_ready()
```

**Explanation:** Single-shot callback scheduled via `QTimer.singleShot(0, announce_ready)` on the first iteration of the Qt event loop that logs `StatusMessage.READY` so supervising test harnesses or launchers know the GUI is ready to handle `SIGINT` cleanly.

**Contract (Docstring):** Log `StatusMessage.READY`, so whoever launched the tool knows SIGINT now closes it.

**Implementation Details:**
- Key calls: `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:979 (<module>)`

### `quit_when_requested`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L956-L961`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L956-L961) (6 LOC)

```python
def quit_when_requested()
```

**Explanation:** Periodic 100 ms `QTimer` callback that polls the `quit_requested` flag and calls `QApplication.quit()` if `SIGINT` arrived either before `app.exec_()` started or while Qt's C++ event loop was blocking Python signal delivery.

**Contract (Docstring):** Quit the application if SIGINT was received, including before the loop was running.

**Implementation Details:**
- Key calls: `QApplication.quit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:973 (<module>)`

## Classes

### Class `DisableCollisionReason`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L59-L68`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L59-L68) | **Bases:** `Enum` | **Class references:** 19 prod, 0 test

Enum for reasons why two bodies are disabled from colliding.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SelfCollisionMatrixInterface`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L82-L228`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L82-L228) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Interface for managing self-collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | `field(init=False)` | World instance for managing bodies. |
| `_reasons` | `dict[tuple[Body, Body], DisableCollisionReason]` | `field(init=False, default_factory=dict)` | Dictionary for storing reasons for allowing collisions for pairs of bodies. |
| `self_collision_matrix_rule` | `SelfCollisionMatrixRule` | `field(init=False)` | SelfCollisionMatrixRule instance for computing self-collision matrix. |
| `robot` | `AbstractRobot` | `field(init=False)` | MinimalRobot instance for computing self-collision matrix. |

#### `SelfCollisionMatrixInterface.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L106-L109`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L106-L109) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the backing `semantic_digital_twin.world.World` instance inside `SelfCollisionMatrixInterface` upon dataclass construction. Within a `world.modify_world()` context, it seeds the empty world with a root `Body` named `map` so later URDF merges have a world root frame to attach to.

**Implementation Details:**
- Mutates state: `self.world`
- Key calls: `self.world.modify_world`, `self.world.add_body`, `Body`, `PrefixedName`, `World`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SelfCollisionMatrixInterface.load_urdf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L111-L125`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L111-L125) (15 LOC)

```python
def load_urdf(self, *, urdf_path: str)
```

**Explanation:** Parses the URDF file at `urdf_path` using `URDFParser.from_file(...).create_world()`, resets `self_collision_matrix_rule` to a fresh `SelfCollisionMatrixRule`, and replaces the current world contents with a new `map` root linked to the parsed robot via a `FixedConnection`. It then constructs a `MinimalRobot` from the merged world and creates a `VizMarkerPublisher` on `background_node.get_node()` using `ShapeSource.COLLISION_ONLY` so collision geometry is immediately visible in RViz.

**Parameters:**
- `urdf_path`: `str`

**Implementation Details:**
- Mutates state: `self.robot`, `self.self_collision_matrix_rule`
- Key calls: `VizMarkerPublisher`, `background_node.get_node`, `MinimalRobot.from_world`, `self.world.modify_world`, `self.world.clear`, `self.world.add_body`, `Body`, `PrefixedName`, `self.world.merge_world`, `FixedConnection` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:858 (Application._load_urdf_file_button_callback)`

#### `SelfCollisionMatrixInterface.dye_all_bodies_white_transparent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L127-L138`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L127-L138) (12 LOC)

```python
def dye_all_bodies_white_transparent(self)
```

**Explanation:** Resets the visualization colors of all collision shapes across `world.bodies_with_collision` inside a `world.modify_world()` transaction. Links listed in `self_collision_matrix_rule.allowed_collision_bodies` are tinted translucent red (`rgba=(1, 0, 0, 0.25)`) to indicate disabled links, while all other bodies are rendered translucent white (`rgba=(1, 1, 1, 0.5)`) so clicked link pairs stand out when highlighted.

**Implementation Details:**
- Key calls: `self.world.modify_world`, `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:346 (CollisionMatrixTable._table_item_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:628 (DisableBodyItem.checkbox_callback)`

#### `SelfCollisionMatrixInterface.bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L141-L142`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L141-L142) (2 LOC)

```python
@property
def bodies(self) -> list[Body]
```

**Explanation:** Returns every `Body` in `self.world.bodies_with_collision` sorted lexicographically by `body.name.name`. This deterministic ordering drives both the row/column indices of `CollisionMatrixTable` and the link checklist in `DisableBodiesDialog`.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `list`, `sorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:148 (SelfCollisionMatrixInterface.enabled_bodies)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:373 (CollisionMatrixTable.bodies)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:662 (DisableBodiesDialog.__post_init__)`

#### `SelfCollisionMatrixInterface.enabled_bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L145-L150`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L145-L150) (6 LOC)

```python
@property
def enabled_bodies(self) -> list[Body]
```

**Explanation:** Filters `self.bodies` to return only those links that are not currently excluded in `self.self_collision_matrix_rule.allowed_collision_bodies`. The UI table uses this list to hide rows and columns for globally disabled bodies while keeping index alignment intact.

**Returns:** `list[Body]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:377 (CollisionMatrixTable.enabled_bodies)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:671 (DisableBodiesDialog.__post_init__)`

#### `SelfCollisionMatrixInterface.sort_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L152-L156`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L152-L156) (5 LOC)

```python
def sort_bodies(self, *, body_a: Body, body_b: Body) -> tuple[Body, Body]
```

**Explanation:** Normalizes an unordered link pair `(body_a, body_b)` into a canonical pair order by constructing a validated `CollisionCheck` via `CollisionCheck.create_and_validate(body_a, body_b)` and returning `(collision_check.body_a, collision_check.body_b)`. If `body_a == body_b`, it short-circuits and returns the pair directly without invoking `CollisionCheck` validation.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `tuple[Body, Body]`

**Implementation Details:**
- Key calls: `CollisionCheck.create_and_validate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:161 (SelfCollisionMatrixInterface.get_reason_for_pair)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:167 (SelfCollisionMatrixInterface.set_reason_for_pair)`

#### `SelfCollisionMatrixInterface.get_reason_for_pair`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L158-L162`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L158-L162) (5 LOC)

```python
def get_reason_for_pair(self, *, body_a: Body, body_b: Body) -> DisableCollisionReason | None
```

**Explanation:** Canonicalizes `(body_a, body_b)` via `sort_bodies` and looks up the stored `DisableCollisionReason` in `self._reasons`. Returns `None` if collisions are currently enabled (not disabled) for that link pair.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Returns:** `DisableCollisionReason | None`

**Implementation Details:**
- Key calls: `self._reasons.get`, `self.sort_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:260 (ReasonCheckBox.sync_reason)`

#### `SelfCollisionMatrixInterface.set_reason_for_pair`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L164-L168`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L164-L168) (5 LOC)

```python
def set_reason_for_pair(self, *, body_a: Body, body_b: Body, reason: DisableCollisionReason | None)
```

**Explanation:** Canonicalizes `(body_a, body_b)` via `sort_bodies` and stores `reason` (a `DisableCollisionReason` or `None`) in `self._reasons`. Used by both automated SRDF computation/loading and interactive table checkbox toggles to keep pairwise disable states consistent regardless of link order.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`
- `reason`: `DisableCollisionReason | None`

**Implementation Details:**
- Key calls: `self.sort_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:178 (SelfCollisionMatrixInterface.compute_self_collision_matrix)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:189 (SelfCollisionMatrixInterface.load_srdf)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:223 (SelfCollisionMatrixInterface.add_pair)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:228 (SelfCollisionMatrixInterface.remove_pair)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:325 (CollisionMatrixTable.update_reason)`

#### `SelfCollisionMatrixInterface.compute_self_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L170-L182`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L170-L182) (13 LOC)

```python
def compute_self_collision_matrix(self, *, progress_bar: Callable[[int, str], None], **kwargs: dict)
```

**Explanation:** Invokes `self.self_collision_matrix_rule.compute_self_collision_matrix` on `self.robot`, forwarding the `progress_bar` callback and all sampling threshold `kwargs` collected from `ComputeSelfCollisionMatrixParameterDialog`. Afterward it clears `self._reasons` and repopulates every computed `allowed_collision_pairs` entry with `DisableCollisionReason.Unknown` so the UI reflects all newly disabled pairs.

**Parameters:**
- `progress_bar`: `Callable[[int, str], None]`
- `**kwargs`: `dict`

**Implementation Details:**
- Mutates state: `self._reasons`
- Key calls: `self.set_reason_for_pair`, `self.self_collision_matrix_rule.compute_self_collision_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:796 (Application._compute_srdf_button_callback)`

#### `SelfCollisionMatrixInterface.load_srdf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L184-L193`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L184-L193) (10 LOC)

```python
def load_srdf(self, *, srdf_path: str)
```

**Explanation:** Replaces `self.self_collision_matrix_rule` by parsing an existing collision SRDF file via `SelfCollisionMatrixRule.from_collision_srdf(srdf_path, self.world)`. It then records each parsed pair in `self._reasons` under `DisableCollisionReason.Unknown` so `CollisionMatrixTable.synchronize` checks the corresponding cells.

**Parameters:**
- `srdf_path`: `str`

**Implementation Details:**
- Mutates state: `self.self_collision_matrix_rule`
- Key calls: `self.set_reason_for_pair`, `SelfCollisionMatrixRule.from_collision_srdf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:830 (Application._load_srdf_button_callback)`

#### `SelfCollisionMatrixInterface.safe_srdf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L195-L199`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L195-L199) (5 LOC)

```python
def safe_srdf(self, *, file_path: str)
```

**Explanation:** Synchronizes the UI's `_reasons` map back into `self_collision_matrix_rule.allowed_collision_pairs` via `_sync_reasons_to_collision_pairs`, then writes the self-collision matrix to `file_path` by calling `self_collision_matrix_rule.save_self_collision_matrix(self.robot.name.name, file_path)`. Triggered when the user confirms the SRDF save dialog.

**Parameters:**
- `file_path`: `str`

**Implementation Details:**
- Key calls: `self.self_collision_matrix_rule.save_self_collision_matrix`, `self._sync_reasons_to_collision_pairs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:904 (Application._save_srdf_button_callback)`

#### `SelfCollisionMatrixInterface._sync_reasons_to_collision_pairs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L201-L212`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L201-L212) (12 LOC)

```python
def _sync_reasons_to_collision_pairs(self)
```

**Explanation:** Synchronizes the _reasons dictionary back into allowed_collision_pairs.
This ensures UI changes are persisted when saving the SRDF.

**Implementation Details:**
- Key calls: `self._reasons.items`, `CollisionCheck.create_and_validate`, `self.self_collision_matrix_rule.allowed_collision_pairs.add`, `self.self_collision_matrix_rule.allowed_collision_pairs.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:196 (SelfCollisionMatrixInterface.safe_srdf)`

#### `SelfCollisionMatrixInterface.add_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L214-L215`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L214-L215) (2 LOC)

```python
def add_body(self, *, body: Body)
```

**Explanation:** Re-enables collision checking for `body` by discarding it from `self.self_collision_matrix_rule.allowed_collision_bodies`. Invoked by `DisableBodyItem.checkbox_callback` when the user unchecks a body in `DisableBodiesDialog`.

**Parameters:**
- `body`: `Body`

**Implementation Details:**
- Key calls: `self.self_collision_matrix_rule.allowed_collision_bodies.discard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:627 (DisableBodyItem.checkbox_callback)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:582 (TestRealWorldUpdatesDuringAMotion.test_a_model_modification_terminates_the_motion_before_it_is_applied)`

#### `SelfCollisionMatrixInterface.remove_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L217-L218`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L217-L218) (2 LOC)

```python
def remove_body(self, *, body: Body)
```

**Explanation:** Globally disables collision checking for `body` by adding it to `self.self_collision_matrix_rule.allowed_collision_bodies`. Invoked by `DisableBodyItem.checkbox_callback` when the user checks a body in `DisableBodiesDialog`, causing its row and column to be hidden in the table and its geometry tinted red in RViz.

**Parameters:**
- `body`: `Body`

**Implementation Details:**
- Key calls: `self.self_collision_matrix_rule.allowed_collision_bodies.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:625 (DisableBodyItem.checkbox_callback)`

#### `SelfCollisionMatrixInterface.add_pair`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L220-L223`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L220-L223) (4 LOC)

```python
def add_pair(self, *, body_a: Body, body_b: Body, reason: DisableCollisionReason)
```

**Explanation:** Validates `(body_a, body_b)` into a `CollisionCheck`, adds it to `self.self_collision_matrix_rule.allowed_collision_pairs`, and stores `reason` via `set_reason_for_pair`. Programmatically disables collision checking for a specific body pair.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`
- `reason`: `DisableCollisionReason`

**Implementation Details:**
- Key calls: `self.set_reason_for_pair`, `self.self_collision_matrix_rule.allowed_collision_pairs.add`, `CollisionCheck.create_and_validate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SelfCollisionMatrixInterface.remove_pair`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L225-L228`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L225-L228) (4 LOC)

```python
def remove_pair(self, *, body_a: Body, body_b: Body)
```

**Explanation:** Validates `(body_a, body_b)` into a `CollisionCheck`, removes it from `self.self_collision_matrix_rule.allowed_collision_pairs`, and resets its stored reason to `None` via `set_reason_for_pair`. Called by `CollisionMatrixTable.update_reason` whenever a cell checkbox is unchecked.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`

**Implementation Details:**
- Key calls: `self.set_reason_for_pair`, `self.self_collision_matrix_rule.allowed_collision_pairs.discard`, `CollisionCheck.create_and_validate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:322 (CollisionMatrixTable.update_reason)`

### Class `ReasonCheckBox`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L232-L291`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L232-L291) | **Bases:** `QCheckBox` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A checkbox for the cells of Table.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `row` | `int` | *(required)* |  |
| `column` | `int` | *(required)* |  |
| `table` | `CollisionMatrixTable` | *(required)* | Backreference to the Table instance. |
| `self_collision_matrix_interface` | `SelfCollisionMatrixInterface` | *(required)* | Reference to a SelfCollisionMatrixInterface instance which is shares by other ui components. |

#### `ReasonCheckBox.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L248-L249`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L248-L249) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Calls `QCheckBox.__init__` to finish Qt widget initialization after dataclass fields (`row`, `column`, `table`, `self_collision_matrix_interface`) have been assigned. Defers signal wiring to `connect_callback` so initial `sync_reason` calls do not fire change events.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ReasonCheckBox.connect_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L251-L252`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L251-L252) (2 LOC)

```python
def connect_callback(self)
```

**Explanation:** Connects the Qt `stateChanged` signal of the `ReasonCheckBox` to `self.checkbox_callback`. Called by `CollisionMatrixTable.add_table_item` immediately after initializing the checkbox state so user toggles update the matrix.

**Implementation Details:**
- Key calls: `self.stateChanged.connect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:358 (CollisionMatrixTable.add_table_item)`

#### `ReasonCheckBox.sync_reason`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L254-L264`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L254-L264) (11 LOC)

```python
def sync_reason(self)
```

**Explanation:** Synchronizes the checkbox with the reason for the pair.

**Implementation Details:**
- Key calls: `self.setStyleSheet`, `self.setChecked`, `self.self_collision_matrix_interface.get_reason_for_pair`, `self.table.table_id_to_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:357 (CollisionMatrixTable.add_table_item)`

#### `ReasonCheckBox.checkbox_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L267-L276`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L267-L276) (10 LOC)

```python
@called_positionally
def checkbox_callback(self, state, update_range: bool=True)
```

**Explanation:** Handles Qt `stateChanged` events for a matrix cell checkbox; when `update_range` is `True`, it propagates `state` to all other off-diagonal cells currently selected in `self.table`. It then resolves `(body_a, body_b)` from `(self.row, self.column)`, maps `Qt.Checked` to `DisableCollisionReason.Unknown` (or `None` when unchecked), and delegates to `self.table.update_reason`.

**Parameters:**
- `state`
- `update_range`: `bool` = `True`

**Implementation Details:**
- Key calls: `self.table.update_reason`, `self.table.table_id_to_body`, `self.update_range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:252 (ReasonCheckBox.connect_callback)`

#### `ReasonCheckBox.update_range`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L278-L291`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L278-L291) (14 LOC)

```python
def update_range(self, *, state: Qt.CheckState)
```

**Explanation:** Update all selected checkboxes in the table to the values of this checkbox.

**Parameters:**
- `state`: `Qt.CheckState` — New state of this checkbox

**Implementation Details:**
- Key calls: `self.table.selectedRanges`, `range`, `range_.topRow`, `range_.bottomRow`, `range_.leftColumn`, `range_.rightColumn`, `self.table.get_cell`, `item.checkbox_callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:269 (ReasonCheckBox.checkbox_callback)`

### Class `CollisionMatrixTable`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L295-L408`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L295-L408) | **Bases:** `QTableWidget` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Table for displaying and editing self-collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `self_collision_matrix_interface` | `SelfCollisionMatrixInterface` | *(required)* | Reference to a SelfCollisionMatrixInterface instance which is shares by other ui components. |

#### `CollisionMatrixTable.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L305-L307`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L305-L307) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the underlying `QTableWidget` and connects its `cellClicked` signal to `self._table_item_callback`. This ensures clicking any cell highlights the corresponding pair of links in RViz.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.cellClicked.connect`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionMatrixTable.get_cell`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L309-L310`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L309-L310) (2 LOC)

```python
def get_cell(self, *, row, column)
```

**Explanation:** Retrieves the `ReasonCheckBox` embedded inside the container widget at `(row, column)` by accessing `self.cellWidget(row, column).layout().itemAt(0).widget()`. Used during symmetric updates in `update_reason` and multi-cell updates in `ReasonCheckBox.update_range`.

**Parameters:**
- `row`
- `column`

**Implementation Details:**
- Key calls: `self.cellWidget(row, column).layout().itemAt(0).widget`, `self.cellWidget(row, column).layout().itemAt`, `self.cellWidget(row, column).layout`, `self.cellWidget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:289 (ReasonCheckBox.update_range)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:330 (CollisionMatrixTable.update_reason)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:331 (CollisionMatrixTable.update_reason)`

#### `CollisionMatrixTable.table_id_to_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L312-L313`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L312-L313) (2 LOC)

```python
def table_id_to_body(self, *, index: int) -> Body
```

**Explanation:** Maps a zero-based table row or column `index` to its corresponding `Body` object by indexing into `self.bodies`. Used throughout cell widgets and click handlers to convert grid coordinates into world entities.

**Parameters:**
- `index`: `int`

**Returns:** `Body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:258 (ReasonCheckBox.sync_reason)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:259 (ReasonCheckBox.sync_reason)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:270 (ReasonCheckBox.checkbox_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:271 (ReasonCheckBox.checkbox_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:335 (CollisionMatrixTable._table_item_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:336 (CollisionMatrixTable._table_item_callback)`

#### `CollisionMatrixTable.body_to_table_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L315-L316`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L315-L316) (2 LOC)

```python
def body_to_table_id(self, *, body: Body) -> int
```

**Explanation:** Finds the zero-based table row/column index for a given `Body` via `self.bodies.index(body)`. Used by `update_reason` to locate both `(row, column)` and its symmetric transpose `(column, row)` cell.

**Parameters:**
- `body`: `Body`

**Returns:** `int`

**Implementation Details:**
- Key calls: `self.bodies.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:328 (CollisionMatrixTable.update_reason)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:329 (CollisionMatrixTable.update_reason)`

#### `CollisionMatrixTable.update_reason`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L318-L331`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L318-L331) (14 LOC)

```python
def update_reason(self, *, body_a: Body, body_b: Body, new_reason: DisableCollisionReason | None)
```

**Explanation:** Updates the backing `SelfCollisionMatrixInterface` for `(body_a, body_b)`: removes the pair if `new_reason` is `None`, records `new_reason` via `set_reason_for_pair`, and calls `sync_reason()` on both `(row, column)` and `(column, row)` cells so the symmetric matrix stays visually synchronized.

**Parameters:**
- `body_a`: `Body`
- `body_b`: `Body`
- `new_reason`: `DisableCollisionReason | None`

**Implementation Details:**
- Key calls: `self.get_cell(row=column, column=row).sync_reason`, `self.get_cell`, `self.get_cell(row=row, column=column).sync_reason`, `self.body_to_table_id`, `self.self_collision_matrix_interface.set_reason_for_pair`, `self.self_collision_matrix_interface.remove_pair`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:276 (ReasonCheckBox.checkbox_callback)`

#### `CollisionMatrixTable._table_item_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L334-L348`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L334-L348) (15 LOC)

```python
@called_positionally
def _table_item_callback(self, row, column)
```

**Explanation:** Slot triggered on `cellClicked(row, column)` that resolves `body_a` and `body_b`, resets all collision bodies to translucent white/red via `dye_all_bodies_white_transparent()`, and dyes both clicked bodies' collision shapes opaque brown (`reason_color_map[DisableCollisionReason.Unknown]`) inside `world.modify_world()` so the operator can inspect that exact link pair in RViz.

**Parameters:**
- `row`
- `column`

**Implementation Details:**
- Key calls: `self.self_collision_matrix_interface.world.modify_world`, `self.self_collision_matrix_interface.dye_all_bodies_white_transparent`, `body_a.collision.dye_shapes`, `body_b.collision.dye_shapes`, `Color.from_rgba`, `self.table_id_to_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:307 (CollisionMatrixTable.__post_init__)`

#### `CollisionMatrixTable.add_table_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L350-L369`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L350-L369) (20 LOC)

```python
def add_table_item(self, *, row, column)
```

**Explanation:** Creates a `ReasonCheckBox` for cell `(row, column)`, synchronizes its initial checked state and color, connects its callback, and disables it if `row == column` (self-pair diagonal). Wraps the checkbox in a centered zero-margin `QVBoxLayout` container widget and installs it via `self.setCellWidget(row, column, widget)`.

**Parameters:**
- `row`
- `column`

**Implementation Details:**
- Key calls: `self.setCellWidget`, `widget.setLayout`, `layout.setSpacing`, `layout.setContentsMargins`, `layout.setAlignment`, `layout.addWidget`, `QVBoxLayout`, `QWidget`, `checkbox.setDisabled`, `checkbox.connect_callback` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:395 (CollisionMatrixTable.synchronize)`

#### `CollisionMatrixTable.bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L372-L373`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L372-L373) (2 LOC)

```python
@property
def bodies(self) -> list[Body]
```

**Explanation:** Property forwarding to `self.self_collision_matrix_interface.bodies`, returning the sorted list of all bodies with collision geometry in the loaded robot world.

**Returns:** `list[Body]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:313 (CollisionMatrixTable.table_id_to_body)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:316 (CollisionMatrixTable.body_to_table_id)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:381 (CollisionMatrixTable.body_names)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:386 (CollisionMatrixTable.synchronize)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:387 (CollisionMatrixTable.synchronize)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:394 (CollisionMatrixTable.synchronize)` (+1 more)

#### `CollisionMatrixTable.enabled_bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L376-L377`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L376-L377) (2 LOC)

```python
@property
def enabled_bodies(self) -> list[Body]
```

**Explanation:** Property forwarding to `self.self_collision_matrix_interface.enabled_bodies`, returning only bodies not globally excluded from collision checking.

**Returns:** `list[Body]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:396 (CollisionMatrixTable.synchronize)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:392 (CollisionMatrixTable.synchronize)`

#### `CollisionMatrixTable.body_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L380-L381`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L380-L381) (2 LOC)

```python
@property
def body_names(self) -> list[str]
```

**Explanation:** Property extracting `[body.name.name for body in self.bodies]` to label both the horizontal and vertical headers of the collision matrix table.

**Returns:** `list[str]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:388 (CollisionMatrixTable.synchronize)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:389 (CollisionMatrixTable.synchronize)`

#### `CollisionMatrixTable.synchronize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L383-L408`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L383-L408) (26 LOC)

```python
def synchronize(self)
```

**Explanation:** Rebuilds the entire `N x N` table widget from the current `SelfCollisionMatrixInterface` state: notifies the world of state changes, clears existing cells, resizes rows/columns to `len(self.bodies)`, sets headers, populates every cell with `add_table_item`, hides rows/columns for bodies outside `enabled_bodies`, and adjusts column 0 width to fit item size hints.

**Implementation Details:**
- Key calls: `self.setColumnWidth`, `max`, `range`, `self.item`, `widths.append`, `item.sizeHint().width`, `item.sizeHint`, `self.rowCount`, `enumerate`, `self.hideRow` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:800 (Application._compute_srdf_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:810 (Application._disable_bodies_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:831 (Application._load_srdf_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:867 (Application._load_urdf_file_button_callback)`

### Class `ProgressBarWithText`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L419-L426`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L419-L426) | **Bases:** `QProgressBar` | **Class references:** 2 prod, 0 test

#### `ProgressBarWithText.set_progress`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L421-L426`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L421-L426) (6 LOC)

```python
@called_positionally
def set_progress(self, value: int, text: str | None=None)
```

**Explanation:** Clamps `value` to `[0, 100]`, updates the `QProgressBar` value, optionally sets the display format string to `f"{text}: %p%"`, and calls `self.parent().repaint()` to force an immediate UI refresh during synchronous URDF loading and collision sampling.

**Parameters:**
- `value`: `int`
- `text`: `str | None` = `None`

**Implementation Details:**
- Key calls: `self.parent().repaint`, `self.parent`, `self.setFormat`, `self.setValue`, `int`, `min`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (11 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:729 (Application.init_ui_components)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:752 (Application._create_urdf_box_layout)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:803 (Application._compute_srdf_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:801 (Application._compute_srdf_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:832 (Application._load_srdf_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:869 (Application._load_urdf_file_button_callback)` (+5 more)

### Class `HorizontalLine`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L429-L433`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L429-L433) | **Bases:** `QFrame` | **Class references:** 3 prod, 0 test

#### `HorizontalLine.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L430-L433`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L430-L433) (4 LOC)

```python
def __init__(self)
```

**Explanation:** Initializes a `QFrame` styled as a sunken horizontal separator (`QFrame.HLine` and `QFrame.Sunken`). Used to visually partition phases inside `ComputeSelfCollisionMatrixParameterDialog`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.setFrameShadow`, `self.setFrameShape`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:249 (ReasonCheckBox.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:306 (CollisionMatrixTable.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:442 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:607 (DisableBodyItem.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:649 (DisableBodiesDialog.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:695 (Application.__post_init__)`

### Class `ComputeSelfCollisionMatrixParameterDialog`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L436-L578`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L436-L578) | **Bases:** `QDialog` | **Class references:** 1 prod, 0 test

Dialog for setting parameters for computing the self collision matrix.

#### `ComputeSelfCollisionMatrixParameterDialog.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L441-L546`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L441-L546) (106 LOC)

```python
def __init__(self, parent=None)
```

**Explanation:** Constructs the modal parameter dialog for configuring the three-phase self-collision matrix computation: Phase 1 default-state contact threshold (`distance_threshold_zero`), Phase 2 always-in-collision sampling (`number_of_tries_always`, `distance_threshold_always`, `almost_percentage`), and Phase 3 never-in-collision sampling (`number_of_tries_never`, `distance_threshold_never_min`, `distance_threshold_never_max`, `distance_threshold_never_zero`, `distance_threshold_never_range`), followed by OK/Cancel dialog buttons.

**Parameters:**
- `parent` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.buttonBox`, `self.layout`, `self.parameters`
- Key calls: `self.layout.addWidget`, `self.buttonBox.rejected.connect`, `self.buttonBox.accepted.connect`, `QDialogButtonBox`, `self.layout.addLayout`, `self.make_parameter_entry`, `QLabel`, `HorizontalLine`, `QVBoxLayout`, `self.setWindowTitle` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:249 (ReasonCheckBox.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:306 (CollisionMatrixTable.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:431 (HorizontalLine.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:607 (DisableBodyItem.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:649 (DisableBodiesDialog.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:695 (Application.__post_init__)`

#### `ComputeSelfCollisionMatrixParameterDialog.make_parameter_entry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L548-L571`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L548-L571) (24 LOC)

```python
def make_parameter_entry(self, *, text: str, default: float, parameter_name: str, int_: bool=False, unit: str='m') -> QVBoxLayout
```

**Explanation:** Creates a labeled horizontal input row (`text`, `QLineEdit` initialized with `default`, and `unit` label), attaches either `QIntValidator` or `QDoubleValidator` based on `int_`, registers the line edit in `self.parameters[parameter_name]`, and returns the wrapping `QVBoxLayout`.

**Parameters:**
- `text`: `str`
- `default`: `float`
- `parameter_name`: `str`
- `int_`: `bool` = `False`
- `unit`: `str` = `'m'`

**Returns:** `QVBoxLayout`

**Implementation Details:**
- Key calls: `outer_box.addLayout`, `QVBoxLayout`, `edit.setValidator`, `QIntValidator`, `QDoubleValidator`, `edit.setText`, `str`, `inner_box.addWidget`, `QLabel`, `QLineEdit` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:462 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:473 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:482 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:489 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:501 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:510 (ComputeSelfCollisionMatrixParameterDialog.__init__)` (+3 more)

#### `ComputeSelfCollisionMatrixParameterDialog.get_parameter_map`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L573-L578`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L573-L578) (6 LOC)

```python
def get_parameter_map(self) -> dict[str, float]
```

**Explanation:** Parses the text of every `QLineEdit` stored in `self.parameters` into a `float` and returns a `{parameter_name: value}` dictionary. Passed as keyword arguments to `SelfCollisionMatrixInterface.compute_self_collision_matrix` after the dialog is accepted.

**Returns:** `dict[str, float]`

**Implementation Details:**
- Key calls: `float`, `edit.text`, `self.parameters.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:795 (Application._compute_srdf_button_callback)`

### Class `ClickableLabel`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L581-L587`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L581-L587) | **Bases:** `QLabel` | **Class references:** 1 prod, 0 test

A label that triggers the click of its parent checkbox.

#### `ClickableLabel.mousePressEvent`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L586-L587`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L586-L587) (2 LOC)

```python
def mousePressEvent(self, event)
```

**Explanation:** Overrides `QLabel.mousePressEvent` so clicking the body-name label forwards a `.click()` event to `self.parent().checkbox`, allowing users to toggle items in `DisableBodiesDialog` by clicking either the box or its text.

**Parameters:**
- `event`

**Implementation Details:**
- Key calls: `self.parent().checkbox.click`, `self.parent`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DisableBodyItem`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L591-L634`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L591-L634) | **Bases:** `QWidget` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

One item in DisableBodiesDialog.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body represented by this item. |
| `self_collision_matrix_interface` | `SelfCollisionMatrixInterface` | *(required)* | Reference to a SelfCollisionMatrixInterface instance which is shares by other ui components. |
| `parent` | `QWidget \| None` | `None` |  |

#### `DisableBodyItem.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L606-L616`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L606-L616) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the `QWidget` row for a single robot link inside `DisableBodiesDialog`, creating a `QCheckBox` connected to `checkbox_callback` alongside a `ClickableLabel` displaying `self.text` inside a left-aligned `QHBoxLayout`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.checkbox`, `self.label`
- Key calls: `self.setLayout`, `layout.addStretch`, `layout.addWidget`, `QHBoxLayout`, `ClickableLabel`, `self.checkbox.stateChanged.connect`, `QCheckBox`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DisableBodyItem.text`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L619-L620`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L619-L620) (2 LOC)

```python
@property
def text(self) -> str
```

**Explanation:** Property returning the link's short name (`self.body.name.name`) for display in the row's `ClickableLabel`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:610 (DisableBodyItem.__post_init__)`

#### `DisableBodyItem.checkbox_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L623-L628`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L623-L628) (6 LOC)

```python
@called_positionally
def checkbox_callback(self, state)
```

**Explanation:** Slot invoked when the link's disable checkbox changes state: calls `remove_body` (disabling collision checking) when `state == Qt.Checked` or `add_body` (re-enabling it) when unchecked, then refreshes RViz collision colors via `dye_all_bodies_white_transparent()`.

**Parameters:**
- `state`

**Implementation Details:**
- Key calls: `self.self_collision_matrix_interface.dye_all_bodies_white_transparent`, `self.self_collision_matrix_interface.remove_body`, `self.self_collision_matrix_interface.add_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:609 (DisableBodyItem.__post_init__)`

#### `DisableBodyItem.set_checked`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L630-L631`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L630-L631) (2 LOC)

```python
def set_checked(self, *, new_state: bool)
```

**Explanation:** Programmatically updates the underlying `QCheckBox` checked state to `new_state`. Used by `DisableBodiesDialog.__post_init__` to initialize each row according to whether the body is currently disabled.

**Parameters:**
- `new_state`: `bool`

**Implementation Details:**
- Key calls: `self.checkbox.setChecked`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:669 (DisableBodiesDialog.__post_init__)`

#### `DisableBodyItem.is_checked`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L633-L634`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L633-L634) (2 LOC)

```python
def is_checked(self)
```

**Explanation:** Returns the current boolean checked state of `self.checkbox` (`True` if the link is marked disabled).

**Implementation Details:**
- Key calls: `self.checkbox.isChecked`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DisableBodiesDialog`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L638-L676`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L638-L676) | **Bases:** `QDialog` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Dialog for disabling bodies in the self collision matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `self_collision_matrix_interface` | `SelfCollisionMatrixInterface` | *(required)* | Reference to a SelfCollisionMatrixInterface instance which is shares by other ui components. |

#### `DisableBodiesDialog.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L648-L676`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L648-L676) (29 LOC)

```python
def __post_init__(self)
```

**Explanation:** Constructs the scrollable `QDialog` listing a `DisableBodyItem` checkbox for every body in `self_collision_matrix_interface.bodies`, pre-checking bodies absent from `enabled_bodies`, and attaching an OK button to close the dialog.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.buttonBox`, `self.checkbox_widgets`, `self.layout`, `self.scrollArea`, `self.scrollAreaWidgetContents`, `self.scrollLayout`
- Key calls: `self.layout.addWidget`, `self.buttonBox.accepted.connect`, `QDialogButtonBox`, `DisableBodyItem`, `self.checkbox_widgets.append`, `self.scrollLayout.addWidget`, `checkbox_widget.set_checked`, `QVBoxLayout`, `self.scrollArea.setWidget`, `QWidget` (+5 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Application`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L680-L911`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L680-L911) | **Bases:** `QMainWindow` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The main application for the collision matrix tool.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `self_collision_matrix_interface` | `SelfCollisionMatrixInterface` | `field(init=False)` | Reference to a SelfCollisionMatrixInterface instance which is shares by other ui components. |
| `timer` | `QTimer` | `field(init=False, default_factory=QTimer)` | Timer used to update the ui periodically. |

#### `Application.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L694-L699`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L694-L699) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the `QMainWindow`, instantiates the shared `SelfCollisionMatrixInterface`, starts a 1-second `QTimer` connected to a no-op callback, and calls `init_ui_components()` to build the main window layout.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.self_collision_matrix_interface`
- Key calls: `self.init_ui_components`, `self.timer.timeout.connect`, `self.timer.start`, `SelfCollisionMatrixInterface`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Application.init_ui_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L701-L729`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L701-L729) (29 LOC)

```python
def init_ui_components(self)
```

**Explanation:** Configures the main window title (`Self Collision Matrix Tool`) and minimum size (`800x600`), instantiates `ProgressBarWithText` and `CollisionMatrixTable`, and stacks the URDF loader bar, horizontal divider, SRDF action buttons, progress bar, color legend, and matrix table inside the central `QWidget`.

**Contract (Docstring):** Initialize all ui components.

**Implementation Details:**
- Mutates state: `self.horizontalLine`, `self.progress`, `self.table`
- Key calls: `self.progress.set_progress`, `self.setCentralWidget`, `widget.setLayout`, `QWidget`, `layout.addWidget`, `layout.addLayout`, `self._create_legend_box_layout`, `self._create_srdf_box_layout`, `self.horizontalLine.setFrameShadow`, `self.horizontalLine.setFrameShape` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:699 (Application.__post_init__)`

#### `Application._create_srdf_box_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L731-L746`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L731-L746) (16 LOC)

```python
def _create_srdf_box_layout(self) -> QHBoxLayout
```

**Explanation:** Creates the horizontal button bar containing `Compute self collision matrix`, `Disable links`, `Load from srdf`, and `Save as srdf`, connects each button to its respective slot, and initially disables all four buttons via `disable_srdf_buttons()` until a URDF is loaded.

**Returns:** `QHBoxLayout`

**Implementation Details:**
- Mutates state: `self.compute_srdf_button`, `self.disable_bodies_button`, `self.load_srdf_button`, `self.save_srdf_button`
- Key calls: `self.disable_srdf_buttons`, `srdf_bottoms.addWidget`, `QHBoxLayout`, `self.save_srdf_button.clicked.connect`, `QPushButton`, `self.disable_bodies_button.clicked.connect`, `self.compute_srdf_button.clicked.connect`, `self.load_srdf_button.clicked.connect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:720 (Application.init_ui_components)`

#### `Application._create_urdf_box_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L748-L756`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L748-L756) (9 LOC)

```python
def _create_urdf_box_layout(self) -> QHBoxLayout
```

**Explanation:** Creates the top horizontal bar with the `Load urdf from file` button (wired to `_load_urdf_file_button_callback`) and a dedicated `ProgressBarWithText` initialized to `No urdf loaded`.

**Returns:** `QHBoxLayout`

**Implementation Details:**
- Mutates state: `self.load_urdf_file_button`, `self.urdf_progress`
- Key calls: `urdf_section.addWidget`, `QHBoxLayout`, `self.urdf_progress.set_progress`, `ProgressBarWithText`, `self.load_urdf_file_button.clicked.connect`, `QPushButton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:715 (Application.init_ui_components)`

#### `Application._create_legend_box_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L758-L790`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L758-L790) (33 LOC)

```python
def _create_legend_box_layout(self) -> QHBoxLayout
```

**Explanation:** Builds the color-keyed legend bar iterating over `reason_color_map`, setting each `QLabel`'s background color and contrasting text color (via `get_readable_color`) and attaching explanatory tooltips describing each `DisableCollisionReason` variant as well as enabled collision checks.

**Returns:** `QHBoxLayout`

**Implementation Details:**
- Key calls: `reason_color_map.items`, `QLabel`, `label.setStyleSheet`, `get_readable_color`, `label.setToolTip`, `legend.addWidget`, `QHBoxLayout`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:722 (Application.init_ui_components)`

#### `Application._compute_srdf_button_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L792-L803`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L792-L803) (12 LOC)

```python
def _compute_srdf_button_callback(self)
```

**Explanation:** Opens `ComputeSelfCollisionMatrixParameterDialog`; if accepted, retrieves the threshold map, executes `self_collision_matrix_interface.compute_self_collision_matrix` while streaming progress to `self.progress.set_progress`, synchronizes the table, and reports completion (or cancellation if dismissed).

**Implementation Details:**
- Key calls: `dialog.exec_`, `dialog.get_parameter_map`, `self.self_collision_matrix_interface.compute_self_collision_matrix`, `self.table.synchronize`, `self.progress.set_progress`, `ComputeSelfCollisionMatrixParameterDialog`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:735 (Application._create_srdf_box_layout)`

#### `Application._disable_bodies_button_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L805-L810`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L805-L810) (6 LOC)

```python
def _disable_bodies_button_callback(self)
```

**Explanation:** Opens the modal `DisableBodiesDialog` backed by `self_collision_matrix_interface`, and after the dialog closes calls `self.table.synchronize()` so disabled links' rows and columns are hidden or restored.

**Implementation Details:**
- Key calls: `self.table.synchronize`, `dialog.exec_`, `DisableBodiesDialog`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:737 (Application._create_srdf_box_layout)`

#### `Application.disable_srdf_buttons`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L812-L813`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L812-L813) (2 LOC)

```python
def disable_srdf_buttons(self)
```

**Explanation:** Convenience wrapper calling `_disable_srdf_buttons(active=True)` to disable the SRDF compute, disable-links, load, and save buttons before a URDF has been loaded.

**Implementation Details:**
- Key calls: `self._disable_srdf_buttons`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:745 (Application._create_srdf_box_layout)`

#### `Application.enable_srdf_buttons`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L815-L816`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L815-L816) (2 LOC)

```python
def enable_srdf_buttons(self)
```

**Explanation:** Convenience wrapper calling `_disable_srdf_buttons(active=False)` to unlock the SRDF workflow buttons once a robot URDF is loaded into the world.

**Implementation Details:**
- Key calls: `self._disable_srdf_buttons`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:868 (Application._load_urdf_file_button_callback)`

#### `Application._disable_srdf_buttons`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L818-L822`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L818-L822) (5 LOC)

```python
def _disable_srdf_buttons(self, *, active: bool)
```

**Explanation:** Sets the disabled flag of `save_srdf_button`, `load_srdf_button`, `disable_bodies_button`, and `compute_srdf_button` to `active` in a single place.

**Parameters:**
- `active`: `bool`

**Implementation Details:**
- Key calls: `self.compute_srdf_button.setDisabled`, `self.disable_bodies_button.setDisabled`, `self.load_srdf_button.setDisabled`, `self.save_srdf_button.setDisabled`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:813 (Application.disable_srdf_buttons)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:816 (Application.enable_srdf_buttons)`

#### `Application._load_srdf_button_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L824-L839`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L824-L839) (16 LOC)

```python
def _load_srdf_button_callback(self)
```

**Explanation:** Prompts for an SRDF file path via `popup_srdf_path_with_dialog(save=False)`, validates file existence, loads it via `self_collision_matrix_interface.load_srdf`, synchronizes `self.table`, and updates the progress bar; catches and displays any parsing or I/O exceptions in a `QMessageBox.critical` dialog.

**Implementation Details:**
- Key calls: `os.path.isfile`, `self.self_collision_matrix_interface.load_srdf`, `self.table.synchronize`, `self.progress.set_progress`, `QMessageBox.critical`, `traceback.print_exc`, `str`, `self.popup_srdf_path_with_dialog`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:733 (Application._create_srdf_box_layout)`

#### `Application._load_urdf_file_button_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L841-L869`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L841-L869) (29 LOC)

```python
def _load_urdf_file_button_callback(self)
```

**Explanation:** Opens a read-only `QFileDialog` filtered for `*.urdf`, verifies the selected file exists, loads it through `self_collision_matrix_interface.load_urdf`, steps `self.urdf_progress` through loading/parsing/table-update stages, synchronizes `self.table`, and enables the SRDF action buttons.

**Implementation Details:**
- Key calls: `os.path.isfile`, `QMessageBox.critical`, `self.self_collision_matrix_interface.load_urdf`, `self.urdf_progress.set_progress`, `self.table.synchronize`, `self.enable_srdf_buttons`, `QFileDialog.getOpenFileName`, `QFileDialog.Options`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:750 (Application._create_urdf_box_layout)`

#### `Application.popup_srdf_path_with_dialog`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L871-L899`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L871-L899) (29 LOC)

```python
def popup_srdf_path_with_dialog(self, *, save: bool) -> str | None
```

**Explanation:** Displays a `QFileDialog` filtered for `*.srdf` in save mode (`getSaveFileName`) when `save=True` or open mode (`getOpenFileName`) otherwise. Caches any non-empty selection on `self.__srdf_path` and returns the selected path string or `None` if canceled.

**Contract (Docstring):** Creates the popup dialog for selecting the path to the srdf file.

**Parameters:**
- `save`: `bool` — whether to open a save file dialog or an open file dialog.

**Returns:** `str | None` — the selected file path

**Implementation Details:**
- Mutates state: `self.__srdf_path`
- Key calls: `QFileDialog.getSaveFileName`, `QFileDialog.getOpenFileName`, `QFileDialog.Options`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:825 (Application._load_srdf_button_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:902 (Application._save_srdf_button_callback)`

#### `Application._save_srdf_button_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L901-L907`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L901-L907) (7 LOC)

```python
def _save_srdf_button_callback(self)
```

**Explanation:** Prompts for an output path via `popup_srdf_path_with_dialog(save=True)` and, if confirmed, writes the edited self-collision matrix via `self_collision_matrix_interface.safe_srdf(file_path=srdf_path)` before updating the progress bar.

**Implementation Details:**
- Key calls: `self.self_collision_matrix_interface.safe_srdf`, `self.progress.set_progress`, `self.popup_srdf_path_with_dialog`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:739 (Application._create_srdf_box_layout)`

#### `Application.die`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L909-L911`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L909-L911) (3 LOC)

```python
def die(self)
```

**Explanation:** Checks `rclpy.ok()` and calls `QApplication.quit()` if the ROS 2 context has been shut down, allowing the Qt GUI to exit when ROS terminates.

**Implementation Details:**
- Key calls: `rclpy.ok`, `QApplication.quit`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `StatusMessage`

**Source:** [`giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L914-L922`](../../../../../../giskardpy/scripts/ros2-tools/collision_matrix_tool.py#L914-L922) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Messages the tool logs about its own state, for whoever launched it to read.

*No methods defined directly on this class (pure data/enum/marker class).*
