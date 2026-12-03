[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.nodes_for_testing`

- **Source:** [`cramph/src/cramph/nodes_for_testing.py`](../../../../../cramph/src/cramph/nodes_for_testing.py) (969 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 41 classes, 0 top-level functions, 67 total functions/methods (65 active, 2 test-only, 0 unreferenced)

## Overview

Library of 41 deterministic test-fixture nodes, composites, and `NodeAssertionError` exceptions used across the CRAM test suites to verify statechart semantics without motion-control dependencies. Covers constant/fixed-observation nodes (`ConstTrueNode`, `ConstFalseNode`, `NodeObservingAFixedValue`, `NodeObservingNothingYet`), event/callback recorders (`ChangeStateOnEvents`, `NodeRecordingItsCallbacks`, `LifeCycleCallback`), predicate-reading nodes, custom structure-copy nodes, and parent/child termination edge-case composites.

> **Module docstring:** Nodes and exceptions with fixed, simple behaviour that tests build statecharts from.

## Contents

- **Classes:** [`NodeAssertionError`](#class-nodeassertionerror) (2 methods), [`NodeAssertionErrorNamingANode`](#class-nodeassertionerrornaminganode) (0 methods), [`ConstTrueNode`](#class-consttruenode) (1 methods), [`ConstFalseNode`](#class-constfalsenode) (1 methods), [`NodeReferringToAWorldEntity`](#class-nodereferringtoaworldentity) (0 methods), [`NodeWithOwnStructureCopy`](#class-nodewithownstructurecopy) (1 methods), [`SpecializedNodeWithOwnStructureCopy`](#class-specializednodewithownstructurecopy) (0 methods), [`ChangeStateOnEvents`](#class-changestateonevents) (5 methods), [`CompositeNodeWithChainedChildren`](#class-compositenodewithchainedchildren) (2 methods), [`SequenceCreatingItsSteps`](#class-sequencecreatingitssteps) (1 methods), [`CompositeNodeWithNestedCompositeChild`](#class-compositenodewithnestedcompositechild) (2 methods), [`CompositeNodeCancellingIfChildRunsAfterItsEnd`](#class-compositenodecancellingifchildrunsafteritsend) (2 methods), [`CompositeNodeWithChildSucceedingBeforeItStarts`](#class-compositenodewithchildsucceedingbeforeitstarts) (2 methods), [`CompositeNodeCancellingIfPausedChildResumesAfterItsEnd`](#class-compositenodecancellingifpausedchildresumesafteritsend) (2 methods), [`CompositeNodeResumingItsPausedChildren`](#class-compositenoderesumingitspausedchildren) (2 methods), [`NodeObservingNothingYet`](#class-nodeobservingnothingyet) (1 methods), [`NodeObservingAPredicate`](#class-nodeobservingapredicate) (1 methods), [`NodeObservingLastObservation`](#class-nodeobservinglastobservation) (1 methods), [`NodeObservingAnObservationPredicate`](#class-nodeobservinganobservationpredicate) (1 methods), [`NodeObservingTheOppositeOfAnObservationPredicate`](#class-nodeobservingtheoppositeofanobservationpredicate) (1 methods), [`NodeObservingAFixedValue`](#class-nodeobservingafixedvalue) (1 methods), [`NodeFailingOnObservingFalse`](#class-nodefailingonobservingfalse) (0 methods), [`NodeSucceedingOnObservingTrue`](#class-nodesucceedingonobservingtrue) (0 methods), [`NodeDeclaringNoWayToSucceed`](#class-nodedeclaringnowaytosucceed) (0 methods), [`NodeDeclaringItsOwnFailure`](#class-nodedeclaringitsownfailure) (2 methods), [`CompositeNodeCuttingOffItsChildAtItsGoal`](#class-compositenodecuttingoffitschildatitsgoal) (2 methods), [`CompositeNodeCuttingOffItsChild`](#class-compositenodecuttingoffitschild) (2 methods), [`CompositeNodeWithChildInterruptedBySibling`](#class-compositenodewithchildinterruptedbysibling) (2 methods), [`CompositeNodeWithChildFailingOnItsOwn`](#class-compositenodewithchildfailingonitsown) (2 methods), [`CompositeNodeWithChildSucceedingOnItsOwn`](#class-compositenodewithchildsucceedingonitsown) (2 methods), [`CompositeNodeWithChildStartingLate`](#class-compositenodewithchildstartinglate) (2 methods), [`CompositeNodeCuttingOffItsUndecidedChild`](#class-compositenodecuttingoffitsundecidedchild) (2 methods), [`CompositeNodeCuttingOffItsGrandchild`](#class-compositenodecuttingoffitsgrandchild) (3 methods), [`LifeCycleCallback`](#class-lifecyclecallback) (0 methods), [`NodeRecordingItsCallbacks`](#class-noderecordingitscallbacks) (7 methods), [`NodeObservingTrueOnlyOnTick`](#class-nodeobservingtrueonlyontick) (2 methods), [`NodeWritingAVariableOnStart`](#class-nodewritingavariableonstart) (3 methods), [`NodeObservingAWrittenVariable`](#class-nodeobservingawrittenvariable) (2 methods), [`CompositeNodeObservingItsSecondChildRun`](#class-compositenodeobservingitssecondchildrun) (2 methods), [`CompositeNodeWithARecordingChild`](#class-compositenodewitharecordingchild) (1 methods), [`CompositeNodeObservingItsCancellingChildRun`](#class-compositenodeobservingitscancellingchildrun) (2 methods)

## Classes

### Class `NodeAssertionError`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L29-L43`](../../../../../cramph/src/cramph/nodes_for_testing.py#L29-L43) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 24 test

Raised by test statechart nodes when a behaviour they assert on is violated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Description of the violated assertion. |

#### `NodeAssertionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L39-L40`](../../../../../cramph/src/cramph/nodes_for_testing.py#L39-L40) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeAssertionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L42-L43`](../../../../../cramph/src/cramph/nodes_for_testing.py#L42-L43) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeAssertionErrorNamingANode`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L47-L56`](../../../../../cramph/src/cramph/nodes_for_testing.py#L47-L56) | **Bases:** `NodeAssertionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Raised by test statechart nodes when a behaviour they assert on is violated by one
particular node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node that violated the assertion. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConstTrueNode`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L60-L66`](../../../../../cramph/src/cramph/nodes_for_testing.py#L60-L66) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 22 prod, 50 test

A node that has always reached its goal, so ending it always succeeds it.

#### `ConstTrueNode.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L65-L66`](../../../../../cramph/src/cramph/nodes_for_testing.py#L65-L66) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:317 (NodeRequiringACountingContext.build_artifacts)`

### Class `ConstFalseNode`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L70-L76`](../../../../../cramph/src/cramph/nodes_for_testing.py#L70-L76) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 11 prod, 50 test

A node that never reaches its goal, so nothing but being released ever ends it.

#### `ConstFalseNode.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L75-L76`](../../../../../cramph/src/cramph/nodes_for_testing.py#L75-L76) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeReferringToAWorldEntity`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L80-L88`](../../../../../cramph/src/cramph/nodes_for_testing.py#L80-L88) | **Bases:** `ConstTrueNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A node holding an entity of the world its statechart runs in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_entity` | `WorldEntityWithID` | *(required)* | The entity of the world this node refers to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeWithOwnStructureCopy`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L92-L99`](../../../../../cramph/src/cramph/nodes_for_testing.py#L92-L99) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 2 test

A kind of node declared outside of the statechart's own node classes, whose structure
copy is an instance of this kind.

#### `NodeWithOwnStructureCopy.create_structure_copy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L98-L99`](../../../../../cramph/src/cramph/nodes_for_testing.py#L98-L99) (2 LOC)

```python
def create_structure_copy(self) -> NodeWithOwnStructureCopy
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeWithOwnStructureCopy` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `NodeWithOwnStructureCopy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.create_structure_copy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.create_structure_copy`

### Class `SpecializedNodeWithOwnStructureCopy`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L103-L111`](../../../../../cramph/src/cramph/nodes_for_testing.py#L103-L111) | **Bases:** `NodeWithOwnStructureCopy` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A specialization of `NodeWithOwnStructureCopy` whose structure copy falls back to that kind.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `detail` | `int` | `0` | A value only the specialization has, and its structure copy does not. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ChangeStateOnEvents`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L115-L138`](../../../../../cramph/src/cramph/nodes_for_testing.py#L115-L138) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Records the name of the life cycle hook that ran last.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `state` | `str \| None` | `None` | The name of the life cycle hook that ran last, or None before any ran. |

#### `ChangeStateOnEvents.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L125-L126`](../../../../../cramph/src/cramph/nodes_for_testing.py#L125-L126) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `ChangeStateOnEvents.on_pause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L128-L129`](../../../../../cramph/src/cramph/nodes_for_testing.py#L128-L129) (2 LOC)

```python
def on_pause(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_pause`):** Triggered when the node transitions from RUNNING to PAUSED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_pause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_pause`

#### `ChangeStateOnEvents.on_unpause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L131-L132`](../../../../../cramph/src/cramph/nodes_for_testing.py#L131-L132) (2 LOC)

```python
def on_unpause(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_unpause`):** Triggered when the node transitions from PAUSED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_unpause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_unpause`

#### `ChangeStateOnEvents.on_end`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L134-L135`](../../../../../cramph/src/cramph/nodes_for_testing.py#L134-L135) (2 LOC)

```python
def on_end(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_end`):** Triggered when the node transitions from RUNNING or PAUSED into any terminal
state. Read `life_cycle_state` for the outcome.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_end) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_end`

#### `ChangeStateOnEvents.on_reset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L137-L138`](../../../../../cramph/src/cramph/nodes_for_testing.py#L137-L138) (2 LOC)

```python
def on_reset(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_reset`):** Triggered when the node transitions from any state to NOT_STARTED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_reset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_reset`

### Class `CompositeNodeWithChainedChildren`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L142-L167`](../../../../../cramph/src/cramph/nodes_for_testing.py#L142-L167) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 2 prod, 14 test

A composite node whose second child starts once its first child observes True, and
which observes what its second child observes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sub_node1` | `ConstTrueNode` | `expanded_child_field()` | The child that starts right away. |
| `sub_node2` | `ConstTrueNode` | `expanded_child_field()` | The child that starts once `sub_node1` observes True. |

#### `CompositeNodeWithChainedChildren.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L158-L164`](../../../../../cramph/src/cramph/nodes_for_testing.py#L158-L164) (7 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sub_node1`, `self.sub_node2`
- Key calls: `self._add_child_to_statechart`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithChainedChildren.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L166-L167`](../../../../../cramph/src/cramph/nodes_for_testing.py#L166-L167) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `SequenceCreatingItsSteps`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L171-L184`](../../../../../cramph/src/cramph/nodes_for_testing.py#L171-L184) | **Bases:** `Sequence` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

A sequence that creates its three steps when it expands, so they are not among the
fields it is constructed with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The steps, created when the sequence expands. |

#### `SequenceCreatingItsSteps.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L182-L184`](../../../../../cramph/src/cramph/nodes_for_testing.py#L182-L184) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `self.add_node`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

### Class `CompositeNodeWithNestedCompositeChild`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L188-L203`](../../../../../cramph/src/cramph/nodes_for_testing.py#L188-L203) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 13 test

A composite node with a single composite child, observing what that child observes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inner` | `CompositeNodeWithChainedChildren` | `expanded_child_field()` | The composite child. |

#### `CompositeNodeWithNestedCompositeChild.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L198-L200`](../../../../../cramph/src/cramph/nodes_for_testing.py#L198-L200) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.inner`
- Key calls: `self._add_child_to_statechart`, `CompositeNodeWithChainedChildren`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithNestedCompositeChild.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L202-L203`](../../../../../cramph/src/cramph/nodes_for_testing.py#L202-L203) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeCancellingIfChildRunsAfterItsEnd`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L207-L252`](../../../../../cramph/src/cramph/nodes_for_testing.py#L207-L252) | **Bases:** `SucceedsOnObservingTrue`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A composite node that cancels the statechart if one of its children runs after it
has ended.

Uses a CancelStatechart node to raise an exception if the child node runs after the
parent has stopped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ticking1` | `CountTicks` | `expanded_child_field()` | Counts three ticks, one more than `ticking2`, so it only observes True if it still runs after this node ended. |
| `ticking2` | `CountTicks` | `expanded_child_field()` | Counts two ticks; this node observes what it observes. |
| `cancel` | `CancelStatechart` | `expanded_child_field()` | Cancels the statechart once `ticking1` observes True. |

#### `CompositeNodeCancellingIfChildRunsAfterItsEnd.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L234-L249`](../../../../../cramph/src/cramph/nodes_for_testing.py#L234-L249) (16 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cancel`, `self.ticking1`, `self.ticking2`
- Key calls: `self._add_children_to_statechart`, `CancelStatechart`, `NodeAssertionError`, `CountTicks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeCancellingIfChildRunsAfterItsEnd.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L251-L252`](../../../../../cramph/src/cramph/nodes_for_testing.py#L251-L252) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeWithChildSucceedingBeforeItStarts`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L256-L292`](../../../../../cramph/src/cramph/nodes_for_testing.py#L256-L292) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A composite node whose child has its success condition met before it starts.

node1 waits 1 tick, then starts node 3. node2 fulfills the success condition of node
3 immediately. node3 should start when node1 is True and transition to RUNNING with
Observationstate UNKNOWN. On the next tick, node3 should be ended because its end
condition is already fulfilled by node2.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node1` | `CountTicks` | `expanded_child_field()` | Counts one tick, then starts `node3`. |
| `node2` | `ConstTrueNode` | `expanded_child_field()` | Meets the success condition of `node3` right away. |
| `node3` | `ConstTrueNode` | `expanded_child_field()` | The child whose success condition holds before it starts. |

#### `CompositeNodeWithChildSucceedingBeforeItStarts.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L281-L289`](../../../../../cramph/src/cramph/nodes_for_testing.py#L281-L289) (9 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.node1`, `self.node2`, `self.node3`
- Key calls: `self._add_children_to_statechart`, `ConstTrueNode`, `CountTicks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithChildSucceedingBeforeItStarts.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L291-L292`](../../../../../cramph/src/cramph/nodes_for_testing.py#L291-L292) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeCancellingIfPausedChildResumesAfterItsEnd`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L296-L351`](../../../../../cramph/src/cramph/nodes_for_testing.py#L296-L351) | **Bases:** `SucceedsOnObservingTrue`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A composite node that cancels the statechart if a paused child resumes after it has
ended.

Uses a CancelStatechart node to raise an exception if the child node runs after the
parent has stopped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ticking1` | `CountTicks` | `expanded_child_field()` | Counts three ticks; this node observes what it observes. |
| `ticking2` | `CountTicks` | `expanded_child_field()` | Paused by `pulse`; it only reaches its four ticks if it resumes after this node ended. |
| `ticking3` | `CountTicks` | `expanded_child_field()` | Counts two ticks, then starts `pulse`. |
| `pulse` | `Pulse` | `expanded_child_field()` | Pauses `ticking2` while it observes True. |
| `cancel` | `CancelStatechart` | `expanded_child_field()` | Cancels the statechart once `ticking2` observes True. |

#### `CompositeNodeCancellingIfPausedChildResumesAfterItsEnd.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L333-L348`](../../../../../cramph/src/cramph/nodes_for_testing.py#L333-L348) (16 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cancel`, `self.pulse`, `self.ticking1`, `self.ticking2`, `self.ticking3`
- Key calls: `self._add_children_to_statechart`, `CancelStatechart`, `NodeAssertionError`, `Pulse`, `CountTicks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeCancellingIfPausedChildResumesAfterItsEnd.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L350-L351`](../../../../../cramph/src/cramph/nodes_for_testing.py#L350-L351) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeResumingItsPausedChildren`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L355-L396`](../../../../../cramph/src/cramph/nodes_for_testing.py#L355-L396) | **Bases:** `SucceedsOnObservingTrue`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A composite node whose children, paused along with it, resume once it resumes while
their own pause conditions do not hold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `count_ticks1` | `CountTicks` | `expanded_child_field()` | Counts two ticks; this node observes what it observes. |
| `count_ticks2` | `CountTicks` | `expanded_child_field()` | Counts five ticks, then starts `cancel`. |
| `cancel` | `CancelStatechart` | `expanded_child_field()` | Cancels the statechart if `count_ticks2` reached its count. |

#### `CompositeNodeResumingItsPausedChildren.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L376-L387`](../../../../../cramph/src/cramph/nodes_for_testing.py#L376-L387) (12 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cancel`, `self.count_ticks1`, `self.count_ticks2`
- Key calls: `self._add_child_to_statechart`, `Sequence`, `CancelStatechart`, `NodeAssertionError`, `CountTicks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeResumingItsPausedChildren.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L389-L396`](../../../../../cramph/src/cramph/nodes_for_testing.py#L389-L396) (8 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** `count_ticks1` is read through its observation, which is what it has
counted while it runs.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeObservingNothingYet`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L403-L410`](../../../../../cramph/src/cramph/nodes_for_testing.py#L403-L410) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 14 test

A node that runs without ever deciding what it observes, so ending it can only
interrupt it.

#### `NodeObservingNothingYet.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L409-L410`](../../../../../cramph/src/cramph/nodes_for_testing.py#L409-L410) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeObservingAPredicate`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L414-L426`](../../../../../cramph/src/cramph/nodes_for_testing.py#L414-L426) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 4 test

A node whose observation reads a life cycle predicate, which only a transition
condition may do.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `watched_node` | `StatechartNode` | `None` | The node whose outcome this node tries to observe. |

#### `NodeObservingAPredicate.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L425-L426`](../../../../../cramph/src/cramph/nodes_for_testing.py#L425-L426) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeObservingLastObservation`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L430-L441`](../../../../../cramph/src/cramph/nodes_for_testing.py#L430-L441) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 5 test

A node whose observation reads the observation another node took most recently.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `watched_node` | `StatechartNode` | `None` | The node whose most recent observation this node observes. |

#### `NodeObservingLastObservation.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L440-L441`](../../../../../cramph/src/cramph/nodes_for_testing.py#L440-L441) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeObservingAnObservationPredicate`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L445-L457`](../../../../../cramph/src/cramph/nodes_for_testing.py#L445-L457) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A node that observes whether another node observed True on the previous
tick.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `watched_node` | `StatechartNode` | `None` | The node whose observation this node asks about. |

#### `NodeObservingAnObservationPredicate.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L456-L457`](../../../../../cramph/src/cramph/nodes_for_testing.py#L456-L457) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeObservingTheOppositeOfAnObservationPredicate`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L461-L474`](../../../../../cramph/src/cramph/nodes_for_testing.py#L461-L474) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 9 test

A node that observes True while another node does not observe True.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `watched_node` | `StatechartNode` | `None` | The node whose observation this node contradicts. |

#### `NodeObservingTheOppositeOfAnObservationPredicate.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L471-L474`](../../../../../cramph/src/cramph/nodes_for_testing.py#L471-L474) (4 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.logic_not`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeObservingAFixedValue`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L478-L490`](../../../../../cramph/src/cramph/nodes_for_testing.py#L478-L490) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 30 test

A node that observes the same value on every tick and leaves ending it to its
owner.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `observation` | `ObservationStateValue` | *(required)* | What this node observes on every tick. |

#### `NodeObservingAFixedValue.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L489-L490`](../../../../../cramph/src/cramph/nodes_for_testing.py#L489-L490) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `NodeFailingOnObservingFalse`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L494-L497`](../../../../../cramph/src/cramph/nodes_for_testing.py#L494-L497) | **Bases:** `FailsOnObservingFalse`, `NodeObservingAFixedValue` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 44 test

A node that fails itself once it observes False and leaves succeeding to its owner.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeSucceedingOnObservingTrue`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L501-L504`](../../../../../cramph/src/cramph/nodes_for_testing.py#L501-L504) | **Bases:** `SucceedsOnObservingTrue`, `NodeObservingAFixedValue` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 50 test

A node that succeeds once it observes True and declares no failure of its own.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeDeclaringNoWayToSucceed`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L508-L511`](../../../../../cramph/src/cramph/nodes_for_testing.py#L508-L511) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A node class that leaves open how it succeeds.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeDeclaringItsOwnFailure`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L515-L528`](../../../../../cramph/src/cramph/nodes_for_testing.py#L515-L528) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

A node short of its goal that declares it cannot continue, which is what a node may
decide about itself where succeeding is left to its owner.

Being a composite node is what gives it an `expand` hook to declare
the failure in; it has no children of its own.

#### `NodeDeclaringItsOwnFailure.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L524-L525`](../../../../../cramph/src/cramph/nodes_for_testing.py#L524-L525) (2 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.fail_condition`
- Key calls: `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `NodeDeclaringItsOwnFailure.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L527-L528`](../../../../../cramph/src/cramph/nodes_for_testing.py#L527-L528) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeCuttingOffItsChildAtItsGoal`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L535-L551`](../../../../../cramph/src/cramph/nodes_for_testing.py#L535-L551) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

Composite node whose child has reached its goal but is never ended on its
own terms, so the child is only ever taken down by this node ending.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `ConstTrueNode` | `expanded_child_field()` | The child that sits at its goal until it is cut off. |

#### `CompositeNodeCuttingOffItsChildAtItsGoal.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L546-L548`](../../../../../cramph/src/cramph/nodes_for_testing.py#L546-L548) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`
- Key calls: `self._add_child_to_statechart`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeCuttingOffItsChildAtItsGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L550-L551`](../../../../../cramph/src/cramph/nodes_for_testing.py#L550-L551) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeCuttingOffItsChild`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L555-L571`](../../../../../cramph/src/cramph/nodes_for_testing.py#L555-L571) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Composite node whose child is short of its goal and is never ended on its
own terms, so the child is only ever taken down by this node ending.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `ConstFalseNode` | `expanded_child_field()` | The child that keeps running until it is cut off. |

#### `CompositeNodeCuttingOffItsChild.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L566-L568`](../../../../../cramph/src/cramph/nodes_for_testing.py#L566-L568) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`
- Key calls: `self._add_child_to_statechart`, `ConstFalseNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeCuttingOffItsChild.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L570-L571`](../../../../../cramph/src/cramph/nodes_for_testing.py#L570-L571) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeWithChildInterruptedBySibling`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L575-L599`](../../../../../cramph/src/cramph/nodes_for_testing.py#L575-L599) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node whose child is interrupted by a sibling on the first tick,
so that a caller ending this node on that same tick makes the two ways of being
interrupted compete.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `trigger` | `ConstTrueNode` | `expanded_child_field()` | Turns true on the first tick, which is what interrupts the child. |
| `child` | `ConstFalseNode` | `expanded_child_field()` | The child that is interrupted while its observation is false. |

#### `CompositeNodeWithChildInterruptedBySibling.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L592-L596`](../../../../../cramph/src/cramph/nodes_for_testing.py#L592-L596) (5 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`, `self.trigger`
- Key calls: `self._add_children_to_statechart`, `ConstFalseNode`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithChildInterruptedBySibling.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L598-L599`](../../../../../cramph/src/cramph/nodes_for_testing.py#L598-L599) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeWithChildFailingOnItsOwn`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L603-L627`](../../../../../cramph/src/cramph/nodes_for_testing.py#L603-L627) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node whose child declares its own failure on the first tick, so
that a caller ending this node on that same tick makes the child's own outcome
compete with being cut off.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `trigger` | `ConstTrueNode` | `expanded_child_field()` | Turns true on the first tick, which is what makes the child declare its failure. |
| `child` | `ConstFalseNode` | `expanded_child_field()` | The child that gives up while its observation is false. |

#### `CompositeNodeWithChildFailingOnItsOwn.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L620-L624`](../../../../../cramph/src/cramph/nodes_for_testing.py#L620-L624) (5 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`, `self.trigger`
- Key calls: `self._add_children_to_statechart`, `ConstFalseNode`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithChildFailingOnItsOwn.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L626-L627`](../../../../../cramph/src/cramph/nodes_for_testing.py#L626-L627) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeWithChildSucceedingOnItsOwn`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L631-L655`](../../../../../cramph/src/cramph/nodes_for_testing.py#L631-L655) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node whose child declares its own success on the first tick, so
that a caller ending this node on that same tick makes the child's own outcome
compete with being cut off.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `trigger` | `ConstTrueNode` | `expanded_child_field()` | Turns true on the first tick, which is what makes the child declare its success. |
| `child` | `ConstFalseNode` | `expanded_child_field()` | The child that declares its success while its observation is false. |

#### `CompositeNodeWithChildSucceedingOnItsOwn.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L648-L652`](../../../../../cramph/src/cramph/nodes_for_testing.py#L648-L652) (5 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`, `self.trigger`
- Key calls: `self._add_children_to_statechart`, `ConstFalseNode`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithChildSucceedingOnItsOwn.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L654-L655`](../../../../../cramph/src/cramph/nodes_for_testing.py#L654-L655) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeWithChildStartingLate`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L659-L683`](../../../../../cramph/src/cramph/nodes_for_testing.py#L659-L683) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 4 test

Composite node whose child waits for a delay before it starts, so the
child's start is decided while this node is already running and its ending
conditions have a settled value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `delay_in_ticks` | `int` | `2` | How many ticks pass before the child's start condition turns true. |
| `child` | `ConstFalseNode` | `expanded_child_field()` | The child whose start is being observed. |

#### `CompositeNodeWithChildStartingLate.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L676-L680`](../../../../../cramph/src/cramph/nodes_for_testing.py#L676-L680) (5 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`
- Key calls: `self._add_children_to_statechart`, `ConstFalseNode`, `CountTicks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeWithChildStartingLate.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L682-L683`](../../../../../cramph/src/cramph/nodes_for_testing.py#L682-L683) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeCuttingOffItsUndecidedChild`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L687-L703`](../../../../../cramph/src/cramph/nodes_for_testing.py#L687-L703) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node whose child never decides what it observes, so this node
ending is the only thing that ever ends it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `NodeObservingNothingYet` | `expanded_child_field()` | The child that observes nothing until it is ended. |

#### `CompositeNodeCuttingOffItsUndecidedChild.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L698-L700`](../../../../../cramph/src/cramph/nodes_for_testing.py#L698-L700) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`
- Key calls: `self._add_child_to_statechart`, `NodeObservingNothingYet`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeCuttingOffItsUndecidedChild.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L702-L703`](../../../../../cramph/src/cramph/nodes_for_testing.py#L702-L703) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeCuttingOffItsGrandchild`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L707-L731`](../../../../../cramph/src/cramph/nodes_for_testing.py#L707-L731) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node holding another composite node, so that ending
it reaches a node more than one level below it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inner_node` | `CompositeNodeCuttingOffItsChild` | `expanded_child_field()` | The node between this one and the grandchild. |

#### `CompositeNodeCuttingOffItsGrandchild.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L718-L720`](../../../../../cramph/src/cramph/nodes_for_testing.py#L718-L720) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.inner_node`
- Key calls: `self._add_child_to_statechart`, `CompositeNodeCuttingOffItsChild`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeCuttingOffItsGrandchild.grandchild`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L723-L728`](../../../../../cramph/src/cramph/nodes_for_testing.py#L723-L728) (6 LOC)

```python
@property
def grandchild(self) -> ConstFalseNode
```

**Explanation:** Read-only property returning `self.inner_node.child`.

**Returns:** `ConstFalseNode` — The node two levels below this node, which is short of its goal until this node ends.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:2762 (TestLifeCycleOutcomes.test_an_ending_ancestor_interrupts_a_grandchild_too)`

#### `CompositeNodeCuttingOffItsGrandchild.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L730-L731`](../../../../../cramph/src/cramph/nodes_for_testing.py#L730-L731) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `LifeCycleCallback`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L737-L765`](../../../../../cramph/src/cramph/nodes_for_testing.py#L737-L765) | **Bases:** `Enum` | **Class references:** 7 prod, 24 test

A callback the statechart runs on a node when its life cycle state changes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeRecordingItsCallbacks`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L769-L804`](../../../../../cramph/src/cramph/nodes_for_testing.py#L769-L804) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 21 test

A node that never reaches its goal and records every life cycle callback run on it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `callbacks` | `list[LifeCycleCallback]` | `field(default_factory=list, init=False)` | The callbacks run on this node since `take_callbacks` was last called, in the order they ran. |

#### `NodeRecordingItsCallbacks.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L780-L781`](../../../../../cramph/src/cramph/nodes_for_testing.py#L780-L781) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

#### `NodeRecordingItsCallbacks.take_callbacks`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L783-L789`](../../../../../cramph/src/cramph/nodes_for_testing.py#L783-L789) (7 LOC)

```python
def take_callbacks(self) -> list[LifeCycleCallback]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[LifeCycleCallback]` — The callbacks recorded so far, which are forgotten afterwards.

**Implementation Details:**
- Mutates state: `self.callbacks`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:270 (test_a_requested_reset_of_a_running_node_ends_its_run)`, `test/cramph_test/test_statechart/test_failure_handling.py:275 (test_a_requested_reset_of_a_running_node_ends_its_run)`, `test/cramph_test/test_statechart/test_failure_handling.py:288 (test_a_requested_reset_of_a_node_not_started_changes_nothing)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:401 (_callbacks_per_tick)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:404 (_callbacks_per_tick)` (+3 more)

#### `NodeRecordingItsCallbacks.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L791-L792`](../../../../../cramph/src/cramph/nodes_for_testing.py#L791-L792) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.callbacks.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `NodeRecordingItsCallbacks.on_pause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L794-L795`](../../../../../cramph/src/cramph/nodes_for_testing.py#L794-L795) (2 LOC)

```python
def on_pause(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_pause`):** Triggered when the node transitions from RUNNING to PAUSED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.callbacks.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_pause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_pause`

#### `NodeRecordingItsCallbacks.on_unpause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L797-L798`](../../../../../cramph/src/cramph/nodes_for_testing.py#L797-L798) (2 LOC)

```python
def on_unpause(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_unpause`):** Triggered when the node transitions from PAUSED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.callbacks.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_unpause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_unpause`

#### `NodeRecordingItsCallbacks.on_end`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L800-L801`](../../../../../cramph/src/cramph/nodes_for_testing.py#L800-L801) (2 LOC)

```python
def on_end(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_end`):** Triggered when the node transitions from RUNNING or PAUSED into any terminal
state. Read `life_cycle_state` for the outcome.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.callbacks.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_end) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_end`

#### `NodeRecordingItsCallbacks.on_reset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L803-L804`](../../../../../cramph/src/cramph/nodes_for_testing.py#L803-L804) (2 LOC)

```python
def on_reset(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_reset`):** Triggered when the node transitions from any state to NOT_STARTED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.callbacks.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_reset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_reset`

### Class `NodeObservingTrueOnlyOnTick`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L808-L825`](../../../../../cramph/src/cramph/nodes_for_testing.py#L808-L825) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 3 test

A node whose observation expression is False but whose
`cramph.node.StatechartNode.on_tick` overrides
it with True, counting how often it is ticked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `on_tick_calls` | `int` | `field(default=0, init=False)` | How often `on_tick` was called. |

#### `NodeObservingTrueOnlyOnTick.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L820-L821`](../../../../../cramph/src/cramph/nodes_for_testing.py#L820-L821) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

#### `NodeObservingTrueOnlyOnTick.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L823-L825`](../../../../../cramph/src/cramph/nodes_for_testing.py#L823-L825) (3 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self.on_tick_calls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

### Class `NodeWritingAVariableOnStart`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L829-L850`](../../../../../cramph/src/cramph/nodes_for_testing.py#L829-L850) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 2 test

A node that sets a float variable to True when it starts, so what its start callback
wrote can be observed by another node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `FloatVariable` | `field(init=False)` | The variable written when this node starts, False until then. |

#### `NodeWritingAVariableOnStart.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L840-L842`](../../../../../cramph/src/cramph/nodes_for_testing.py#L840-L842) (3 LOC)

```python
def set_up(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.set_up`):** Called once per context, when this node is first built in it, before
`build_artifacts`. Register what this node reads from `context`
here, such as float variables, because `build` may run more than once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.variable`
- Key calls: `self.context.float_variable_data.register_expression`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `NodeWritingAVariableOnStart.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L844-L845`](../../../../../cramph/src/cramph/nodes_for_testing.py#L844-L845) (2 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

#### `NodeWritingAVariableOnStart.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L847-L850`](../../../../../cramph/src/cramph/nodes_for_testing.py#L847-L850) (4 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

### Class `NodeObservingAWrittenVariable`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L854-L879`](../../../../../cramph/src/cramph/nodes_for_testing.py#L854-L879) | **Bases:** `EndedByOwner`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 2 test

A node that observes True once another node's start callback wrote its variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `writer` | `NodeWritingAVariableOnStart` | *(required)* | The node whose written variable this node observes. |

#### `NodeObservingAWrittenVariable.prerequisite_nodes`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L865-L869`](../../../../../cramph/src/cramph/nodes_for_testing.py#L865-L869) (5 LOC)

```python
@property
def prerequisite_nodes(self) -> list[StatechartNode]
```

**Explanation (Inherited from `cramph.node.StatechartNode.prerequisite_nodes`):** Nodes that must be expanded and built before this one, because this node reads
artifacts they only produce during expansion or build.

Read-only property returning `[self.writer]`.

**Returns:** `list[StatechartNode]` — `writer`, which creates the variable this node reads.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.prerequisite_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.prerequisite_nodes`

#### `NodeObservingAWrittenVariable.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L871-L879`](../../../../../cramph/src/cramph/nodes_for_testing.py#L871-L879) (9 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.if_eq`, `float`, `sm.Scalar.const_true`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeObservingItsSecondChildRun`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L883-L915`](../../../../../cramph/src/cramph/nodes_for_testing.py#L883-L915) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node that observes True once its second child is running, which
starts once its first child succeeded, so the second child is started and then cut off
by this node ending.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first` | `ConstTrueNode` | `expanded_child_field()` | The child that succeeds as soon as it observes its goal. |
| `second` | `NodeRecordingItsCallbacks` | `expanded_child_field()` | The child that starts once `first` succeeded and is cut off by this node. |

#### `CompositeNodeObservingItsSecondChildRun.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L900-L905`](../../../../../cramph/src/cramph/nodes_for_testing.py#L900-L905) (6 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.first`, `self.second`
- Key calls: `self._add_children_to_statechart`, `NodeRecordingItsCallbacks`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeObservingItsSecondChildRun.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L907-L915`](../../../../../cramph/src/cramph/nodes_for_testing.py#L907-L915) (9 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.if_eq`, `int`, `sm.Scalar.const_true`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `CompositeNodeWithARecordingChild`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L919-L932`](../../../../../cramph/src/cramph/nodes_for_testing.py#L919-L932) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node holding one child that records its callbacks and would start
whenever it may.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `NodeRecordingItsCallbacks` | `expanded_child_field()` | The child whose callbacks are recorded. |

#### `CompositeNodeWithARecordingChild.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L930-L932`](../../../../../cramph/src/cramph/nodes_for_testing.py#L930-L932) (3 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.child`
- Key calls: `self._add_child_to_statechart`, `NodeRecordingItsCallbacks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

### Class `CompositeNodeObservingItsCancellingChildRun`

**Source:** [`cramph/src/cramph/nodes_for_testing.py:L936-L969`](../../../../../cramph/src/cramph/nodes_for_testing.py#L936-L969) | **Bases:** `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 2 test

Composite node that observes True once its `CancelStatechart` child is
running, which starts once its other child observes True, so the cancelling node is
started and then cut off by this node ending.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `trigger` | `ConstTrueNode` | `expanded_child_field()` | The child whose observation starts `cancel`. |
| `cancel` | `CancelStatechart` | `expanded_child_field()` | The child that is cut off right after starting. |

#### `CompositeNodeObservingItsCancellingChildRun.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L953-L959`](../../../../../cramph/src/cramph/nodes_for_testing.py#L953-L959) (7 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cancel`, `self.trigger`
- Key calls: `self._add_children_to_statechart`, `CancelStatechart`, `NodeAssertionError`, `ConstTrueNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CompositeNodeObservingItsCancellingChildRun.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/nodes_for_testing.py:L961-L969`](../../../../../cramph/src/cramph/nodes_for_testing.py#L961-L969) (9 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build_artifacts`):** Describe this node in terms of its observation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.if_eq`, `int`, `sm.Scalar.const_true`, `sm.Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
