[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.motion_goal`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py) (165 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `MotionGoal`, `DebugOutput`, and `MotionGoalPayloadKey` describing the JSON-serializable action payload sent from `GiskardClientExecutor` to `MotionServer`. Keeps the motion statechart in raw JSON until the server's world catches up to `required_position`, carries the `Sender` identity for heartbeat watchdog tracking, and lets callers toggle per-goal RViz debug expression markers and post-goal trajectory PDF plots.

> **Module docstring:** What a client sends Giskard to ask for a motion.

## Contents

- **Classes:** [`MotionGoalPayloadKey`](#class-motiongoalpayloadkey) (0 methods), [`DebugOutput`](#class-debugoutput) (0 methods), [`MotionGoal`](#class-motiongoal) (4 methods)

## Classes

### Class `MotionGoalPayloadKey`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L20-L43`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L20-L43) | **Bases:** `StrEnum` | **Class references:** 8 prod, 2 test

The keys of the json a client sends to ask for a motion.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DebugOutput`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L47-L62`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L47-L62) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 13 prod, 29 test

What Giskard produces, besides the motion, to debug one goal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `publishes_expression_markers` | `bool` | `False` | Whether Giskard publishes the spatial debug expressions of the running nodes as RViz markers while it executes the goal. |
| `plots_trajectory` | `bool` | `False` | Whether Giskard records the trajectory of the goal and plots it to a pdf once the robot stopped; the result of the goal arrives only once the plot is drawn. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MotionGoal`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L66-L165`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L66-L165) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 23 test

What a client asks Giskard to execute, together with the change of the world the
request was built on.

The motion statechart stays serialized until it is parsed, because parsing resolves
the entities it refers to against a world that still has to catch up with
`required_position`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `motion_statechart_json_data` | `dict[str, Any]` | *(required)* | The motion statechart to execute, as json. |
| `client` | `Sender` | *(required)* | Who is waiting for this goal.  Giskard watches that client while the motion runs and stops the robot once it is gone, so the goal has to say who it belongs to. The action itself cannot tell: rclpy hands the server the sequence number of the request, not the participant that sent it. |
| `required_position` | `StreamPosition \| None` | `None` | The position in the client's stream that the world has to contain before the motion statechart may be parsed.  `None` when the client never changed the world, in which case there is nothing to wait for. |
| `debug_output` | `DebugOutput` | `field(default_factory=DebugOutput)` | What Giskard produces to debug this goal. |

#### `MotionGoal.from_motion_statechart`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L106-L122`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L106-L122) (17 LOC)

```python
@classmethod
def from_motion_statechart(cls, *, motion_statechart: Statechart, client: Sender, required_position: StreamPosition | None=None, debug_output: DebugOutput=DebugOutput()) -> MotionGoal
```

**Explanation:** Build the goal that asks for the given motion statechart.

**Parameters:**
- `motion_statechart`: `Statechart`
- `client`: `Sender`
- `required_position`: `StreamPosition | None` = `None`
- `debug_output`: `DebugOutput` = `DebugOutput()`

**Returns:** `MotionGoal` — Returns `cls(motion_statechart_json_data=motion_statechart.to_json(), client=client, required_position=required_position, debug_output=debug_output)`.

**Implementation Details:**
- Key calls: `cls`, `motion_statechart.to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:317 (GiskardClientExecutor._create_goal_message)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:160 (ChoosingGoal.goal_json)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:54 (TestMotionGoalPayload.test_the_motion_statechart_survives_the_round_trip)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:68 (TestMotionGoalPayload.test_a_goal_names_the_client_that_waits_for_it)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:83 (TestMotionGoalPayload.test_a_goal_built_on_a_change_names_it)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:97 (TestMotionGoalPayload.test_a_goal_built_on_nothing_requires_nothing)` (+5 more)

#### `MotionGoal.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L124-L139`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L124-L139) (16 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Extends `SubclassJSONSerializer.to_json` by the fields of the goal, under
the keys of `MotionGoalPayloadKey`.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 12)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:323 (GiskardClientExecutor._create_goal_message)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:103 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:160 (ChoosingGoal.goal_json)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:58 (TestMotionGoalPayload.test_the_motion_statechart_survives_the_round_trip)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:60 (TestMotionGoalPayload.test_the_motion_statechart_survives_the_round_trip)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:72 (TestMotionGoalPayload.test_a_goal_names_the_client_that_waits_for_it)` (+7 more)

#### `MotionGoal._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L142-L159`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L142-L159) (18 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Rebuild a goal from what a client sent.

A client that sends no `debug_output` gets the default one.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`, `DebugOutput`, `data.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `MotionGoal.parse_motion_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_goal.py:L161-L165`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_goal.py#L161-L165) (5 LOC)

```python
def parse_motion_statechart(self, **kwargs: Any) -> Statechart
```

**Explanation:** Resolve the motion statechart against the world described by the given kwargs.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `Statechart` — Returns `Statechart.from_json(data=self.motion_statechart_json_data, **kwargs)`.

**Implementation Details:**
- Key calls: `Statechart.from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:321 (MotionServer.compile_goal)`
