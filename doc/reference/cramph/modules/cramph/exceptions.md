[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.exceptions`

- **Source:** [`cramph/src/cramph/exceptions.py`](../../../../../cramph/src/cramph/exceptions.py) (1182 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 55 classes, 0 top-level functions, 104 total functions/methods (104 active, 0 test-only, 0 unreferenced)

## Overview

Centralizes all 55 structured `DataclassException` classes for `cramph`, split across three families: `StatechartError` (and `NodeInitializationError` / `InvalidConditionError`) for build, validation, compilation, scope, context-extension, ownership, and runtime settling errors (`TickDoesNotSettleError`, `ConditionScopeError`, `CyclicNodeDependencyError`, `ChildrenOwnedByAnotherFrameworkError`, `StatechartBrokenByFailedModificationError`), `ExecutionFailure` (`RepetitionsExhausted`, `CancelledByNode`, `CancelledByNodeReachingItsGoal`, `CancelledByNodeFailing`, `PlanCancelled`) for semantic plan-execution failures carried by `CancelStatechart`, and `RvizUnavailableError` for optional visualization setup.

> **Module docstring:** Exceptions raised while building, compiling, modifying and running statecharts.

## Contents

- **Classes:** [`StatechartError`](#class-statecharterror) (0 methods), [`NodeInitializationError`](#class-nodeinitializationerror) (0 methods), [`EmptyStatechartError`](#class-emptystatecharterror) (2 methods), [`NodeAlreadyBelongsToDifferentNodeError`](#class-nodealreadybelongstodifferentnodeerror) (2 methods), [`EndInCompositeNodeError`](#class-endincompositenodeerror) (2 methods), [`ChildCannotFailError`](#class-childcannotfailerror) (2 methods), [`ChildTransitionAlreadyWiredError`](#class-childtransitionalreadywirederror) (2 methods), [`TransitionHasNoOutcomeError`](#class-transitionhasnooutcomeerror) (2 methods), [`UnknownTransitionKindError`](#class-unknowntransitionkinderror) (2 methods), [`CompositeNodeWithoutChildrenError`](#class-compositenodewithoutchildrenerror) (2 methods), [`NodeNotBuiltError`](#class-nodenotbuilterror) (2 methods), [`CyclicNodeDependencyError`](#class-cyclicnodedependencyerror) (2 methods), [`TickDoesNotSettleError`](#class-tickdoesnotsettleerror) (2 methods), [`NodeNotFoundError`](#class-nodenotfounderror) (2 methods), [`NodeWithIdNotFoundError`](#class-nodewithidnotfounderror) (2 methods), [`ReportedNodeNotInStatechartError`](#class-reportednodenotinstatecharterror) (2 methods), [`UnknownConditionVariableError`](#class-unknownconditionvariableerror) (2 methods), [`UnsupportedConditionSyntaxError`](#class-unsupportedconditionsyntaxerror) (2 methods), [`NotInStatechartError`](#class-notinstatecharterror) (2 methods), [`InvalidConditionError`](#class-invalidconditionerror) (3 methods), [`InputNotExpressionError`](#class-inputnotexpressionerror) (2 methods), [`SelfInStartConditionError`](#class-selfinstartconditionerror) (1 methods), [`UnsupportedConditionVariableError`](#class-unsupportedconditionvariableerror) (2 methods), [`ConditionScopeError`](#class-conditionscopeerror) (3 methods), [`TerminalNodeInConditionError`](#class-terminalnodeinconditionerror) (2 methods), [`MissingContextExtensionError`](#class-missingcontextextensionerror) (2 methods), [`DuplicateContextExtensionError`](#class-duplicatecontextextensionerror) (2 methods), [`AmbiguousContextExtensionError`](#class-ambiguouscontextextensionerror) (2 methods), [`NodesMissingContextExtensionsError`](#class-nodesmissingcontextextensionserror) (2 methods), [`NonPositiveRealTimeFactorError`](#class-nonpositiverealtimefactorerror) (2 methods), [`TickDurationUnknownError`](#class-tickdurationunknownerror) (2 methods), [`ConflictingTickDurationError`](#class-conflictingtickdurationerror) (2 methods), [`TickLimitReachedError`](#class-ticklimitreachederror) (2 methods), [`MissingExecutorExtensionError`](#class-missingexecutorextensionerror) (2 methods), [`StatechartOfDifferentContextError`](#class-statechartofdifferentcontexterror) (2 methods), [`NoChildChooserForNodeError`](#class-nochildchooserfornodeerror) (2 methods), [`SeveralChildChoosersForNodeError`](#class-severalchildchoosersfornodeerror) (2 methods), [`StatechartAlreadyCompiledError`](#class-statechartalreadycompilederror) (2 methods), [`PrerequisiteNotExpandedError`](#class-prerequisitenotexpandederror) (2 methods), [`NodeIsNotAChildError`](#class-nodeisnotachilderror) (2 methods), [`NodeAlreadyAChildError`](#class-nodealreadyachilderror) (2 methods), [`NoControlStructureNodeAboveError`](#class-nocontrolstructurenodeaboveerror) (2 methods), [`NotHeldByControlStructureNodeError`](#class-notheldbycontrolstructurenodeerror) (2 methods), [`ChildrenOwnedByAnotherFrameworkError`](#class-childrenownedbyanotherframeworkerror) (2 methods), [`TerminalNodeTickedByAFrameworkError`](#class-terminalnodetickedbyaframeworkerror) (2 methods), [`RemovedNodeStillReferencedError`](#class-removednodestillreferencederror) (2 methods), [`StatechartBrokenByFailedModificationError`](#class-statechartbrokenbyfailedmodificationerror) (2 methods), [`NodeStateVariableNotSerializableError`](#class-nodestatevariablenotserializableerror) (2 methods), [`ExecutionFailure`](#class-executionfailure) (2 methods), [`RepetitionsExhausted`](#class-repetitionsexhausted) (2 methods), [`CancelledByNode`](#class-cancelledbynode) (1 methods), [`CancelledByNodeReachingItsGoal`](#class-cancelledbynodereachingitsgoal) (1 methods), [`CancelledByNodeFailing`](#class-cancelledbynodefailing) (1 methods), [`PlanCancelled`](#class-plancancelled) (2 methods), [`RvizUnavailableError`](#class-rvizunavailableerror) (2 methods)

## Classes

### Class `StatechartError`

**Source:** [`cramph/src/cramph/exceptions.py:L24-L27`](../../../../../cramph/src/cramph/exceptions.py#L24-L27) | **Bases:** `DataclassException`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 33 prod, 0 test

Base class for errors in a statechart.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeInitializationError`

**Source:** [`cramph/src/cramph/exceptions.py:L31-L39`](../../../../../cramph/src/cramph/exceptions.py#L31-L39) | **Bases:** `StatechartError`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 0 test

Base class for errors that a single node raises while it is set up or built.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node that could not be initialized. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EmptyStatechartError`

**Source:** [`cramph/src/cramph/exceptions.py:L43-L52`](../../../../../cramph/src/cramph/exceptions.py#L43-L52) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Raised when a statechart without any node is executed.

#### `EmptyStatechartError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L48-L49`](../../../../../cramph/src/cramph/exceptions.py#L48-L49) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyStatechartError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L51-L52`](../../../../../cramph/src/cramph/exceptions.py#L51-L52) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeAlreadyBelongsToDifferentNodeError`

**Source:** [`cramph/src/cramph/exceptions.py:L56-L74`](../../../../../cramph/src/cramph/exceptions.py#L56-L74) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Raised when a node that is already part of the statechart is added a second time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `new_node` | `StatechartNode` | *(required)* | The node that was about to be added again. |

#### `NodeAlreadyBelongsToDifferentNodeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L66-L71`](../../../../../cramph/src/cramph/exceptions.py#L66-L71) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeAlreadyBelongsToDifferentNodeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L73-L74`](../../../../../cramph/src/cramph/exceptions.py#L73-L74) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EndInCompositeNodeError`

**Source:** [`cramph/src/cramph/exceptions.py:L78-L88`](../../../../../cramph/src/cramph/exceptions.py#L78-L88) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node that ends the statechart is added as a child of a composite
statechart node.

#### `EndInCompositeNodeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L84-L85`](../../../../../cramph/src/cramph/exceptions.py#L84-L85) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EndInCompositeNodeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L87-L88`](../../../../../cramph/src/cramph/exceptions.py#L87-L88) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ChildCannotFailError`

**Source:** [`cramph/src/cramph/exceptions.py:L92-L113`](../../../../../cramph/src/cramph/exceptions.py#L92-L113) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Raised when a template that only moves on once a child failed is handed a child that
cannot fail.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `StatechartNode` | *(required)* | The child that has no way to fail on its own. |

#### `ChildCannotFailError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L103-L107`](../../../../../cramph/src/cramph/exceptions.py#L103-L107) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ChildCannotFailError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L109-L113`](../../../../../cramph/src/cramph/exceptions.py#L109-L113) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ChildTransitionAlreadyWiredError`

**Source:** [`cramph/src/cramph/exceptions.py:L117-L144`](../../../../../cramph/src/cramph/exceptions.py#L117-L144) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a child handed to a template already has one of its life cycle
transitions wired, which is the template's to decide.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `StatechartNode` | *(required)* | The child whose transition was already wired. |
| `transition_kind` | `TransitionKind` | *(required)* | The transition that was already wired. |

#### `ChildTransitionAlreadyWiredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L133-L138`](../../../../../cramph/src/cramph/exceptions.py#L133-L138) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.transition_kind.name.lower`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ChildTransitionAlreadyWiredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L140-L144`](../../../../../cramph/src/cramph/exceptions.py#L140-L144) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TransitionHasNoOutcomeError`

**Source:** [`cramph/src/cramph/exceptions.py:L148-L165`](../../../../../cramph/src/cramph/exceptions.py#L148-L165) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the outcome of a transition that does not end a node is asked for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transition_kind` | `TransitionKind` | *(required)* | The transition whose outcome was asked for. |

#### `TransitionHasNoOutcomeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L158-L162`](../../../../../cramph/src/cramph/exceptions.py#L158-L162) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.transition_kind.name.lower`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TransitionHasNoOutcomeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L164-L165`](../../../../../cramph/src/cramph/exceptions.py#L164-L165) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownTransitionKindError`

**Source:** [`cramph/src/cramph/exceptions.py:L169-L183`](../../../../../cramph/src/cramph/exceptions.py#L169-L183) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when a node is asked for a transition of a kind it does not have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transition_kind` | `TransitionKind` | *(required)* | The kind that was asked for. |

#### `UnknownTransitionKindError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L179-L180`](../../../../../cramph/src/cramph/exceptions.py#L179-L180) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownTransitionKindError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L182-L183`](../../../../../cramph/src/cramph/exceptions.py#L182-L183) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CompositeNodeWithoutChildrenError`

**Source:** [`cramph/src/cramph/exceptions.py:L187-L196`](../../../../../cramph/src/cramph/exceptions.py#L187-L196) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Raised when a composite node that exists to hold child nodes is built without any.

#### `CompositeNodeWithoutChildrenError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L192-L193`](../../../../../cramph/src/cramph/exceptions.py#L192-L193) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CompositeNodeWithoutChildrenError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L195-L196`](../../../../../cramph/src/cramph/exceptions.py#L195-L196) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeNotBuiltError`

**Source:** [`cramph/src/cramph/exceptions.py:L200-L209`](../../../../../cramph/src/cramph/exceptions.py#L200-L209) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the build artifacts of a node are read before it has been built.

#### `NodeNotBuiltError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L205-L206`](../../../../../cramph/src/cramph/exceptions.py#L205-L206) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeNotBuiltError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L208-L209`](../../../../../cramph/src/cramph/exceptions.py#L208-L209) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CyclicNodeDependencyError`

**Source:** [`cramph/src/cramph/exceptions.py:L213-L228`](../../../../../cramph/src/cramph/exceptions.py#L213-L228) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when nodes depend on each other in a cycle, so no build order exists.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cycle` | `list[StatechartNode]` | *(required)* | The nodes forming the cycle, in the order in which they depend on each other. |

#### `CyclicNodeDependencyError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L223-L225`](../../../../../cramph/src/cramph/exceptions.py#L223-L225) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `' -> '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CyclicNodeDependencyError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L227-L228`](../../../../../cramph/src/cramph/exceptions.py#L227-L228) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TickDoesNotSettleError`

**Source:** [`cramph/src/cramph/exceptions.py:L232-L264`](../../../../../cramph/src/cramph/exceptions.py#L232-L264) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when passes through a statechart return it to a state it already had within
one tick, or still change it after the most passes one tick may take.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pass_limit` | `int` | *(required)* | The most passes that may change the statechart within one tick. |
| `passes_taken` | `int` | *(required)* | The passes that changed the statechart before the tick was stopped. |
| `unsettled_nodes` | `list[StatechartNode]` | *(required)* | The nodes whose state the last pass changed. |

#### `TickDoesNotSettleError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L253-L258`](../../../../../cramph/src/cramph/exceptions.py#L253-L258) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TickDoesNotSettleError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L260-L264`](../../../../../cramph/src/cramph/exceptions.py#L260-L264) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeNotFoundError`

**Source:** [`cramph/src/cramph/exceptions.py:L268-L282`](../../../../../cramph/src/cramph/exceptions.py#L268-L282) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 6 test

Raised when a node is looked up by name and the statechart has no such node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name that was looked up. |

#### `NodeNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L278-L279`](../../../../../cramph/src/cramph/exceptions.py#L278-L279) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L281-L282`](../../../../../cramph/src/cramph/exceptions.py#L281-L282) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeWithIdNotFoundError`

**Source:** [`cramph/src/cramph/exceptions.py:L286-L303`](../../../../../cramph/src/cramph/exceptions.py#L286-L303) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a node is looked up by its id and the statechart has no such node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_id` | `str` | *(required)* | The id that was looked up. |

#### `NodeWithIdNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L296-L297`](../../../../../cramph/src/cramph/exceptions.py#L296-L297) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeWithIdNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L299-L303`](../../../../../cramph/src/cramph/exceptions.py#L299-L303) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ReportedNodeNotInStatechartError`

**Source:** [`cramph/src/cramph/exceptions.py:L307-L328`](../../../../../cramph/src/cramph/exceptions.py#L307-L328) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a server reports the states of nodes a copy of its statechart does not
hold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_ids` | `list[str]` | *(required)* | The ids of the reported nodes the copy does not hold. |

#### `ReportedNodeNotInStatechartError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L318-L322`](../../../../../cramph/src/cramph/exceptions.py#L318-L322) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ReportedNodeNotInStatechartError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L324-L328`](../../../../../cramph/src/cramph/exceptions.py#L324-L328) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownConditionVariableError`

**Source:** [`cramph/src/cramph/exceptions.py:L332-L349`](../../../../../cramph/src/cramph/exceptions.py#L332-L349) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when a rendered condition names a variable that no node offers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable_name` | `str` | *(required)* | The name the rendered condition uses for the variable. |

#### `UnknownConditionVariableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L342-L343`](../../../../../cramph/src/cramph/exceptions.py#L342-L343) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownConditionVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L345-L349`](../../../../../cramph/src/cramph/exceptions.py#L345-L349) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedConditionSyntaxError`

**Source:** [`cramph/src/cramph/exceptions.py:L353-L372`](../../../../../cramph/src/cramph/exceptions.py#L353-L372) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a rendered condition contains syntax that has no meaning as a condition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unsupported_part` | `str` | *(required)* | The part of the rendered condition that is not supported. |

#### `UnsupportedConditionSyntaxError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L363-L366`](../../../../../cramph/src/cramph/exceptions.py#L363-L366) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedConditionSyntaxError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L368-L372`](../../../../../cramph/src/cramph/exceptions.py#L368-L372) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotInStatechartError`

**Source:** [`cramph/src/cramph/exceptions.py:L376-L391`](../../../../../cramph/src/cramph/exceptions.py#L376-L391) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 6 test

Raised when an operation that requires a surrounding statechart is performed on a
node that does not belong to one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the node that does not belong to a statechart. |

#### `NotInStatechartError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L387-L388`](../../../../../cramph/src/cramph/exceptions.py#L387-L388) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotInStatechartError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L390-L391`](../../../../../cramph/src/cramph/exceptions.py#L390-L391) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidConditionError`

**Source:** [`cramph/src/cramph/exceptions.py:L395-L420`](../../../../../cramph/src/cramph/exceptions.py#L395-L420) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Base class for errors raised when a condition is set to an unusable expression.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `TransitionCondition` | *(required)* | The condition that was about to be set. |
| `new_expression` | `Scalar` | *(required)* | The rejected expression. |

#### `InvalidConditionError.reason`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/exceptions.py:L410-L414`](../../../../../cramph/src/cramph/exceptions.py#L410-L414) (5 LOC)

```python
def reason(self) -> str
```

**Explanation:** Returns why the expression is not a valid condition.

**Returns:** `str`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.exceptions.InputNotExpressionError.reason`, `cramph.exceptions.SelfInStartConditionError.reason`, `cramph.exceptions.UnsupportedConditionVariableError.reason`, `cramph.exceptions.ConditionScopeError.reason`, `cramph.exceptions.TerminalNodeInConditionError.reason`
- Intra-package callers: `cramph/src/cramph/exceptions.py:417 (InvalidConditionError.error_message)`

#### `InvalidConditionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L416-L417`](../../../../../cramph/src/cramph/exceptions.py#L416-L417) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.reason`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidConditionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L419-L420`](../../../../../cramph/src/cramph/exceptions.py#L419-L420) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `cramph.exceptions.InputNotExpressionError.suggest_correction`, `cramph.exceptions.UnsupportedConditionVariableError.suggest_correction`, `cramph.exceptions.ConditionScopeError.suggest_correction`, `cramph.exceptions.TerminalNodeInConditionError.suggest_correction`

### Class `InputNotExpressionError`

**Source:** [`cramph/src/cramph/exceptions.py:L424-L433`](../../../../../cramph/src/cramph/exceptions.py#L424-L433) | **Bases:** `InvalidConditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a condition is set to something that is not a symbolic expression.

#### `InputNotExpressionError.reason`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L429-L430`](../../../../../cramph/src/cramph/exceptions.py#L429-L430) (2 LOC)

```python
def reason(self) -> str
```

**Explanation (Inherited from `cramph.exceptions.InvalidConditionError.reason`):** Returns why the expression is not a valid condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'Input is not an expression.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.exceptions.InvalidConditionError.reason) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.reason`

#### `InputNotExpressionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L432-L433`](../../../../../cramph/src/cramph/exceptions.py#L432-L433) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SelfInStartConditionError`

**Source:** [`cramph/src/cramph/exceptions.py:L437-L443`](../../../../../cramph/src/cramph/exceptions.py#L437-L443) | **Bases:** `InvalidConditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Raised when the start condition of a node references the node itself.

#### `SelfInStartConditionError.reason`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L442-L443`](../../../../../cramph/src/cramph/exceptions.py#L442-L443) (2 LOC)

```python
def reason(self) -> str
```

**Explanation (Inherited from `cramph.exceptions.InvalidConditionError.reason`):** Returns why the expression is not a valid condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'Start condition cannot contain the node itself.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.exceptions.InvalidConditionError.reason) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.reason`

### Class `UnsupportedConditionVariableError`

**Source:** [`cramph/src/cramph/exceptions.py:L447-L467`](../../../../../cramph/src/cramph/exceptions.py#L447-L467) | **Bases:** `InvalidConditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a condition contains a variable that is not a two-valued predicate of a
node, such as a node's observation, which may be unknown.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unsupported_variable` | `FloatVariable` | *(required)* | The variable in the condition that a transition may not read. |

#### `UnsupportedConditionVariableError.reason`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L458-L461`](../../../../../cramph/src/cramph/exceptions.py#L458-L461) (4 LOC)

```python
def reason(self) -> str
```

**Explanation (Inherited from `cramph.exceptions.InvalidConditionError.reason`):** Returns why the expression is not a valid condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `f'Contains "{self.unsupported_variable}", which a transition may not read.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.exceptions.InvalidConditionError.reason) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.reason`

#### `UnsupportedConditionVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L463-L467`](../../../../../cramph/src/cramph/exceptions.py#L463-L467) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConditionScopeError`

**Source:** [`cramph/src/cramph/exceptions.py:L471-L506`](../../../../../cramph/src/cramph/exceptions.py#L471-L506) | **Bases:** `InvalidConditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Raised when a condition references a node from a different scope level.

A condition may only reference the owning node itself or nodes sharing the same
parent.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dependency` | `StatechartNode` | *(required)* | The referenced node that lives in a different scope than the condition's owner. |

#### `ConditionScopeError.reason`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L484-L491`](../../../../../cramph/src/cramph/exceptions.py#L484-L491) (8 LOC)

```python
def reason(self) -> str
```

**Explanation (Inherited from `cramph.exceptions.InvalidConditionError.reason`):** Returns why the expression is not a valid condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `f'''References "{self.dependency.unique_name}" from scope "{dependency_scope}", but the condition's owner lives in scope "{owner_scope}". Conditions may only reference the node its`.

**Implementation Details:**
- Key calls: `self._scope_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.exceptions.InvalidConditionError.reason) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.reason`

#### `ConditionScopeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L493-L494`](../../../../../cramph/src/cramph/exceptions.py#L493-L494) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

#### `ConditionScopeError._scope_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/exceptions.py:L497-L506`](../../../../../cramph/src/cramph/exceptions.py#L497-L506) (10 LOC)

```python
@staticmethod
def _scope_name(*, node: StatechartNode) -> str
```

**Explanation:** Returns the name of the scope level that a node belongs to.

Top-level nodes are called "top level".

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/exceptions.py:485 (ConditionScopeError.reason)`, `cramph/src/cramph/exceptions.py:486 (ConditionScopeError.reason)`

### Class `TerminalNodeInConditionError`

**Source:** [`cramph/src/cramph/exceptions.py:L510-L530`](../../../../../cramph/src/cramph/exceptions.py#L510-L530) | **Bases:** `InvalidConditionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Raised when a condition references a node that ends the statechart.

Such a condition can never take effect, because the statechart is already over by
the time the referenced node is true.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `terminal_node` | `StatechartNode` | *(required)* | The referenced node that ends the statechart when its observation state turns true. |

#### `TerminalNodeInConditionError.reason`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L523-L527`](../../../../../cramph/src/cramph/exceptions.py#L523-L527) (5 LOC)

```python
def reason(self) -> str
```

**Explanation (Inherited from `cramph.exceptions.InvalidConditionError.reason`):** Returns why the expression is not a valid condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `f'References "{self.terminal_node.unique_name}", which ends the statechart when it turns true, so no transition can depend on it.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.exceptions.InvalidConditionError.reason) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.reason`

#### `TerminalNodeInConditionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L529-L530`](../../../../../cramph/src/cramph/exceptions.py#L529-L530) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.InvalidConditionError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingContextExtensionError`

**Source:** [`cramph/src/cramph/exceptions.py:L534-L548`](../../../../../cramph/src/cramph/exceptions.py#L534-L548) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a context extension is requested that was never added to the context.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_extension` | `type` | *(required)* | The type of the requested extension. |

#### `MissingContextExtensionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L544-L545`](../../../../../cramph/src/cramph/exceptions.py#L544-L545) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingContextExtensionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L547-L548`](../../../../../cramph/src/cramph/exceptions.py#L547-L548) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateContextExtensionError`

**Source:** [`cramph/src/cramph/exceptions.py:L552-L566`](../../../../../cramph/src/cramph/exceptions.py#L552-L566) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when an extension is added to a context that already holds one of that type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `extension_type` | `type` | *(required)* | The type of the extension that is already present. |

#### `DuplicateContextExtensionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L562-L563`](../../../../../cramph/src/cramph/exceptions.py#L562-L563) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateContextExtensionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L565-L566`](../../../../../cramph/src/cramph/exceptions.py#L565-L566) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousContextExtensionError`

**Source:** [`cramph/src/cramph/exceptions.py:L570-L596`](../../../../../cramph/src/cramph/exceptions.py#L570-L596) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a context extension is requested by a type that several extensions of
the context are instances of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `requested_type` | `type[ContextExtension]` | *(required)* | The type of the requested extension. |
| `matching_extensions` | `list[ContextExtension]` | *(required)* | The extensions that are instances of `requested_type`. |

#### `AmbiguousContextExtensionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L586-L593`](../../../../../cramph/src/cramph/exceptions.py#L586-L593) (8 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousContextExtensionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L595-L596`](../../../../../cramph/src/cramph/exceptions.py#L595-L596) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodesMissingContextExtensionsError`

**Source:** [`cramph/src/cramph/exceptions.py:L600-L623`](../../../../../cramph/src/cramph/exceptions.py#L600-L623) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 16 test

Raised when a statechart compiles nodes that require context extensions its context
does not hold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes_by_missing_extension` | `dict[type[ContextExtension], list[StatechartNode]]` | *(required)* | The nodes requiring each missing extension type. |

#### `NodesMissingContextExtensionsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L611-L617`](../../../../../cramph/src/cramph/exceptions.py#L611-L617) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `'; '.join`, `', '.join`, `self.nodes_by_missing_extension.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodesMissingContextExtensionsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L619-L623`](../../../../../cramph/src/cramph/exceptions.py#L619-L623) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonPositiveRealTimeFactorError`

**Source:** [`cramph/src/cramph/exceptions.py:L627-L641`](../../../../../cramph/src/cramph/exceptions.py#L627-L641) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a simulation is configured to run at a non positive speed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `real_time_factor` | `float` | *(required)* | The rejected factor. |

#### `NonPositiveRealTimeFactorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L637-L638`](../../../../../cramph/src/cramph/exceptions.py#L637-L638) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonPositiveRealTimeFactorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L640-L641`](../../../../../cramph/src/cramph/exceptions.py#L640-L641) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TickDurationUnknownError`

**Source:** [`cramph/src/cramph/exceptions.py:L645-L655`](../../../../../cramph/src/cramph/exceptions.py#L645-L655) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Raised when something needs to know how long a tick lasts, but the context does not
say.

#### `TickDurationUnknownError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L651-L652`](../../../../../cramph/src/cramph/exceptions.py#L651-L652) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TickDurationUnknownError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L654-L655`](../../../../../cramph/src/cramph/exceptions.py#L654-L655) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConflictingTickDurationError`

**Source:** [`cramph/src/cramph/exceptions.py:L659-L681`](../../../../../cramph/src/cramph/exceptions.py#L659-L681) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a context is told a tick lasts a different time than it already knows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tick_duration` | `float` | *(required)* | How many seconds one tick lasts according to the context. |
| `requested_tick_duration` | `float` | *(required)* | How many seconds one tick was requested to last. |

#### `ConflictingTickDurationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L674-L678`](../../../../../cramph/src/cramph/exceptions.py#L674-L678) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConflictingTickDurationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L680-L681`](../../../../../cramph/src/cramph/exceptions.py#L680-L681) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TickLimitReachedError`

**Source:** [`cramph/src/cramph/exceptions.py:L685-L702`](../../../../../cramph/src/cramph/exceptions.py#L685-L702) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 9 test

Raised when a statechart has not ended after the most ticks it was given.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tick_limit` | `int` | *(required)* | How many ticks the statechart was given to end. |

#### `TickLimitReachedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L695-L696`](../../../../../cramph/src/cramph/exceptions.py#L695-L696) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TickLimitReachedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L698-L702`](../../../../../cramph/src/cramph/exceptions.py#L698-L702) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingExecutorExtensionError`

**Source:** [`cramph/src/cramph/exceptions.py:L706-L720`](../../../../../cramph/src/cramph/exceptions.py#L706-L720) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Raised when an executor extension is requested that the executor was not given.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_extension` | `type` | *(required)* | The type of the requested extension. |

#### `MissingExecutorExtensionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L716-L717`](../../../../../cramph/src/cramph/exceptions.py#L716-L717) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingExecutorExtensionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L719-L720`](../../../../../cramph/src/cramph/exceptions.py#L719-L720) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StatechartOfDifferentContextError`

**Source:** [`cramph/src/cramph/exceptions.py:L724-L734`](../../../../../cramph/src/cramph/exceptions.py#L724-L734) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when an executor is handed a statechart that was built in a context other
than its own.

#### `StatechartOfDifferentContextError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L730-L731`](../../../../../cramph/src/cramph/exceptions.py#L730-L731) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StatechartOfDifferentContextError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L733-L734`](../../../../../cramph/src/cramph/exceptions.py#L733-L734) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoChildChooserForNodeError`

**Source:** [`cramph/src/cramph/exceptions.py:L738-L765`](../../../../../cramph/src/cramph/exceptions.py#L738-L765) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node choosing its child finds no chooser of its kind of node in its
context.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `CompositeNodeChoosingItsChild` | *(required)* | The node that asked for its child. |
| `choosers` | `list[ChildChooser]` | *(required)* | The choosers the context holds. |

#### `NoChildChooserForNodeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L754-L759`](../../../../../cramph/src/cramph/exceptions.py#L754-L759) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `' or '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoChildChooserForNodeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L761-L765`](../../../../../cramph/src/cramph/exceptions.py#L761-L765) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SeveralChildChoosersForNodeError`

**Source:** [`cramph/src/cramph/exceptions.py:L769-L795`](../../../../../cramph/src/cramph/exceptions.py#L769-L795) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node choosing its child finds more than one chooser for the most
specific kind of node it is of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `CompositeNodeChoosingItsChild` | *(required)* | The node that asked for its child. |
| `choosers` | `list[ChildChooser]` | *(required)* | The equally specific choosers for the node. |

#### `SeveralChildChoosersForNodeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L785-L789`](../../../../../cramph/src/cramph/exceptions.py#L785-L789) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`, `', '.join`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SeveralChildChoosersForNodeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L791-L795`](../../../../../cramph/src/cramph/exceptions.py#L791-L795) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StatechartAlreadyCompiledError`

**Source:** [`cramph/src/cramph/exceptions.py:L799-L812`](../../../../../cramph/src/cramph/exceptions.py#L799-L812) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 13 test

Raised when a compiled part of a statechart is changed: a node is removed, or a node
is added as the child of a composite node that is compiled already.

#### `StatechartAlreadyCompiledError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L805-L806`](../../../../../cramph/src/cramph/exceptions.py#L805-L806) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StatechartAlreadyCompiledError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L808-L812`](../../../../../cramph/src/cramph/exceptions.py#L808-L812) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PrerequisiteNotExpandedError`

**Source:** [`cramph/src/cramph/exceptions.py:L816-L836`](../../../../../cramph/src/cramph/exceptions.py#L816-L836) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a composite node joins a statechart before a composite node it reads
while expanding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `prerequisite` | `StatechartNode` | *(required)* | The composite node that has not joined the statechart yet. |

#### `PrerequisiteNotExpandedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L827-L831`](../../../../../cramph/src/cramph/exceptions.py#L827-L831) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PrerequisiteNotExpandedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L833-L836`](../../../../../cramph/src/cramph/exceptions.py#L833-L836) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeIsNotAChildError`

**Source:** [`cramph/src/cramph/exceptions.py:L840-L854`](../../../../../cramph/src/cramph/exceptions.py#L840-L854) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a composite node is asked about a node that is not its child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `StatechartNode` | *(required)* | The node that is not a child of the composite node. |

#### `NodeIsNotAChildError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L850-L851`](../../../../../cramph/src/cramph/exceptions.py#L850-L851) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeIsNotAChildError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L853-L854`](../../../../../cramph/src/cramph/exceptions.py#L853-L854) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeAlreadyAChildError`

**Source:** [`cramph/src/cramph/exceptions.py:L858-L872`](../../../../../cramph/src/cramph/exceptions.py#L858-L872) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a composite node is handed a node that is its child already.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child` | `StatechartNode` | *(required)* | The node that is a child of the composite node already. |

#### `NodeAlreadyAChildError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L868-L869`](../../../../../cramph/src/cramph/exceptions.py#L868-L869) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeAlreadyAChildError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L871-L872`](../../../../../cramph/src/cramph/exceptions.py#L871-L872) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoControlStructureNodeAboveError`

**Source:** [`cramph/src/cramph/exceptions.py:L876-L889`](../../../../../cramph/src/cramph/exceptions.py#L876-L889) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the closest control structure node above a node is asked for, but there
is none, which leaves nothing that could hold a neighbour of it.

#### `NoControlStructureNodeAboveError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L882-L883`](../../../../../cramph/src/cramph/exceptions.py#L882-L883) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoControlStructureNodeAboveError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L885-L889`](../../../../../cramph/src/cramph/exceptions.py#L885-L889) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotHeldByControlStructureNodeError`

**Source:** [`cramph/src/cramph/exceptions.py:L893-L914`](../../../../../cramph/src/cramph/exceptions.py#L893-L914) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node is to be replaced whose parent is not a control structure node,
which leaves nothing that could run another node in its place.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `StatechartNode` | *(required)* | The parent of the node. |

#### `NotHeldByControlStructureNodeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L904-L908`](../../../../../cramph/src/cramph/exceptions.py#L904-L908) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotHeldByControlStructureNodeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L910-L914`](../../../../../cramph/src/cramph/exceptions.py#L910-L914) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ChildrenOwnedByAnotherFrameworkError`

**Source:** [`cramph/src/cramph/exceptions.py:L918-L949`](../../../../../cramph/src/cramph/exceptions.py#L918-L949) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when a framework changes the children of a composite node whose children
another framework owns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_name` | `str` | *(required)* | The name of the composite node. |
| `structure_owner` | `Framework` | *(required)* | The framework that owns the children of the node. |
| `framework` | `Framework` | *(required)* | The framework that tried to change them. |

#### `ChildrenOwnedByAnotherFrameworkError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L939-L943`](../../../../../cramph/src/cramph/exceptions.py#L939-L943) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ChildrenOwnedByAnotherFrameworkError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L945-L949`](../../../../../cramph/src/cramph/exceptions.py#L945-L949) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TerminalNodeTickedByAFrameworkError`

**Source:** [`cramph/src/cramph/exceptions.py:L953-L979`](../../../../../cramph/src/cramph/exceptions.py#L953-L979) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node that ends or cancels the statechart names a framework that ticks
it, since every framework has to end its statechart through it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_name` | `str` | *(required)* | The name of the terminal node. |
| `ticking_framework` | `Framework` | *(required)* | The framework the node names. |

#### `TerminalNodeTickedByAFrameworkError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L969-L973`](../../../../../cramph/src/cramph/exceptions.py#L969-L973) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TerminalNodeTickedByAFrameworkError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L975-L979`](../../../../../cramph/src/cramph/exceptions.py#L975-L979) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RemovedNodeStillReferencedError`

**Source:** [`cramph/src/cramph/exceptions.py:L983-L1009`](../../../../../cramph/src/cramph/exceptions.py#L983-L1009) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node is removed from a statechart while a node that stays still refers
to it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `removed_node` | `StatechartNode` | *(required)* | The node that was about to be removed. |
| `referencing_node` | `StatechartNode` | *(required)* | The node that stays and still refers to `removed_node`. |

#### `RemovedNodeStillReferencedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L999-L1003`](../../../../../cramph/src/cramph/exceptions.py#L999-L1003) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RemovedNodeStillReferencedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1005-L1009`](../../../../../cramph/src/cramph/exceptions.py#L1005-L1009) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StatechartBrokenByFailedModificationError`

**Source:** [`cramph/src/cramph/exceptions.py:L1013-L1037`](../../../../../cramph/src/cramph/exceptions.py#L1013-L1037) | **Bases:** `StatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 9 test

Raised when a statechart is used after a
`cramph.statechart.Statechart.modify` block of it raised once it had changed
the structure, which left the statechart half changed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modification_error` | `BaseException` | *(required)* | The error the block raised. |

#### `StatechartBrokenByFailedModificationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1025-L1031`](../../../../../cramph/src/cramph/exceptions.py#L1025-L1031) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StatechartBrokenByFailedModificationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1033-L1037`](../../../../../cramph/src/cramph/exceptions.py#L1033-L1037) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NodeStateVariableNotSerializableError`

**Source:** [`cramph/src/cramph/exceptions.py:L1041-L1059`](../../../../../cramph/src/cramph/exceptions.py#L1041-L1059) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node state variable is serialized to JSON, which has no way to refer
to the node the variable belongs to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `NodeStateVariable` | *(required)* | The variable that was serialized. |

#### `NodeStateVariableNotSerializableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1052-L1056`](../../../../../cramph/src/cramph/exceptions.py#L1052-L1056) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NodeStateVariableNotSerializableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1058-L1059`](../../../../../cramph/src/cramph/exceptions.py#L1058-L1059) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ExecutionFailure`

**Source:** [`cramph/src/cramph/exceptions.py:L1066-L1078`](../../../../../cramph/src/cramph/exceptions.py#L1066-L1078) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Raised when a statechart was run but did not reach its goal, as opposed to an error
in how it was built.

Whoever runs a statechart can recover from it, for example by trying something else.

#### `ExecutionFailure.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1074-L1075`](../../../../../cramph/src/cramph/exceptions.py#L1074-L1075) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `coraplex.exceptions.MotionDidNotFinish.error_message`, `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.error_message`, `coraplex.plans.failures.PlanFailure.error_message`, `coraplex.plans.failures.MotionMadeNoProgress.error_message`, `coraplex.plans.failures.MotionExceededSimulationTimeLimit.error_message`, `coraplex.plans.failures.MotionViolatedCollisionAvoidance.error_message`, `coraplex.plans.failures.MotionWasInfeasible.error_message`, `coraplex.plans.failures.EmptyUnderspecified.error_message` (+9 more)

#### `ExecutionFailure.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1077-L1078`](../../../../../cramph/src/cramph/exceptions.py#L1077-L1078) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `coraplex.exceptions.MotionDidNotFinish.suggest_correction`, `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.suggest_correction`, `coraplex.plans.failures.PlanFailure.suggest_correction`, `coraplex.plans.failures.MotionMadeNoProgress.suggest_correction`, `coraplex.plans.failures.MotionExceededSimulationTimeLimit.suggest_correction`, `coraplex.plans.failures.MotionViolatedCollisionAvoidance.suggest_correction`, `coraplex.plans.failures.MotionWasInfeasible.suggest_correction`, `coraplex.plans.failures.EmptyUnderspecified.suggest_correction` (+8 more)

### Class `RepetitionsExhausted`

**Source:** [`cramph/src/cramph/exceptions.py:L1082-L1107`](../../../../../cramph/src/cramph/exceptions.py#L1082-L1107) | **Bases:** `ExecutionFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Raised when a repeating node ran out of attempts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repeated_node` | `StatechartNode` | *(required)* | The node that never succeeded. |
| `maximum_repetitions` | `int` | *(required)* | How many attempts were allowed. |

#### `RepetitionsExhausted.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1097-L1101`](../../../../../cramph/src/cramph/exceptions.py#L1097-L1101) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RepetitionsExhausted.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1103-L1107`](../../../../../cramph/src/cramph/exceptions.py#L1103-L1107) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CancelledByNode`

**Source:** [`cramph/src/cramph/exceptions.py:L1111-L1123`](../../../../../cramph/src/cramph/exceptions.py#L1111-L1123) | **Bases:** `ExecutionFailure`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a `cramph.node.CancelStatechart` given no exception of its own
ends the statechart because of the node it watches.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node whose outcome cancelled the statechart. |

#### `CancelledByNode.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1122-L1123`](../../../../../cramph/src/cramph/exceptions.py#L1122-L1123) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CancelledByNodeReachingItsGoal`

**Source:** [`cramph/src/cramph/exceptions.py:L1127-L1133`](../../../../../cramph/src/cramph/exceptions.py#L1127-L1133) | **Bases:** `CancelledByNode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the watched node observed True or succeeded.

#### `CancelledByNodeReachingItsGoal.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1132-L1133`](../../../../../cramph/src/cramph/exceptions.py#L1132-L1133) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `CancelledByNodeFailing`

**Source:** [`cramph/src/cramph/exceptions.py:L1137-L1143`](../../../../../cramph/src/cramph/exceptions.py#L1137-L1143) | **Bases:** `CancelledByNode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the watched node failed.

#### `CancelledByNodeFailing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1142-L1143`](../../../../../cramph/src/cramph/exceptions.py#L1142-L1143) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `PlanCancelled`

**Source:** [`cramph/src/cramph/exceptions.py:L1147-L1164`](../../../../../cramph/src/cramph/exceptions.py#L1147-L1164) | **Bases:** `ExecutionFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 11 test

Raised when a monitor cancelled the part of a plan it was watching.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `monitor` | `StatechartNode` | *(required)* | The monitor that cancelled the plan. |

#### `PlanCancelled.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1157-L1158`](../../../../../cramph/src/cramph/exceptions.py#L1157-L1158) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PlanCancelled.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1160-L1164`](../../../../../cramph/src/cramph/exceptions.py#L1160-L1164) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RvizUnavailableError`

**Source:** [`cramph/src/cramph/exceptions.py:L1171-L1182`](../../../../../cramph/src/cramph/exceptions.py#L1171-L1182) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the world is to be shown in RViz without ROS installed.

#### `RvizUnavailableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1176-L1177`](../../../../../cramph/src/cramph/exceptions.py#L1176-L1177) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RvizUnavailableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/exceptions.py:L1179-L1182`](../../../../../cramph/src/cramph/exceptions.py#L1179-L1182) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
