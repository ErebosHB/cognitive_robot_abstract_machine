[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.failure_handling`

- **Source:** [`cramph/src/cramph/failure_handling.py`](../../../../../cramph/src/cramph/failure_handling.py) (210 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 5 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements reactive in-plan failure recovery strategies and wrapper nodes that mutate a running statechart after a node fails. Provides the abstract `FailureHandlingStrategy` interface, bounded-attempt `LimitedRecovery`, simple reset-based `RetryFailedNode`, the sibling trigger node `FailureHandlingNode` (which invokes `handle_failure` inside `statechart.modify(rewrites_compiled_nodes=True)` on `on_start`), and `HandledOnFailure` (a `CompositeNodeEndingItsChildren` that contains a child's failure until the strategy either recovers it or finishes leaving it failed). Subclassed in `coraplex` (`RecoveryByInsertion`) for plan-rewriting recovery.

> **Module docstring:** Recovering a plan from the failure of one of its nodes while it runs: the strategies
that change the plan, and the nodes that run them once a node failed.

## Contents

- **Classes:** [`FailureHandlingStrategy`](#class-failurehandlingstrategy) (1 methods), [`FailureHandlingNode`](#class-failurehandlingnode) (3 methods), [`HandledOnFailure`](#class-handledonfailure) (3 methods), [`LimitedRecovery`](#class-limitedrecovery) (2 methods), [`RetryFailedNode`](#class-retryfailednode) (1 methods)

## Classes

### Class `FailureHandlingStrategy`

**Source:** [`cramph/src/cramph/failure_handling.py:L28-L44`](../../../../../cramph/src/cramph/failure_handling.py#L28-L44) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Changes a plan so that it recovers from the failure of one of its nodes.

> **Note:** A strategy is sent through JSON together with the node holding it, so its
    private fields start anew on the receiver.

#### `FailureHandlingStrategy.handle_failure`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/failure_handling.py:L37-L44`](../../../../../cramph/src/cramph/failure_handling.py#L37-L44) (8 LOC)

```python
@abstractmethod
def handle_failure(self, *, failed_node: StatechartNode) -> None
```

**Explanation:** Changes the plan so that it recovers from the failure of `failed_node`.

Leaving that node failed means giving up on it.

**Parameters:**
- `failed_node`: `StatechartNode` — The node that failed.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `cramph.failure_handling.LimitedRecovery.handle_failure`
- Intra-package callers: `cramph/src/cramph/failure_handling.py:87 (FailureHandlingNode.on_start)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:107 (StrategyRetrying.handle_failure)`

### Class `FailureHandlingNode`

**Source:** [`cramph/src/cramph/failure_handling.py:L51-L89`](../../../../../cramph/src/cramph/failure_handling.py#L51-L89) | **Bases:** `SucceedsOnObservingTrue`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 10 test

Starts once `observed_node` failed and runs `failure_handling_strategy`
on it, in a block that may rewrite compiled nodes, see
`cramph.statechart.Statechart.modify`.

It succeeds on the tick after it started, which says the strategy ran and not that it
recovered, and is ready again once `observed_node` was reset.

Its conditions may only read a sibling, and control structure nodes react to a failed
child on their own, so inside a plan use `HandledOnFailure` instead.

> **Warning:** A strategy that changes the structure of the plan, for example by
    inserting nodes, only works in a locally ticked statechart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `observed_node` | `StatechartNode` | *(required)* | The node whose failure starts this node. |
| `failure_handling_strategy` | `FailureHandlingStrategy` | *(required)* | Handles the failure of `observed_node` when this node starts. |

#### `FailureHandlingNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L77-L80`](../../../../../cramph/src/cramph/failure_handling.py#L77-L80) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Calls `super().__post_init__()` and automatically wires `self.start_condition = self.observed_node.is_failed` and `self.reset_condition = self.observed_node.is_not_started`, so the recovery node triggers whenever `observed_node` fails and arms itself again once `observed_node` is reset.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.reset_condition`, `self.start_condition`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`

#### `FailureHandlingNode.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L82-L83`](../../../../../cramph/src/cramph/failure_handling.py#L82-L83) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

#### `FailureHandlingNode.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L85-L89`](../../../../../cramph/src/cramph/failure_handling.py#L85-L89) (5 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.modify`, `self.failure_handling_strategy.handle_failure`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

### Class `HandledOnFailure`

**Source:** [`cramph/src/cramph/failure_handling.py:L93-L162`](../../../../../cramph/src/cramph/failure_handling.py#L93-L162) | **Bases:** `CompositeNodeEndingItsChildren` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 3 prod, 28 test

Runs a node next to the `FailureHandlingNode` observing it, so that a failure
of that node stays inside this node for as long as it is being recovered from.

Its observation turns True once the node succeeded, and False once the node is still
failed after the strategy ran.

A node that cannot fail on its own is rejected, since it would never be handled.

> **Warning:** A strategy that changes the structure of the plan, for example by
    inserting nodes, only works in a locally ticked statechart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `handled_node` | `StatechartNode` | *(required)* | The node to run and to recover when it fails. |
| `failure_handling_strategy` | `FailureHandlingStrategy` | *(required)* | See `FailureHandlingNode.failure_handling_strategy`. |
| `failure_handler` | `FailureHandlingNode` | `expanded_child_field()` | The node running `failure_handling_strategy`. |

#### `HandledOnFailure.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L122-L134`](../../../../../cramph/src/cramph/failure_handling.py#L122-L134) (13 LOC)

```python
def expand(self) -> None
```

**Explanation:** Add the handled node, ended once it is at its goal, and the node observing it.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.failure_handler`
- Key calls: `self._add_child_to_statechart`, `FailureHandlingNode`, `self._succeed_at_its_goal`, `self._check_can_decide`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `HandledOnFailure.check_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/failure_handling.py:L136-L140`](../../../../../cramph/src/cramph/failure_handling.py#L136-L140) (5 LOC)

```python
def check_children(self) -> None
```

**Explanation:** Rejects a node that cannot fail, since it would never be handled.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_child_can_fail`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.CompositeNode.check_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:226 (StatechartCompiler._compile_nodes)`

#### `HandledOnFailure.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L142-L162`](../../../../../cramph/src/cramph/failure_handling.py#L142-L162) (21 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Report success, giving up, or neither.

A failed node alone decides nothing, since the strategy may still run it again.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `Scalar.const_true`, `logic_and`, `Scalar.const_false`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `LimitedRecovery`

**Source:** [`cramph/src/cramph/failure_handling.py:L169-L200`](../../../../../cramph/src/cramph/failure_handling.py#L169-L200) | **Bases:** `FailureHandlingStrategy`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

A failure handling strategy that tries to recover at most `maximum_attempts`
times and gives up after that.

> **Note:** The attempts are not counted anew when a node holding the failed node is
    reset.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `maximum_attempts` | `int` | *(required)* | How often this strategy tries to recover. |
| `_attempts_made` | `int` | `field(default=0, init=False, repr=False)` | How often this strategy tried to recover so far. |

#### `LimitedRecovery.handle_failure`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L188-L192`](../../../../../cramph/src/cramph/failure_handling.py#L188-L192) (5 LOC)

```python
def handle_failure(self, *, failed_node: StatechartNode) -> None
```

**Explanation (Inherited from `cramph.failure_handling.FailureHandlingStrategy.handle_failure`):** Changes the plan so that it recovers from the failure of `failed_node`.

Leaving that node failed means giving up on it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `failed_node`: `StatechartNode` — The node that failed.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._attempts_made`
- Key calls: `self.recover`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.failure_handling.FailureHandlingStrategy.handle_failure) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.failure_handling.FailureHandlingStrategy.handle_failure`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:107 (StrategyRetrying.handle_failure)`

#### `LimitedRecovery.recover`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/failure_handling.py:L195-L200`](../../../../../cramph/src/cramph/failure_handling.py#L195-L200) (6 LOC)

```python
@abstractmethod
def recover(self, *, failed_node: StatechartNode) -> None
```

**Explanation:** Changes the plan so that it recovers from the failure of `failed_node`.

**Parameters:**
- `failed_node`: `StatechartNode` — The node that failed.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `coraplex.plans.plan_transformation.RecoveryByInsertion.recover`, `cramph.failure_handling.RetryFailedNode.recover`
- Intra-package callers: `cramph/src/cramph/failure_handling.py:192 (LimitedRecovery.handle_failure)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:179 (RecoveryByRootCause.recover)`

### Class `RetryFailedNode`

**Source:** [`cramph/src/cramph/failure_handling.py:L204-L210`](../../../../../cramph/src/cramph/failure_handling.py#L204-L210) | **Bases:** `LimitedRecovery` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 13 test

Recovers by running the failed node again.

#### `RetryFailedNode.recover`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/failure_handling.py:L209-L210`](../../../../../cramph/src/cramph/failure_handling.py#L209-L210) (2 LOC)

```python
def recover(self, *, failed_node: StatechartNode) -> None
```

**Explanation (Inherited from `cramph.failure_handling.LimitedRecovery.recover`):** Changes the plan so that it recovers from the failure of `failed_node`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `failed_node`: `StatechartNode` — The node that failed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `failed_node.statechart.request_reset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.failure_handling.LimitedRecovery.recover) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.failure_handling.LimitedRecovery.recover`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:179 (RecoveryByRootCause.recover)`
