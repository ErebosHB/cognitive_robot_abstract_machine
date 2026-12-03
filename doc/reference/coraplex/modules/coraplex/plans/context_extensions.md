[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.plans.context_extensions`

- **Source:** [`coraplex/src/coraplex/plans/context_extensions.py`](../../../../../../coraplex/src/coraplex/plans/context_extensions.py) (73 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `cramph` `ContextExtension` dataclasses attached to a `StatechartContext` so plan nodes can read robot and grounding settings during expansion and runtime. `RobotAccess` supplies the performing `AbstractRobot` and resolves `controlled_root` to either the world root (for full-body-controlled mobile bases) or the robot's own root link so Cartesian goals choose a stationary reference frame. `StatementGrounding` configures how underspecified `StatementNode` instances are grounded via a `QueryBackend` (defaulting to `EntityQueryLanguageGenerativeBackend`), a default `candidates_to_try` budget (50), and a deterministic `sampling_seed`.

## Contents

- **Classes:** [`RobotAccess`](#class-robotaccess) (1 methods), [`StatementGrounding`](#class-statementgrounding) (0 methods)

## Classes

### Class `RobotAccess`

**Source:** [`coraplex/src/coraplex/plans/context_extensions.py:L21-L44`](../../../../../../coraplex/src/coraplex/plans/context_extensions.py#L21-L44) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 19 test

Gives the nodes of a statechart the robot that performs the plan.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | *(required)* | The robot performing the plan. |

#### `RobotAccess.controlled_root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/context_extensions.py:L32-L44`](../../../../../../coraplex/src/coraplex/plans/context_extensions.py#L32-L44) (13 LOC)

```python
@property
def controlled_root(self) -> KinematicStructureEntity
```

**Explanation:** Computes and returns the `controlled_root` value via `isinstance`.

**Returns:** `KinematicStructureEntity` — The topmost entity the robot may move, which a Cartesian goal is expressed relative to. Driving the base while manipulating moves the robot relative to the world, so the world root is the only frame that holds still then; otherwise the robot's own root does.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/base.py:129 (Action.controlled_root)`
- Test references: `test/coraplex_test/conftest.py:253 (tool_center_point_goal)`, `test/coraplex_test/test_dataclasses/test_context_extensions.py:49 (test_controlled_root_is_the_robot_when_the_base_stands_still)`, `test/coraplex_test/test_dataclasses/test_context_extensions.py:64 (test_controlled_root_is_the_world_when_the_base_may_drive)`

### Class `StatementGrounding`

**Source:** [`coraplex/src/coraplex/plans/context_extensions.py:L48-L73`](../../../../../../coraplex/src/coraplex/plans/context_extensions.py#L48-L73) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 12 test

How the underspecified statements of a plan are grounded into actions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query_backend` | `QueryBackend` | `field(default_factory=EntityQueryLanguageGenerativeBackend)` | The backend answering the underspecified statements.  Defaults to the deterministic generative backend, since underspecified actions are constructed (generated). |
| `candidates_to_try` | `int` | `50` | How many candidates an underspecified step tries before giving up, unless the step has a limit of its own. |
| `sampling_seed` | `int \| None` | `0` | Seed for the locations the plan's actions sample, so a run repeats; `None` samples afresh each run. |

*No methods defined directly on this class (pure data/enum/marker class).*
