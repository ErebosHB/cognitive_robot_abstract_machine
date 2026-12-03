[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.child_choices`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py) (506 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 6 classes, 1 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements the client-server dynamic child-selection protocol (`ChildChoiceMessage`, `ChildSentByClient`, `ChildRequest`, `ChildChoiceClient`) for `cramph.composites.CompositeNodeChoosingItsChild` nodes executing remotely on Giskard. When a running node awaits its next child, Giskard reports it in action feedback; the client synchronizes its world copy, chooses the child locally, serializes the newly appended statechart node slices, and publishes them over `<giskard_node>/child_choices` with stream-position barriers so both statecharts stay index-aligned.

> **Module docstring:** Choosing the child of a node of a running goal on the client.

A node of a goal may choose its child only once it runs, see
`cramph.composites.CompositeNodeChoosingItsChild`. What it runs is decided by
the client, which holds what the choice is made from, so Giskard publishes the nodes
waiting for a child in its feedback, the client chooses on its copy of the statechart
and sends the nodes the choice added, and Giskard adds them to the running statechart.
Each side takes a choice only once its world contains the changes the other side
published before.

> **Note:** This is an interim way of getting a client's choices into a running goal,
    meant to be replaced by a proper interface between client and Giskard.

## Contents

- **Top-Level Functions:** [`child_choices_topic`](#child_choices_topic)
- **Classes:** [`GiskardTopicSuffix`](#class-giskardtopicsuffix) (0 methods), [`ChildChoicePayloadKey`](#class-childchoicepayloadkey) (0 methods), [`ChildChoiceMessage`](#class-childchoicemessage) (3 methods), [`ChildSentByClient`](#class-childsentbyclient) (5 methods), [`ChildRequest`](#class-childrequest) (1 methods), [`ChildChoiceClient`](#class-childchoiceclient) (4 methods)

## Top-Level Functions

### `child_choices_topic`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L61-L66`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L61-L66) (6 LOC)

```python
def child_choices_topic(giskard_node_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `giskard_node_name`: `str` — The name of Giskard's node.

**Returns:** `str` — The topic a client sends its child choices to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:304 (Giskard.receive_child_choices)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:260 (GiskardClientExecutor._send_action_goal_choosing_children)`

## Classes

### Class `GiskardTopicSuffix`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L50-L58`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L50-L58) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The names of the topics below Giskard's node name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ChildChoicePayloadKey`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L72-L96`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L72-L96) | **Bases:** `StrEnum` | **Class references:** 8 prod, 0 test

The keys of a child choice sent to Giskard on top of
`cramph.reported_statechart.StatechartPayloadKey.GOAL_ID`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ChildChoiceMessage`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L100-L185`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L100-L185) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 11 test

The child a client chose for a node of a running goal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_id` | `int` | *(required)* | The goal the choice belongs to. |
| `node_id` | `str` | *(required)* | The id of the node the child was chosen for. |
| `first_node_index` | `int` | *(required)* | The index the first sent node has in the statechart. |
| `nodes` | `dict[str, Any] \| None` | *(required)* | The nodes the choice added, as written by `cramph.statechart.Statechart.nodes_from_to_json`, the first of them the child, or `None` if no child is left. |
| `required_position` | `StreamPosition \| None` | `field(default=None, kw_only=True)` | The position in the client's stream the world has to contain before the nodes are added, `None` if there is nothing to wait for. |

#### `ChildChoiceMessage.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L133-L149`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L133-L149) (17 LOC)

```python
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Writes the fields of the choice next to the type `SubclassJSONSerializer.to_json`
writes.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:288 (TwoChoosingNodes.copy_in_context)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:439 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:103 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:134 (ClientFollowingTheStates._follow)`

#### `ChildChoiceMessage._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L152-L165`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L152-L165) (14 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Reads the choice `to_json` wrote.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `ChildChoiceMessage.apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L167-L185`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L167-L185) (19 LOC)

```python
def apply_to(self, *, statechart: Statechart) -> StatechartNode | None
```

**Explanation:** Add the sent nodes to `statechart`.

**Parameters:**
- `statechart`: `Statechart`

**Returns:** `StatechartNode | None` — The chosen child, or `None` if no child is left.

**Implementation Details:**
- Key calls: `statechart.get_node_by_index`, `statechart.add_nodes_from_json`, `WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`, `len`, `StatechartOutOfStepError`
- Raises: `StatechartOutOfStepError` (If `statechart` does not hold the nodes the client's copy held before the choice.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 28)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:281 (ChildSentByClient.choose_child)`, `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:50 (SetSeedConfiguration.on_start)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:332 (setup_multi_robot_apartment)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:666 (tracy_turning_its_tool)`, `test/giskardpy_test/test_executor/test_mujoco_live_control.py:53 (parked_tracy)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1056 (TestCartesianTasks.test_cart_goal_orientation_singularity)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1110 (TestCartesianTasks.test_cart_goal_left_right_chain)` (+23 more)

