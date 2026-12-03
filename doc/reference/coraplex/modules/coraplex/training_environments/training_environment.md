[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.training_environments.training_environment`

- **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py) (313 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (7 active, 1 test-only, 1 unreferenced)

## Overview

Implements episodic data-generation environments (`TrainingEpisode`, generic `TrainingEnvironment[TrainedAction]`, and `MoveToReachTrainingEnvironment`) for learning probabilistic action parameterizations with `krrood`'s `ProbabilisticBackend` and `ProbabilisticCircuit`. Each episode constructs an isolated PR2 world, defines an underspecified `MoveToReach` EQL query backed by either a default factorized Gaussian or a JSON-loaded `ProbabilisticCircuit`, runs `KinematicallySimulatedPlanExecutor`, and collects all grounded candidate variants tried.

> **Module docstring:** Environments that generate the data an action's parametrization is learned from.

## Contents

- **Classes:** [`TrainingEpisode`](#class-trainingepisode) (0 methods), [`TrainingEnvironment`](#class-trainingenvironment) (5 methods), [`MoveToReachTrainingEnvironment`](#class-movetoreachtrainingenvironment) (4 methods)

## Classes

### Class `TrainingEpisode`

**Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L59-L73`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L59-L73) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The underspecified action one episode of training executes, and the executor
executing it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action` | `StatementNode` | *(required)* | The underspecified action whose grounded variants the episode tries. |
| `executor` | `KinematicallySimulatedPlanExecutor` | *(required)* | The executor running the action in the world built for the episode. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrainingEnvironment`

**Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L77-L169`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L77-L169) | **Bases:** `Generic[TrainedAction]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A training environment for generating data for the parameterization of the actions
of the type it binds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executed_plans` | `list[StatechartNode]` | `field(default_factory=list)` | The executed plans during training. |
| `tried_actions` | `list[Action]` | `field(default_factory=list)` | Every action the executed plans tried, whether it succeeded or not. |
| `visualize` | `bool` | `False` | Rather create a visualization of the executed plans or not. |

#### `TrainingEnvironment.action_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L99-L103`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L99-L103) (5 LOC)

```python
@property
def action_type(self) -> type[TrainedAction]
```

**Explanation:** Read-only property returning `type(self).get_type_of_generic_parameter(parameter=TrainedAction)`.

**Returns:** `type[TrainedAction]` — The type of action that is trained.

**Implementation Details:**
- Key calls: `type(self).get_type_of_generic_parameter`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:282 (MoveToReachTrainingEnvironment.setup_backend)`, `coraplex/src/coraplex/training_environments/training_environment.py:312 (MoveToReachTrainingEnvironment.setup_backend_from_path)`

#### `TrainingEnvironment.setup_world`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L106-L109`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L106-L109) (4 LOC)

```python
@abstractmethod
def setup_world(self, *kwargs) -> World
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `*kwargs`

**Returns:** `World` — A world containing everything thats needed for training, including the robot.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `coraplex.training_environments.training_environment.MoveToReachTrainingEnvironment.setup_world`

#### `TrainingEnvironment.setup_episode`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L112-L119`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L112-L119) (8 LOC)

```python
@abstractmethod
def setup_episode(self, *, limit: int=10, **kwargs: Any) -> TrainingEpisode
```

**Explanation:** Create an underspecified action, in a world of its own, whose grounded variants
the episode tries.

**Parameters:**
- `limit`: `int` = `10` — The maximum number of actions that should be executed.
- `**kwargs`: `Any`

**Returns:** `TrainingEpisode` — The action and the executor executing it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.training_environments.training_environment.MoveToReachTrainingEnvironment.setup_episode`
- Intra-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:141 (TrainingEnvironment.generate_episode)`

#### `TrainingEnvironment.generate_episodes`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L121-L132`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L121-L132) (12 LOC)

```python
def generate_episodes(self, *, number_of_actions: int=10) -> None
```

**Explanation:** Generate episodes until `number_of_actions` have been executed.

**Parameters:**
- `number_of_actions`: `int` = `10` — The number of action executions that should be generated.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.generate_episode`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/test_training_environments.py:23 (test_move_to_reach)`

#### `TrainingEnvironment.generate_episode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L134-L169`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L134-L169) (36 LOC)

```python
def generate_episode(self, *, limit: int) -> int
```

**Explanation:** Executes one training episode up to `limit` candidate attempts: calls `self.setup_episode(limit=limit)`, optionally starts a `VizMarkerPublisher` when `self.visualize` is enabled, wraps `episode.action` in a `Statechart`, compiles and executes it (swallowing `EmptyUnderspecified` when no candidate succeeds), records the executed `StatementNode` and all `episode.action.grounded_nodes` in `self.executed_plans` and `self.tried_actions`, tears down visualization, and returns the count of grounded variants tried.

**Contract (Docstring):** Generate a single episode.

**Parameters:**
- `limit`: `int` — The maximum number of actions that should be executed.

**Returns:** `int` — The number of actions executed in the episode.

