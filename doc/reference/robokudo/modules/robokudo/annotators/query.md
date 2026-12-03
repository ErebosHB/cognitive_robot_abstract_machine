[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.query`

- **Source:** [`robokudo/src/robokudo/annotators/query.py`](../../../../../../robokudo/src/robokudo/annotators/query.py) (621 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 8 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Provides the ROS 2 `Query` action server (`QueryActionServer`) and behavior-tree query lifecycle annotators (`QueryAnnotator`, `QueryFeedbackAndCount`, `QueryReply`, `GenerateQueryResult`). Bridges incoming `robokudo_msgs.action.Query` goals into `CASViews.QUERY`, monitors cancellation/preemption and blackboard exceptions, filters hypotheses via `ObjectHypothesisQueryMatcher`, and converts CAS annotations into `ObjectDesignator` action results.

> **Module docstring:** Query handling annotator for RoboKudo.

This module provides an annotator that handles queries from external ROS nodes.
It supports:

* Spawning an action server for query handling
* Type-agnostic query processing
* Asynchronous query response
* Integration with ROS action system
* CAS annotation with query data

The module is used for:

* External system integration
* Query-based perception
* Interactive perception tasks
* Asynchronous data exchange

## Contents

- **Classes:** [`QueryAnnotator`](#class-queryannotator) (4 methods), [`QueryFeedback`](#class-queryfeedback) (2 methods), [`QueryFeedbackAndCount`](#class-queryfeedbackandcount) (2 methods), [`QueryReply`](#class-queryreply) (3 methods), [`GenerateQueryResult`](#class-generatequeryresult) (2 methods), [`GenerateQueryResult.Descriptor`](#class-generatequeryresultdescriptor) (0 methods), [`GenerateQueryResult.Descriptor.Parameters`](#class-generatequeryresultdescriptorparameters) (1 methods), [`QueryActionServer`](#class-queryactionserver) (8 methods)

## Classes

### Class `QueryAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L83-L157`](../../../../../../robokudo/src/robokudo/annotators/query.py#L83-L157) | **Bases:** `BaseAnnotator` | **Class references:** 16 prod, 3 test

Handle external queries through ROS action server.

This Annotator spawns an Action Server that listens for Queries from external ROS
nodes. It will then annotate the CAS and put the Query into CASViews.QUERY. The
Annotator and the Actionserver are type-agnostic, which means that you are not bound
to a specific type of query. You can pass these from your AE to this QueryAnnotator.

#### `QueryAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L93-L107`](../../../../../../robokudo/src/robokudo/annotators/query.py#L93-L107) (15 LOC)

```python
def __init__(self, name: str='QueryAnnotator') -> None
```

**Explanation:** Initialize the query annotator.

**Parameters:**
- `name`: `str` = `'QueryAnnotator'` — Annotator name

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.action_server`, `self.feedback_instance`, `self.result_instance`
- Key calls: `Query.Result`, `Query.Feedback`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `QueryAnnotator.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L109-L113`](../../../../../../robokudo/src/robokudo/annotators/query.py#L109-L113) (5 LOC)

```python
def setup(self, **kwargs: Any) -> None
```

**Explanation:** Ensure that the Query Server is spawned early on, directly after PPT creation.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.initialise`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.setup, Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.setup`, `Behaviour.setup`

#### `QueryAnnotator.initialise`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L115-L130`](../../../../../../robokudo/src/robokudo/annotators/query.py#L115-L130) (16 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize query handling.

Sets up the action server if not already initialized. Stores server instance on
blackboard for access by other nodes.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.action_server`
- Key calls: `blackboard.get`, `blackboard.set`, `blackboard.exists`, `QueryActionServer`, `Blackboard`, `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:113 (QueryAnnotator.setup)`

#### `QueryAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L132-L157`](../../../../../../robokudo/src/robokudo/annotators/query.py#L132-L157) (26 LOC)

```python
def update(self) -> Status
```

**Explanation:** Checks that `self.action_server` has been initialized (raising `QueryServerNotStarted` if `None`) and polls `self.action_server.new_query`. When a new `Query.Goal` has arrived, stores it in `CASViews.QUERY`, calls `action_server.start_processing()`, updates `feedback_message`, and returns `Status.SUCCESS`; otherwise returns `Status.RUNNING` while waiting for a client query.

**Contract (Docstring):** Process new queries and update CAS.

Checks for new queries from action server and updates CAS if found. Provides
feedback about query status.

**Returns:** `Status` — SUCCESS if query processed, RUNNING if waiting

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `self.get_cas().set`, `self.get_cas`, `self.action_server.start_processing`, `logger.debug`, `QueryServerNotStarted`
- Raises: `QueryServerNotStarted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
- Test references: `test/robokudo_test/test_query.py:164 (test_query_annotator_update_before_initialise_raises_query_server_not_started)`

### Class `QueryFeedback`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L160-L188`](../../../../../../robokudo/src/robokudo/annotators/query.py#L160-L188) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

A test class which simply generates a fixed-string feedback.

#### `QueryFeedback.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L165-L177`](../../../../../../robokudo/src/robokudo/annotators/query.py#L165-L177) (13 LOC)

```python
def __init__(self, name: str='QueryFeedback', feedback_str: str='') -> None
```

**Explanation:** Initialize query feedback generator.

**Parameters:**
- `name`: `str` = `'QueryFeedback'` — Annotator name
- `feedback_str`: `str` = `''` — Feedback string to send to the client

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.feedback_str`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `QueryFeedback.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L179-L188`](../../../../../../robokudo/src/robokudo/annotators/query.py#L179-L188) (10 LOC)

```python
def update(self) -> Status
```

**Explanation:** Send `feedback_str` to the query client.

Overrides `BaseAnnotator.update`.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Key calls: `QueryHandler.send_feedback_str`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `QueryFeedbackAndCount`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L191-L240`](../../../../../../robokudo/src/robokudo/annotators/query.py#L191-L240) | **Bases:** `BaseAnnotator` | **Class references:** 2 prod, 0 test

A test class which simply counts up until a fixed number.

Until this number is reached, a pre-defined status is returned.

#### `QueryFeedbackAndCount.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L198-L224`](../../../../../../robokudo/src/robokudo/annotators/query.py#L198-L224) (27 LOC)

```python
def __init__(self, name: str='QueryFeedback', count_until: int=20, return_code: Status=Status.RUNNING) -> None
```

**Explanation:** Initializes the test/demo feedback-counting annotator with `name`, iteration target `count_until` (default `20`), current counter `self.i = 0`, and intermediate status `return_code` (default `Status.RUNNING`) returned while counting.

**Contract (Docstring):** Initialize query feedback generator.

**Parameters:**
- `name`: `str` = `'QueryFeedback'` — Annotator name
- `count_until`: `int` = `20` — Number until which to count before stopping
- `return_code`: `Status` = `Status.RUNNING` — The return code to return while still counting

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.count_until`, `self.i`, `self.return_code`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `QueryFeedbackAndCount.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L226-L240`](../../../../../../robokudo/src/robokudo/annotators/query.py#L226-L240) (15 LOC)

```python
def update(self) -> Status
```

**Explanation:** Send the current count to the query client.

Overrides `BaseAnnotator.update`: returns *SUCCESS* and restarts the count
once it exceeds `count_until`, and `return_code` before that.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.i`
- Key calls: `QueryHandler.send_feedback_str`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `QueryReply`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L243-L294`](../../../../../../robokudo/src/robokudo/annotators/query.py#L243-L294) | **Bases:** `BaseAnnotator` | **Class references:** 4 prod, 4 test

A test class which simply generates an empty Query Answer to check if the Action
server can reply properly.

Create a single, empty Object Designator that will be sent to the caller.

#### `QueryReply.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L251-L257`](../../../../../../robokudo/src/robokudo/annotators/query.py#L251-L257) (7 LOC)

```python
def __init__(self, name: str='QueryReply')
```

**Explanation:** Initialize query reply generator.

**Parameters:**
- `name`: `str` = `'QueryReply'` — Annotator name

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `QueryReply.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L259-L263`](../../../../../../robokudo/src/robokudo/annotators/query.py#L259-L263) (5 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize reply generator.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`

#### `QueryReply.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L265-L294`](../../../../../../robokudo/src/robokudo/annotators/query.py#L265-L294) (30 LOC)

```python
def update(self) -> Status
```

**Explanation:** Constructs a synthetic `Query.Result` containing a single `ObjectDesignator` whose `PoseStamped` is hardcoded to position `(1.0, 2.0, 3.0)` and identity orientation `(0, 0, 0, 1)`, submits it to the blackboard via `QueryHandler.send_answer`, and returns `Status.SUCCESS`. Used as a mock/test query responder.

**Contract (Docstring):** Generate test query response.

Creates an empty ObjectDesignator with a test pose and adds it to blackboard.

**Returns:** `Status` — SUCCESS after generating response

**Implementation Details:**
- Key calls: `QueryHandler.send_answer`, `od.pose.append`, `float`, `PoseStamped`, `ObjectDesignator`, `Query.Result`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `GenerateQueryResult`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L297-L429`](../../../../../../robokudo/src/robokudo/annotators/query.py#L297-L429) | **Bases:** `BaseAnnotator` | **Class references:** 9 prod, 6 test

This class reads in the annotations done by the previous Annotators and generates
Object Designators from them.

These will be placed into the Blackboard so that a running Query Action Server can
pick the information up and send it as a query reply.

#### `GenerateQueryResult.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L314-L352`](../../../../../../robokudo/src/robokudo/annotators/query.py#L314-L352) (39 LOC)

```python
def __init__(self, name: str='GenerateQueryResult', descriptor: Descriptor | None=None) -> None
```

**Explanation:** Instantiates and registers the full registry of annotation-to-`ObjectDesignator` converters (`self.type_converter` covering `SemanticColor`, `Classification`, `PoseAnnotation`, `StampedPoseAnnotation`, `PositionAnnotation`, `StampedPositionAnnotation`, `Shape`, `Cuboid`, `Cylinder`, `Sphere`, `LocationAnnotation`, `BoundingBox3D`, and `BoundingBox3DAnnotation`) together with an `ObjectHypothesisQueryMatcher` before invoking `BaseAnnotator.__init__`.

**Contract (Docstring):** Initialize query result generator.

**Parameters:**
- `name`: `str` = `'GenerateQueryResult'` — Annotator name
- `descriptor`: `Descriptor | None` = `None` — Annotator configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.bb_size_converter`, `self.class_converter`, `self.color_converter`, `self.cuboid_converter`, `self.cylinder_converter`, `self.location_converter`, `self.pose_converter`, `self.position_converter`, `self.query_matcher`, `self.shape_converter` ...
- Key calls: `super().__init__`, `super`, `ObjectHypothesisQueryMatcher`, `BoundingBox3DForShapeSizeConverter`, `Location2ODConverter`, `Sphere2ODConverter`, `Cylinder2ODConverter`, `Cuboid2ODConverter`, `Shape2ODConverter`, `StampedPose2ODConverter` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `GenerateQueryResult.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L354-L429`](../../../../../../robokudo/src/robokudo/annotators/query.py#L354-L429) (76 LOC)

```python
def update(self) -> Status
```

**Explanation:** Checks `QueryHandler.preempt_requested()` first and acknowledges cancellation by returning `Status.FAILURE` if preempted. Otherwise iterates over all `ObjectHypothesis` annotations in the CAS—optionally skipping those failing `query_matcher.matches` when `filter_by_query` is enabled—converts each supported sub-annotation into an `ObjectDesignator` via `self.type_converter`, publishes the assembled `Query.Result` via `QueryHandler.send_answer`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Generate query result from current CAS annotations.

For each ObjectHypothesis in CAS:
* Creates ObjectDesignator
* Adds color information if available
* Adds classification if available
* Adds pose information if available
* Packages into query result

**Returns:** `Status` — SUCCESS after generating result

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `QueryHandler.send_answer`, `isinstance`, `self.query_matcher.matches`, `ObjectDesignator`, `self.type_converter.get`, `type`, `logger.warning`, `converter.can_convert`, `converter.convert`, `logger.info` (+7 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `GenerateQueryResult.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L306-L312`](../../../../../../robokudo/src/robokudo/annotators/query.py#L306-L312) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GenerateQueryResult.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L307-L310`](../../../../../../robokudo/src/robokudo/annotators/query.py#L307-L310) | **Class references:** 1 prod, 0 test

#### `GenerateQueryResult.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L308-L310`](../../../../../../robokudo/src/robokudo/annotators/query.py#L308-L310) (3 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes parameters for `GenerateQueryResult`, setting `filter_by_query = False` so all `ObjectHypothesis` annotations are serialized into the action result unless query-based attribute filtering is explicitly enabled.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.filter_by_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

### Class `QueryActionServer`

**Source:** [`robokudo/src/robokudo/annotators/query.py:L432-L621`](../../../../../../robokudo/src/robokudo/annotators/query.py#L432-L621) | **Bases:** `Node` | **Class references:** 5 prod, 0 test

ROS action server for handling perception queries.

Action server that listens for queries and executes them by checking blackboard for
results generated by QueryAnnotator and QueryReply.

#### `QueryActionServer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L440-L485`](../../../../../../robokudo/src/robokudo/annotators/query.py#L440-L485) (46 LOC)

```python
def __init__(self, name: str, feedback_instance: Query.Feedback=Query.Feedback(), result_instance: Query.Result=Query.Result(), action_type: type=Query) -> None
```

**Explanation:** Initializes the ROS 2 `Node` in the `"robokudo"` namespace and creates a ROS 2 `ActionServer` for `action_type` (default `Query`) wired to `execute_cb`, `goal_cb`, and `cancel_cb`. Initializes feedback/result message containers, query state slots (`new_query`, `query`), resets blackboard bookkeeping via `reset_bookkeeping_vars()`, creates `query_processed_event`, and binds the query logger.

**Parameters:**
- `name`: `str`
- `feedback_instance`: `Query.Feedback` = `Query.Feedback()`
- `result_instance`: `Query.Result` = `Query.Result()`
- `action_type`: `type` = `Query`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._action_name`, `self._as`, `self.feedback_instance`, `self.logger`, `self.new_query`, `self.query`, `self.query_processed_event`, `self.result_instance`
- Key calls: `logging.getLogger`, `Event`, `self.reset_bookkeeping_vars`, `Query.Result`, `Query.Feedback`, `ActionServer`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QueryActionServer.reset_bookkeeping_vars`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L487-L498`](../../../../../../robokudo/src/robokudo/annotators/query.py#L487-L498) (12 LOC)

```python
def reset_bookkeeping_vars(self) -> None
```

**Explanation:** Reset internal state variables.

Clears query state and blackboard variables.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.new_query`, `self.query`
- Key calls: `Blackboard().set`, `Blackboard`, `queue.Queue`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:479 (QueryActionServer.__init__)`, `robokudo/src/robokudo/annotators/query.py:610 (QueryActionServer.execute_cb)`, `robokudo/src/robokudo/annotators/query.py:590 (QueryActionServer.execute_cb)`, `robokudo/src/robokudo/annotators/query.py:580 (QueryActionServer.execute_cb)`

#### `QueryActionServer.goal_cb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L501-L509`](../../../../../../robokudo/src/robokudo/annotators/query.py#L501-L509) (9 LOC)

```python
@called_positionally
def goal_cb(self, goal_request: Query.Goal) -> GoalResponse
```

**Explanation:** Accept every goal the action server receives.

**Parameters:**
- `goal_request`: `Query.Goal` — The received query goal.

**Returns:** `GoalResponse` — `GoalResponse.ACCEPT`.

**Implementation Details:**
- Key calls: `self.logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:457 (QueryActionServer.__init__)`

#### `QueryActionServer.cancel_cb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L512-L523`](../../../../../../robokudo/src/robokudo/annotators/query.py#L512-L523) (12 LOC)

```python
@called_positionally
def cancel_cb(self, goal_handle: ServerGoalHandle) -> CancelResponse
```

**Explanation:** Accept a cancel request and ask the running pipeline to preempt the query
through the
blackboard entry `BBIdentifier.QUERY_PREEMPT_REQUESTED`.

**Parameters:**
- `goal_handle`: `ServerGoalHandle` — Handle of the goal to cancel.

**Returns:** `CancelResponse` — `CancelResponse.ACCEPT`.

**Implementation Details:**
- Key calls: `Blackboard().set`, `Blackboard`, `self.logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:458 (QueryActionServer.__init__)`

#### `QueryActionServer.start_processing`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L525-L533`](../../../../../../robokudo/src/robokudo/annotators/query.py#L525-L533) (9 LOC)

```python
def start_processing(self) -> None
```

**Explanation:** Start processing new query.

Tell the ActionServer that we are now starting the execution and it can start
the monitoring/response process.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.new_query`
- Key calls: `self.logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:151 (QueryAnnotator.update)`

#### `QueryActionServer.is_active`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L535-L541`](../../../../../../robokudo/src/robokudo/annotators/query.py#L535-L541) (7 LOC)

```python
def is_active(self) -> bool
```

**Explanation:** Check if query is being processed.

**Returns:** `bool` — True if query active, False otherwise

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/tree_execution.py:52 (_query_is_active)`

#### `QueryActionServer.execute_cb`

- **Kind:** `async_method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L544-L614`](../../../../../../robokudo/src/robokudo/annotators/query.py#L544-L614) (71 LOC)

```python
@called_positionally
async def execute_cb(self, goal_handle: ServerGoalHandle) -> Query.Result | None
```

**Explanation:** Async ROS 2 action execution loop that records `goal_handle.request` into `new_query`/`query` and polls the py_trees `Blackboard` at 50 Hz while `rclpy.ok()`. Handles graceful goal cancellation once the behavior tree sets `QUERY_PREEMPT_ACK`, aborts on blackboard exceptions (clearing them first), drains `QUERY_FEEDBACK` queue messages into `goal_handle.publish_feedback`, and succeeds with `QUERY_ANSWER` once `GenerateQueryResult` finishes.

**Contract (Docstring):** Action server execution callback.

Handles:
* Query reception and validation
* Processing status monitoring
* Preemption requests
* Error handling
* Result generation and sending

**Parameters:**
- `goal_handle`: `ServerGoalHandle` — Query goal from client

**Returns:** `Query.Result | None`

**Implementation Details:**
- Mutates state: `self.new_query`, `self.query`
- Key calls: `goal_handle.abort`, `rclpy.ok`, `time.sleep`, `Blackboard().get`, `Blackboard`, `self.logger.info`, `goal_handle.canceled`, `Query.Result`, `self.reset_bookkeeping_vars`, `has_blackboard_exception` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:456 (QueryActionServer.__init__)`

#### `QueryActionServer.destroy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/query.py:L616-L621`](../../../../../../robokudo/src/robokudo/annotators/query.py#L616-L621) (6 LOC)

```python
def destroy(self) -> None
```

**Explanation:** Destroy the action server and its ROS node.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().destroy_node`, `super`, `self._as.destroy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/scripts/query_test_client.py:271 (RoboKudoActionClient.close)`
- Test references: `test/robokudo_test/conftest.py:208 (clear_blackboard)`