### Class `ChildSentByClient`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L192-L285`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L192-L285) | **Bases:** `ChildChooser[CompositeNodeChoosingItsChild]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 10 test

Lets every node of a running goal run the child the client sent for it, and wait
until one arrived.

The choices are taken in the order the client made them, whatever order the nodes
ask in, so the running statechart gains its nodes in the order the client's copy
did.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_updates` | `IncomingWorldUpdates` | *(required)* | Tells whether the world contains the change a choice was made on. |
| `action_server` | `ActionServerHandler` | *(required)* | Tells which goal is running. |
| `_received` | `dict[str, ChildChoiceMessage]` | `field(default_factory=dict, init=False, repr=False)` | The choices received and not yet taken, by the id of their node. |
| `_lock` | `Lock` | `field(default_factory=Lock, init=False, repr=False)` | Guards `_received`, which the thread receiving messages writes. |

#### `ChildSentByClient.receive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L224-L229`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L224-L229) (6 LOC)

```python
def receive(self, *, message: ChildChoiceMessage) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `message`: `ChildChoiceMessage` — A choice the client sent.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:305 (Giskard.receive_child_choices)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:443 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:526 (test_a_choice_skipping_nodes_the_statechart_never_got_is_rejected)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:106 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:311 (test_a_child_out_of_step_with_the_statechart_aborts_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:338 (test_a_choice_for_another_goal_is_not_taken)` (+1 more)

#### `ChildSentByClient.has_choice_for`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L231-L252`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L231-L252) (22 LOC)

```python
def has_choice_for(self, *, node: CompositeNodeChoosingItsChild) -> bool
```

**Explanation:** A choice for another goal is dropped.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild` — The node asking for its next child.

**Returns:** `bool` — Whether a choice for `node` in the running goal was received, every choice made before it was taken, and the world contains what it was made on.

**Implementation Details:**
- Key calls: `self._received.get`, `self._is_made_after_a_choice_still_to_take`, `self.world_updates.has_applied`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.has_choice_for) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.composites.ChildChooser.has_choice_for`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:510 (test_a_choice_made_later_waits_for_the_one_made_before_it)`

#### `ChildSentByClient._is_made_after_a_choice_still_to_take`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L254-L271`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L254-L271) (18 LOC)

```python
def _is_made_after_a_choice_still_to_take(self, *, message: ChildChoiceMessage, statechart: Statechart) -> bool
```

**Explanation:** A choice whose node ended can no longer be taken, so nothing waits for it.

**Parameters:**
- `message`: `ChildChoiceMessage` — A received choice.
- `statechart`: `Statechart` — The running statechart.

**Returns:** `bool` — Whether the client made another received choice of the same goal before `message`, and the node of that choice can still take it.

**Implementation Details:**
- Key calls: `any`, `statechart.get_node_by_id`, `self._received.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:246 (ChildSentByClient.has_choice_for)`

#### `ChildSentByClient.choose_child`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L273-L281`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L273-L281) (9 LOC)