**Implementation Details:**
- Key calls: `pub.stop`, `pub.remove_from_world`, `len`, `self.tried_actions.extend`, `self.executed_plans.append`, `executor.compile`, `executor.execute`, `statechart.add_node`, `Statechart`, `VizMarkerPublisher` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:131 (TrainingEnvironment.generate_episodes)`

### Class `MoveToReachTrainingEnvironment`

**Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L173-L313`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L173-L313) | **Bases:** `TrainingEnvironment[MoveToReach]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Training environment for MoveToReach actions in an empty world using the PR2.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model_path` | `Path \| None` | `None` | Path to a model file that should be used for the action.  Creates a default model when this is None. |

#### `MoveToReachTrainingEnvironment.setup_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L185-L210`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L185-L210) (26 LOC)

```python
def setup_world(self, **kwargs) -> World
```

**Explanation:** Creates a clean training `World` containing a PR2 robot loaded from `iai_pr2_description`, annotated via `PR2.from_world`, and mounted on a `map -> odom_combined (Connection6DoF) -> base (OmniDrive)` root chain with hardware interfaces enabled on the `OmniDrive` active DoFs.

**Parameters:**
- `**kwargs`

**Returns:** `World` — A world containing everything thats needed for training, including the robot.

**Implementation Details:**
- Key calls: `world_with_urdf.modify_world`, `Body`, `PrefixedName`, `Connection6DoF.create_with_dofs`, `world_with_urdf.add_connection`, `OmniDrive.create_with_dofs`, `world_with_urdf.set_dofs_has_hardware_interface`, `PR2.from_world`, `urdf_parser.create_world`, `URDFParser.from_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `coraplex.training_environments.training_environment.TrainingEnvironment.setup_world`
- Intra-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:214 (MoveToReachTrainingEnvironment.setup_episode)`

#### `MoveToReachTrainingEnvironment.setup_episode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L212-L255`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L212-L255) (44 LOC)

```python
def setup_episode(self, *, limit: int=10, **kwargs: Any) -> TrainingEpisode
```

**Explanation:** Constructs one `MoveToReach` training episode by spawning a fresh PR2 world, defining an underspecified `a(MoveToReach)` EQL match with wildcard `Pose2D` offset, `hip_rotation`, and `Arm` variable limited to `limit` candidates, initializing a `ProbabilisticBackend` (from `self.model_path` or default priors), and returning a `TrainingEpisode` paired with a `KinematicallySimulatedPlanExecutor`.

**Inherited Contract (`coraplex.training_environments.training_environment.TrainingEnvironment.setup_episode`):** Create an underspecified action, in a world of its own, whose grounded variants
the episode tries.

**Parameters:**
- `limit`: `int` = `10` — The maximum number of actions that should be executed.
- `**kwargs`: `Any`

**Returns:** `TrainingEpisode` — The action and the executor executing it.

**Implementation Details:**
- Key calls: `TrainingEpisode`, `StatementNode`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `StatementGrounding`, `self.setup_backend_from_path`, `self.setup_backend`, `move_to_reach.limit`, `a(MoveToReach)` (+7 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.training_environments.training_environment.TrainingEnvironment.setup_episode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.training_environments.training_environment.TrainingEnvironment.setup_episode`

#### `MoveToReachTrainingEnvironment.setup_backend`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L257-L283`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L257-L283) (27 LOC)

```python
def setup_backend(self, *, underspecified_action: Match) -> ProbabilisticBackend
```

**Explanation:** Creates a default `ProbabilisticBackend` for `underspecified_action` by extracting its `UnderspecifiedParameters`, building a `fully_factorized` Gaussian prior with variances `0.5` for `robot_x` and `robot_y` and `0.1` for `hip_rotation`, and registering it under `self.action_type` in a `DictRegistry`.

**Contract (Docstring):** Create a backend containing the best guesses as distribution for this action in
this environment.

**Parameters:**
- `underspecified_action`: `Match` — The underspecified action to create a backend for.

**Returns:** `ProbabilisticBackend` — The probabilistic backend

**Implementation Details:**
- Key calls: `ProbabilisticBackend`, `DictRegistry`, `fully_factorized`, `parameters.variables.values`, `parameters.variable_of`, `UnderspecifiedParameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:241 (MoveToReachTrainingEnvironment.setup_episode)`

#### `MoveToReachTrainingEnvironment.setup_backend_from_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/training_environments/training_environment.py:L285-L313`](../../../../../../coraplex/src/coraplex/training_environments/training_environment.py#L285-L313) (29 LOC)

```python
def setup_backend_from_path(self, *, underspecified_action: Match) -> ProbabilisticBackend
```

**Explanation:** Loads a persisted `ProbabilisticCircuit` from `self.model_path` via `from_json`, identifies any `UnderspecifiedParameters` variables absent from `distribution.variables`, multiplies in a `fully_factorized` distribution over those missing variables via `multiply_distributions`, and returns a `ProbabilisticBackend` backed by a `DictRegistry`.

**Contract (Docstring):** Setup a backend from a model file.

Adds the variables of the action to the loaded model if they don't exist.

**Parameters:**
- `underspecified_action`: `Match` — The action to load the model for.

**Returns:** `ProbabilisticBackend` — The probabilistic backend.

**Implementation Details:**
- Key calls: `ProbabilisticBackend`, `DictRegistry`, `multiply_distributions`, `fully_factorized`, `set`, `parameters.variables.values`, `UnderspecifiedParameters`, `open`, `from_json`, `json.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:237 (MoveToReachTrainingEnvironment.setup_episode)`