```python
def choose_child(self, *, node: CompositeNodeChoosingItsChild) -> StatechartNode | None
```

**Explanation:** Add the nodes the client sent for `node`.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild` — The node asking for its next child.

**Returns:** `StatechartNode | None` — The child `node` runs next, or None if no child is left.

**Implementation Details:**
- Key calls: `message.apply_to`, `self._received.pop`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.choose_child) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `cramph.composites.ChildChooser.choose_child`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:121 (ChooserGivingUpOnItsFirstChild.choose_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:197 (ChooserGivingAParallelOfBranchesThatChose.choose_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:916 (ChooserGroundingTheBranchesTogether.choose_child)`

#### `ChildSentByClient.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L283-L285`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L283-L285) (3 LOC)

```python
def cleanup(self) -> None
```

**Explanation (Inherited from `cramph.composites.ChildChooser.cleanup`):** Releases what the chooser acquired to choose children, once the statechart
stopped running.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._received.clear`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ChildChooser.cleanup`

### Class `ChildRequest`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L292-L327`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L292-L327) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

A node of a running goal reporting that it waits for its next child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_id` | `int` | *(required)* | The goal the node belongs to. |
| `node_id` | `str` | *(required)* | The id of the node in the statechart of the goal. |
| `child_count` | `int` | *(required)* | How many children the node held when it reported, which tells its requests apart. |

#### `ChildRequest.from_feedback`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L313-L327`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L313-L327) (15 LOC)

```python
@classmethod
def from_feedback(cls, *, feedback: dict[str, Any]) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `feedback`: `dict[str, Any]` — The feedback of a running goal.

**Returns:** `list[Self]` — The request of every node the feedback reports as waiting for a child.

**Implementation Details:**
- Key calls: `cls`, `feedback[MotionStatechartPayloadKey.WAITING_FOR_CHILD].items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:386 (ChildChoiceClient.answer)`

### Class `ChildChoiceClient`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L331-L506`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L331-L506) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 10 test

Answers the nodes a running goal reports as waiting for a child, by choosing on the
client's copy of the statechart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The client's copy of the statechart that was sent as the goal. |
| `child_chooser_access` | `ChildChooserAccess` | *(required)* | Holds the choosers that choose the children. |
| `world_updates` | `ClientWorldUpdates` | *(required)* | Tells whether the client's world contains the changes Giskard published while running the goal. |
| `required_position` | `StreamPosition \| None` | `None` | The change of the client's world every choice is made on. |
| `_answered` | `set[ChildRequest]` | `field(default_factory=set, init=False, repr=False)` | Every request answered, including those of the nodes a choice answered before they asked, see `_choose`. |
| `_catching_up` | `CatchingUpWithGiskard` | `field(init=False, repr=False)` | Tells whether the client's world caught up with the changes the feedback reports. |

#### `ChildChoiceClient.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L369-L370`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L369-L370) (2 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes `self._catching_up` as a `CatchingUpWithGiskard` tracker bound to `self.world_updates` so the client can verify its local world has received Giskard's published updates before making dynamic child choices.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._catching_up`
- Key calls: `CatchingUpWithGiskard`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ChildChoiceClient.answer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L372-L401`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L372-L401) (30 LOC)

```python
def answer(self, *, feedback: dict[str, Any]) -> list[ChildChoiceMessage]
```

**Explanation:** Extracts all `ChildRequest` items from `feedback` that are not already in `self._answered`; if any remain, waits until `_catching_up.has_applied_the_changes_reported_in(report=feedback)` returns `True` (raising `GiskardWorldUpdateNotReceivedError` on timeout). For each unanswered request, it resolves the node in `self.statechart` and collects all `ChildChoiceMessage` objects produced by `_choose`, skipping requests already answered as a side effect of an earlier choice in the same batch.

**Parameters:**
- `feedback`: `dict[str, Any]` — The feedback of the running goal.

**Returns:** `list[ChildChoiceMessage]` — A choice for every node waiting for a child that was not answered before, and for every node one of these choices answered too, see `_choose`; none while the client's world does not contain the changes the feedback reports. A choice that is still pending is asked for again next time.

**Implementation Details:**
- Key calls: `self._choose`, `self.statechart.get_node_by_id`, `self._catching_up.has_applied_the_changes_reported_in`, `ChildRequest.from_feedback`
- Raises: `GiskardWorldUpdateNotReceivedError` (If a change the feedback reports does not reach the client's world within the timeout of `world_updates` while a request waits for an answer.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:271 (GiskardClientExecutor._send_action_goal_choosing_children.answer)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:440 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:101 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:380 (test_the_client_answers_a_waiting_node_once_per_child_it_holds)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:381 (test_the_client_answers_a_waiting_node_once_per_child_it_holds)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:131 (ClientFollowingTheStates._follow)`

#### `ChildChoiceClient._choose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L403-L462`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L403-L462) (60 LOC)

```python
def _choose(self, *, goal_id: int, node: CompositeNodeChoosingItsChild) -> list[ChildChoiceMessage]
```

**Explanation:** Snapshots current child counts and `ran_out_of_children` flags across all `CompositeNodeChoosingItsChild` nodes in `self.statechart`, then invokes `node.choose_child_with(chooser=self.child_chooser_access.chooser_for(node=node))`. If the chooser returned a decision (not pending), it identifies every choosing node that gained a child (ordered by `latest_child.index`) or exhausted its children, builds ordered `ChildChoiceMessage` slices via `_messages_answering`, and records every answered `ChildRequest` in `self._answered`.

**Contract (Docstring):** Choose the next child of `node` on the client's copy, and note the request of
every node the choice answered as answered.

A choice may hand other nodes their child, or leave them without one, before
they ask, so each of them gets a message of its own, which the running side
takes as its answer.

**Parameters:**
- `goal_id`: `int`
- `node`: `CompositeNodeChoosingItsChild`

**Returns:** `list[ChildChoiceMessage]` — The messages telling Giskard about the choice: one for every node it gave a child, in the order their children joined the copy, then one for every node it left without a child; empty if the choice is pending.

**Implementation Details:**
- Mutates state: `self._answered`
- Key calls: `ChildRequest`, `self._messages_answering`, `sorted`, `len`, `node.choose_child_with`, `self.child_chooser_access.chooser_for`, `self.statechart.get_nodes_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:397 (ChildChoiceClient.answer)`

#### `ChildChoiceClient._messages_answering`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/child_choices.py:L464-L506`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/child_choices.py#L464-L506) (43 LOC)

```python
def _messages_answering(self, *, goal_id: int, given_a_child: list[CompositeNodeChoosingItsChild], left_without_a_child: list[CompositeNodeChoosingItsChild]) -> list[ChildChoiceMessage]
```

**Explanation:** Partitions the newly appended nodes of `self.statechart` into contiguous index ranges `[chosen_child_index, stop_node_index)` for each node in `given_a_child` and serializes each slice with `statechart.nodes_from_to_json`, followed by `nodes=None` messages for every node in `left_without_a_child`. Attaches `self.required_position` to every `ChildChoiceMessage` so Giskard applies each choice only after synchronizing up to that world stream position.

**Parameters:**
- `goal_id`: `int` — The goal the nodes belong to.
- `given_a_child`: `list[CompositeNodeChoosingItsChild]` — The nodes one choice gave a child, in the order their children joined the copy, each child with the nodes after it up to the next one's.
- `left_without_a_child`: `list[CompositeNodeChoosingItsChild]` — The nodes the choice left without a child.

**Returns:** `list[ChildChoiceMessage]` — One message for each node of `given_a_child`, then one for each of `left_without_a_child`.

**Implementation Details:**
- Key calls: `ChildChoiceMessage`, `self.statechart.nodes_from_to_json`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:449 (ChildChoiceClient._choose)`
