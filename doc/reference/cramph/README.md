[Master Index](../README.md)

# `cramph` — Generic Statechart Engine

## 1. Overview & Role in CRAM

`cramph` is CRAM's domain-agnostic reactive statechart engine. It provides the shared execution substrate for composing modular behaviors out of stateful nodes whose life cycles evolve synchronously on discrete ticks:

- **Reactive node state machines**: every `StatechartNode` maintains a six-state life cycle and a trinary observation (`TRUE`, `FALSE`, `UNKNOWN`), driven by two-valued symbolic transition conditions.
- **Symbolic fixed-point compilation**: `StatechartCompiler` and `CompiledTick` compile an entire statechart's observation expressions and life-cycle transition equations into a single `krrood.symbolic_math.CompiledFunction` bound directly to zero-copy NumPy state views, iterating passes until convergence on each tick.
- **Composable plan language**: `cramph.composites` supplies reusable control structures (`Sequence`, `Parallel`, `TryInOrder`, `TryAll`, `RepeatUntil`), monitor-guarded wrappers (`PausedWhileTrue`, `PausedUntilTrue`, `StoppedWhenTrue`, `CancelledWhenTrue`), reactive failure recovery (`HandledOnFailure`, `FailureHandlingNode`), and runtime child selection (`CompositeNodeChoosingItsChild`, `StatementNode` for lazy `krrood.entity_query_language` grounding).
- **Cross-framework ownership & synchronization**: `cramph` tags nodes with their owning `Framework` (`CORAPLEX`, `GISKARDPY`, `ROBOKUDO`, `SEGMIND`), supports stand-in JSON serialization so processes never import foreign frameworks, and records structured deltas (`StatechartChangeBlock`) plus sequenced state streams (`ReportedNodeStates`) via `krrood_synchronization`.
- **Causal introspection, persistence & plotting**: built-in execution history (`StateHistory`, `StatechartRuns`), causal-edge extraction (`ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`), ORM persistence (`StatechartMapping`), Graphviz diagrams, Matplotlib Gantt charts, interactive graph viewers, world visualizations (RViz/Rerun), and a standalone ROS 2 + PyQt5 inspector GUI.

### Architectural Isolation

Among CRAM workspace packages, `cramph` depends **only** on `krrood`, `krrood_synchronization`, and `semantic_digital_twin`. It contains zero motion-control, QP, planning, or perception code—`giskardpy`, `coraplex`, `robokudo`, and `segmind` all build *on top* of `cramph`. ROS 2 is kept strictly as a soft dependency: only `cramph/src/cramph/plotters/statechart_inspector.py` imports ROS packages unconditionally, and `cramph/src/cramph/visualization.py` soft-imports RViz publishers on demand.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TB
    subgraph CoreGraph ["Core Graph & Context"]
        CTX["StatechartContext & ContextExtension"]
        NODE["StatechartNode / CompositeNode / TerminalNode"]
        SC["Statechart & StatechartModification"]
        STATE["LifeCycleState / ObservationState / LastObservationState"]
        CTX --> SC
        NODE --> SC
        SC --> STATE
    end

    subgraph Compilation ["Symbolic Compilation & Execution"]
        COMP["StatechartCompiler & RecompileCallback"]
        TICK["CompiledTick (Fixed-Point Pass Engine)"]
        EXEC["Executor / StatechartExecutor & Pacers"]
        EXT["ExecutorExtension / TickingExecutorExtension"]
        SC --> COMP
        COMP --> TICK
        EXEC --> SC
        EXEC --> COMP
        EXT --> EXEC
    end

    subgraph PlanLib ["Plan Language, Monitors & Recovery"]
        CTRL["Composites (Sequence, Parallel, TryInOrder, TryAll, RepeatUntil)"]
        MONW["Monitored Wrappers (Paused*, StoppedWhenTrue, CancelledWhenTrue)"]
        CHOOSE["Dynamic Choice (CompositeNodeChoosingItsChild, StatementNode, ChildChooser)"]
        FAIL["Failure Handling (HandledOnFailure, FailureHandlingNode, LimitedRecovery)"]
        MON["Generic Monitors, ThreadedNode, MoveBranch"]
        CTRL --> NODE
        MONW --> NODE
        CHOOSE --> NODE
        FAIL --> NODE
        MON --> NODE
    end

    subgraph SyncIntro ["Synchronization, Causal Analysis & Visualization"]
        HIST["StateHistory & StatechartRuns"]
        CAUSAL["Causal Edges (Containment, Condition, WorldState) & WorldAccess"]
        DELTA["StatechartChangeBlock & StructureChangeRecorder"]
        SYNC["ReportedStatechart / NodeStatesPublisher & Receiver"]
        PLOT["Plotters (Graphviz, Gantt, Interactive, Statechart Inspector)"]
        ORM["ORM Persistence (StatechartMapping)"]
        SC --> HIST
        SC --> DELTA
        HIST --> CAUSAL
        DELTA --> SYNC
        SYNC --> PLOT
        HIST --> PLOT
        SC --> ORM
    end

    subgraph Consumers ["Downstream CRAM Frameworks"]
        GISK["giskardpy (Motion Tasks, QP, ROS Server/Client)"]
        CORA["coraplex (Plans, Grounding, Transforms, Diagnosis)"]
        ROBO["robokudo (CAS Perception Annotators)"]
        SEGM["segmind (Event Segmentation Detectors)"]
    end

    GISK --> CoreGraph
    GISK --> Compilation
    GISK --> SyncIntro
    CORA --> CoreGraph
    CORA --> PlanLib
    CORA --> SyncIntro
    ROBO --> CoreGraph
    ROBO --> PlanLib
    SEGM --> CoreGraph
    SEGM --> Compilation
```

### 2.1 `Statechart`, `StatechartNode`, and `CompositeNode`

- **`Statechart`** (`cramph/src/cramph/statechart.py`): Owns a `rustworkx.PyDAG(multigraph=True)` (`rx_graph`) whose vertices are `StatechartNode` instances and whose edges store `TransitionCondition` dependencies. To keep ticking fast, `Statechart` caches contiguous node lists (`_nodes`, `_nodes_by_id`, `_end_nodes`, `_cancel_nodes`, `_choosing_nodes`) aligned with three NumPy-backed `State` arrays (`life_cycle_state`, `observation_state`, `last_observation_state`). Structural edits are grouped via `with statechart.modify(rewrites_compiled_nodes=...):` (`StatechartModification`), which batches mutations into a single `StatechartChangeBlock` and triggers at most one recompile when the outermost block closes. If an exception is raised *after* mutating structure, the statechart transitions to `is_broken == True` and rejects all subsequent operations with `StatechartBrokenByFailedModificationError`.
- **`StatechartNode`** (`cramph/src/cramph/node.py`): Every node carries a human-readable `name`, a process-unique UUID `_node_id` (assigned at construction so symbolic variables exist before joining a statechart), an integer `index` assigned on registration, and a `parent_node_index`. Nodes compute observations in either of two ways:
  1. **Compiled symbolic observation**: `build_artifacts()` returns `NodeArtifacts(observation=...)`, evaluated inside `CompiledTick` with zero per-tick Python overhead.
  2. **Imperative tick hook**: `on_tick()` runs once per tick for every node that entered the tick in `RUNNING`; returning an `ObservationStateValue` overrides the symbolic expression for that tick (returning `None` falls back to the symbolic expression or retains the prior observation).
  Additional hooks include `set_up()` (invoked at most once per `StatechartContext` before the first `build_artifacts()`), `build()` (invoked on compile and again whenever `world.get_world_model_manager().revision` changes), life-cycle callbacks (`on_start`, `on_pause`, `on_unpause`, `on_end`, `on_reset`), and `cleanup()`.
- **`CompositeNode`** (`cramph/src/cramph/node.py`): Encapsulates child nodes (`nodes` / `children`) and wires their conditions. When added via `Statechart.add_node()`, a composite runs `adopt_handed_children()` followed by `expand()`; at compile time `StatechartCompiler` validates its structure with `check_children()`. Children instantiated inside `expand()` are stored in fields declared via `expanded_child_field()` (`JSONMetadata(serialize=True)`) so deserialized copies preserve references without re-expanding.

### 2.2 Life-Cycle States, Observations & Transition Logic

Every node has a **six-state life cycle** (`LifeCycleValue` in `cramph/src/cramph/data_types.py`) and a **trinary observation** (`ObservationStateValue`: `FALSE`, `UNKNOWN`, `TRUE`):

| Life-Cycle State | Code | Terminal? | Observation Behavior (when entering the tick in this state) |
|---|---|---|---|
| `NOT_STARTED` | 0 | No | Forced to `UNKNOWN` |
| `RUNNING` | 1 | No | Recomputed via `on_tick()` or `_observation_expression` |
| `PAUSED` | 2 | No | Frozen at its previous observation value |
| `SUCCEEDED` | 3 | Yes | `UNKNOWN` (`last_observation` retains the final reading) |
| `FAILED` | 4 | Yes | `UNKNOWN` (`last_observation` retains the final reading) |
| `INTERRUPTED` | 5 | Yes | `UNKNOWN` (`last_observation` retains the final reading) |

```mermaid
flowchart LR
    INIT(("Start")) --> NS["NOT_STARTED"]
    NS -- "start_condition" --> RUN["RUNNING"]
    NS -- "start_condition & pause_condition" --> PAU["PAUSED"]
    RUN -- "pause_condition = True" --> PAU
    PAU -- "pause_condition = False" --> RUN
    RUN -- "success_condition" --> SUC["SUCCEEDED"]
    PAU -- "success_condition" --> SUC
    RUN -- "fail_condition" --> FAIL["FAILED"]
    PAU -- "fail_condition" --> FAIL
    RUN -- "interrupt_condition / parent ended" --> INT["INTERRUPTED"]
    PAU -- "interrupt_condition / parent ended" --> INT
    RUN -- "reset_condition / parent NOT_STARTED" --> NS
    PAU -- "reset_condition / parent NOT_STARTED" --> NS
    SUC -- "reset_condition / parent NOT_STARTED" --> NS
    FAIL -- "reset_condition / parent NOT_STARTED" --> NS
    INT -- "reset_condition / parent NOT_STARTED" --> NS
```

#### Transition Conditions (Start, Pause, Outcome-Typed End, and Reset)

Conceptually, a node transitions via **start**, **pause**, **end**, and **reset** conditions. In `cramph`, the "end" transition is explicitly decomposed into three outcome-typed conditions—**`success_condition`**, **`fail_condition`**, and **`interrupt_condition`**—so every terminated node unambiguously records *why* it ended:

| Transition (`TransitionKind`) | Property on `StatechartNode` | Default | Source States | Target State |
|---|---|---|---|---|
| `START` | `start_condition` | `True` | `NOT_STARTED` | `RUNNING` (or `PAUSED` if `pause_condition` also holds) |
| `PAUSE` | `pause_condition` | `False` | `RUNNING`, `PAUSED` | `PAUSED` when `True`; `RUNNING` when `False` |
| `SUCCEED` | `success_condition` | `False` | `RUNNING`, `PAUSED` | `SUCCEEDED` (interrupts descendants) |
| `FAIL` | `fail_condition` | `False` | `RUNNING`, `PAUSED` | `FAILED` (interrupts descendants) |
| `INTERRUPT` | `interrupt_condition` | `False` | `RUNNING`, `PAUSED` | `INTERRUPTED` (interrupts descendants) |
| `RESET` | `reset_condition` | `False` | Any state | `NOT_STARTED` (resets descendants) |

Key rules governing transition semantics:

1. **Inherent vs. Written Conditions & Outcome Ownership**: Every concrete `StatechartNode` subclass must inherit either `EndedByOwner` (`inherent_success_condition = False`; its parent composite decides when to end it, e.g., monitors and `Parallel`) or `SucceedsOnObservingTrue` (`inherent_success_condition = self.observes_true`; ending it undoes nothing, e.g., `Sequence`, `FunctionCall`, `MoveBranch`). Independently, classes may mix in `FailsOnObservingFalse` (`inherent_fail_condition = self.observes_false`) or override `inherent_fail_condition` (e.g., `Parallel._cannot_arrive_any_more`). `effective_condition()` ORs written and inherent conditions for `SUCCEED` and `FAIL`.
2. **Strict Two-Valued Conditions & Scope Enforcement**: Transition conditions (`TransitionCondition`) only accept two-valued `DerivedConditionVariable` predicates combined with `logic_and`, `logic_or`, and `logic_not`—reading trinary `observation_variable` directly raises `UnsupportedConditionVariableError`. Available predicates are:
   - Observation predicates (`ObservationPredicate`): `observes_true`, `observes_false`, `last_observed_true` (all evaluate `False` when `UNKNOWN`).
   - Life-cycle predicates (`LifeCyclePredicate`): `is_not_started`, `is_running`, `is_paused`, `is_terminated`, `is_succeeded`, `is_failed`, `is_interrupted` (plus shorthand `is_failed_or_interrupted`).
   - Validation rejects self-references in `start_condition` (`SelfInStartConditionError`), references to terminal nodes (`TerminalNodeInConditionError`), and dependencies outside `{self, siblings, direct children}` (`ConditionScopeError`).
3. **Transition Precedence & One-Own-Transition-Per-Tick Rule**: Within each pass (`StatechartNode.create_lifecycle_transitions`), transitions are resolved in strict priority order:
   1. Own `reset_condition` OR parent is `NOT_STARTED` → `NOT_STARTED`
   2. Own effective `success_condition` → `SUCCEEDED`
   3. Own effective `fail_condition` → `FAILED`
   4. Own `interrupt_condition` OR parent is terminated → `INTERRUPTED`
   5. Own `pause_condition` OR parent is `PAUSED` → `PAUSED`
   6. Own `start_condition` while parent is `RUNNING` (or top-level) → `PAUSED` if `pause_condition` holds, else `RUNNING`

   Each node may take **at most one own-condition transition per tick** (tracked via `PassInputKind.OWN_TRANSITION_TAKEN` by comparing `next_life_cycle != forced_life_cycle`), whereas parent-forced transitions (`create_life_cycle_forced_by_parent`) always propagate immediately in depth order.
4. **Fixed-Point Settling (`CompiledTick.settle`)**: On each `Statechart.tick()`:
   1. Pending recompiles (structure edits or world `ModelRevision` changes) execute via `compiler.compile_if_changed()` once all `RecompileCallback` listeners report at rest.
   2. Pending resets from `request_reset()` are applied and flagged `own_transition_taken = 1` so reset nodes wait until the next tick to restart.
   3. `on_tick()` executes once for every node entering the tick in `RUNNING`.
   4. `_compiled_pass.evaluate()` loops until no life cycle, observation, or last observation changes (detecting oscillation cycles via byte-snapshot hashing or exceeding `pass_limit + passes_per_nesting_level * deepest_nesting`, raising `TickDoesNotSettleError`).
   5. Waiting `CompositeNodeChoosingItsChild` nodes choose children inside a single `modify()` block (before callbacks, against the pre-callback world).
   6. Collected `LifeCycleChange` callbacks (`on_start`, `on_pause`, `on_unpause`, `on_end`, `on_reset`) execute in exact pass order.
   7. A deduplicated `StateHistoryItem` is appended, and any triggered `CancelStatechart` interrupts remaining active nodes, logs a cancellation snapshot, and raises its exception.

### 2.3 `StatechartContext` & `ContextExtension`

`StatechartContext` (`cramph/src/cramph/context.py`) carries all execution-wide state shared by nodes and executors:

- **`world`**: the `semantic_digital_twin.world.World` instance whose `WorldState` data vector is bound directly into `CompiledTick`.
- **`tick_duration` & `tick_variable`**: optional fixed step period (`set_tick_duration`, `require_tick_duration`) plus a symbolic `FloatVariable("tick_count")` stored in `float_variable_data` (`FloatVariableData`) so both Python code (`context.tick_count`) and symbolic expressions (`CheckTickCount`) read the synchronized tick counter.
- **`framework`**: optional `Framework` identifying which process/framework owns local execution (enforcing `CompositeNode.structure_owner` rules).
- **Typed Extension Registry**: downstream packages attach domain services subclassing `ContextExtension` via `add_extension`, `ensure_extension`, or `StatechartContext.with_extensions(world=..., extensions=...)`, and retrieve them via `get_extension` or `require_extension` (supporting subtype lookup with ambiguity checks via `AmbiguousContextExtensionError`). Nodes declare dependencies via two classproperties:
  - `StatechartNode.required_context_extensions`: validated at compile time (`StatechartCompiler._compile_nodes`).
  - `CompositeNode.context_extensions_required_to_expand`: validated only at `add_node()` expansion time so remote processes receiving already-expanded JSON statecharts do not need expansion-only services.

### 2.4 Composite Nodes, Terminal Nodes & Failure Handling

#### Control Structures (`cramph/src/cramph/composites.py`)

| Composite Class | Outcome Mixin | Semantics |
|---|---|---|
| `Sequence` | `SucceedsOnObservingTrue`, `FailsOnObservingFalse` | Chains `nodes` via `next.start_condition = prev.is_succeeded`; succeeds when the last step succeeds, fails immediately if any step fails/interrupts. Accepts `TerminalNode` (e.g. `CancelStatechart`) as a step. |
| `Parallel` | `EndedByOwner` | Runs all `nodes` concurrently without ending any child; observes `TRUE` once at least `minimum_success` (default: all) have `last_observed_true & ~is_failed_or_interrupted`. Inherently fails (`_cannot_arrive_any_more`) once too many children fail/interrupt to reach `required_successes`. |
| `TryInOrder` | `SucceedsOnObservingTrue`, `FailsOnObservingFalse` | Sequential fallback: chains `next.start_condition = prev.is_failed_or_interrupted`; short-circuits `TRUE` on the first success, `FALSE` once all fail/interrupt. Rejects un-failable alternatives anywhere except last (`ChildCannotFailError`). |
| `TryAll` | `SucceedsOnObservingTrue`, `FailsOnObservingFalse` | Concurrent fallback: runs all alternatives simultaneously, succeeds (interrupting siblings) on first `is_succeeded`, fails once all fail/interrupt. |
| `RepeatUntil` | `SucceedsOnObservingTrue`, `FailsOnObservingFalse` | Retries `task` via `task.reset_condition = task.is_failed & ~stop_retry_monitor.last_observed_true` until `task.is_succeeded` (`TRUE`) or `stop_retry_monitor.last_observed_true` (`FALSE`, optionally triggering an internal `CancelStatechart` with `exception`). |
| `PausedWhileTrue` | `EndedByOwner` | Runs `monitor` beside `monitored_node`, pausing `monitored_node` while `monitor.observes_true`. |
| `PausedUntilTrue` | `EndedByOwner` | Pauses `monitored_node` while `~monitor.observes_true` (including `UNKNOWN`). |
| `StartedWhenTrue` | `EndedByOwner` | Gates `monitored_node.start_condition` on `monitor.observes_true` so `on_start` does not fire prematurely. |
| `StoppedWhenTrue` | `EndedByOwner` | Interrupts `monitored_node` on `monitor.last_observed_true`, failing the wrapper if stopped before succeeding. |
| `CancelledWhenTrue` | `EndedByOwner` | Extends `StoppedWhenTrue` by adding a sibling `CancelStatechart(exception=...)` triggered on `monitor.last_observed_true`. |

`ControlStructureNode` subclasses (`Sequence`, `Parallel`, `TryInOrder`, `TryAll`) support pre-compile plan rewriting (`add_node`, `insert_before`, `insert_after`, `Statechart.replace`) and automatically wrap `krrood.entity_query_language` `Match` (`a(...)` / `an(...)`) statements in `StatementNode`.

#### Dynamic Child Selection (`CompositeNodeChoosingItsChild`, `StatementNode`, `ChildChooser`)

`CompositeNodeChoosingItsChild` (`accepts_children_after_compile = True`) defers child creation until execution time so choices reflect the live world state left by prior steps:

- Declares `ChildChooserAccess` in `required_context_extensions`; `ChildChooserAccess.chooser_for()` resolves the most specific `ChildChooser[GenericChoosingNode]` by MRO specificity (`sole_maximum` / `mro_depth`).
- Whenever `is_waiting_for_a_child` is `True`, `Statechart._let_waiting_nodes_choose_their_child()` waits via `compiler.when_held_still()` until controllers are at rest, then asks the chooser (`has_choice_for`, `choose_child`, `prepare_chosen_child`, `failure_monitors_for`), wiring sibling failure monitors via `give_up_on_child_when()` and triggering a recompile.
- **`StatementNode`** wraps an underspecified `Match` query, lazily yielding candidates via `next_candidate()` (bounded by `candidate_limit`) and cooperating across multiple statements through `StatementsGroundedTogether` (`CartesianProductByRankSum`).
- On `on_reset()`, previously chosen children have their `start_condition` set to `False` so new choices start fresh.

#### Terminal Nodes (`EndStatechart` & `CancelStatechart`)

- **`EndStatechart`** (`cramph/src/cramph/node.py`): Top-level-only terminal node (`EndInCompositeNodeError` if nested) whose `observation` is constant `TRUE`. Once active, `Statechart.is_ended()` returns `True`. Provides factory constructors `when_true`, `when_failed`, `when_false`, `when_all_true`, and `when_any_true`.
- **`CancelStatechart`** (`cramph/src/cramph/node.py`): The generic, framework-agnostic successor to motion-specific `CancelMotion` (no `CancelMotion` class remains in the workspace; `giskardpy` and `cramph` composites use `CancelStatechart` directly, while `giskardpy` keeps `EndMotion(EndStatechart)` as a motion subclass). May live anywhere in the hierarchy; upon `on_start`, queues `self.exception` (`ExecutionFailure` / `DataclassException`), interrupts all other active nodes at the end of the tick, records `cancelled_by`/`cancellation_error` in `StateHistory`, and raises the exception.

#### Reactive Failure Handling (`cramph/src/cramph/failure_handling.py`)

`FailureHandlingNode` starts on `observed_node.is_failed`, invokes `failure_handling_strategy.handle_failure(failed_node=...)` inside `with statechart.modify(rewrites_compiled_nodes=True):`, and resets when `observed_node.is_not_started`. `HandledOnFailure` wraps a child and its sibling `FailureHandlingNode` so enclosing `Sequence`/`TryInOrder` nodes wait until recovery either succeeds or exhausts attempts (e.g., `LimitedRecovery` / `RetryFailedNode` via `Statechart.request_reset`).

### 2.5 Generic Monitors, Threaded Nodes & World Modifications

- **Monitors** (`cramph/src/cramph/monitors.py`): `CheckTickCount` (symbolic comparison on `context.tick_variable`), `CountTicks`, `CountSimulationTimeSeconds`, `CountSeconds` (monotonic wall clock), `CountNodeResets` (persists reset counts across `RepeatUntil` iterations), `Pulse` (true for `length` ticks), and `Print`.
- **Non-blocking background nodes**:
  - `ThreadPayloadMonitor` (`cramph/src/cramph/node.py`): spawns a persistent daemon worker loop computing slow observations asynchronously on request.
  - `ThreadedNode` & `FunctionCall` (`cramph/src/cramph/threaded_nodes.py`): spawns a daemon thread on `on_start`, tracks `_start_count` to discard outcomes superseded by resets, and exposes `has_finished` to `on_tick`.
- **Kinematic world updates** (`cramph/src/cramph/world_modification_nodes.py`): `MoveBranch` calls `context.world.move_branch(self.branch_root, self.new_parent)` in `on_start()`, reports `reparented_frames` in `compute_world_access()`, and automatically triggers full-statechart node rebuild on the next tick via `StatechartCompiler._world_structure_changed()`.

### 2.6 Node & Structure Ownership Across Frameworks

To let multiple frameworks collaborate on one statechart across process boundaries without cross-importing each other's Python packages, `cramph` separates **ticking ownership** from **structure ownership**:

- **`StatechartNode.ticking_framework: Framework | None`**: identifies which framework (`CORAPLEX`, `GISKARDPY`, `ROBOKUDO`, `SEGMIND`) ticks the node (terminal nodes must leave this `None`, else `TerminalNodeTickedByAFrameworkError`).
- **`CompositeNode.structuring_framework: Framework | None`** and **`structure_owner`**: identifies which framework may add, remove, or reorder the composite's children (defaults to `ticking_framework`). Mutating children from another `StatechartContext.framework` raises `ChildrenOwnedByAnotherFrameworkError` (`check_may_change_children`).
- **Stand-in JSON Serialization (`ReadingFramework`)**: When `StatechartNode.to_json()` serializes a node with a `ticking_framework`, it emits a serialized `stand_in_type` (`StructureCopyNode` or `StructureCopyCompositeNode`) carrying the full concrete node under `NodeJSONKey.TICKED_NODE`. On deserialization (`_from_json`), if `ReadingFramework.is_ticked_by_reader()` matches the reader's framework (or no `ReadingFramework` is specified), the concrete node is deserialized; otherwise the lightweight `cramph` stand-in is instantiated without importing the foreign package.

### 2.7 Cross-Process / ROS Synchronization, Visualization & Plotting

```mermaid
flowchart LR
    subgraph ServerProcess ["Server Process (e.g. giskardpy ROS Action Server)"]
        S_SC["Statechart & StatechartExecutor"]
        S_REC["StructureChangeRecorderInStatechart"]
        S_PUB["NodeStatesPublisher (StreamPublisher)"]
        S_FB["ActionFeedbackPublisher"]
        S_SC --> S_REC
        S_SC --> S_PUB
        S_REC -- "CHANGE_BLOCKS" --> S_FB
        S_PUB -- "NODE_STATES" --> S_FB
        S_SC -- "STATECHART (once per goal)" --> S_FB
    end

    ROS["ROS 2 JsonAction Feedback & Result / ChildChoice Topics"]
    S_FB --> ROS

    subgraph ClientProcess ["Client / Inspector Process"]
        REP["ReportedStatechart / GiskardClientExecutor"]
        RCV["NodeStatesReceiver (StreamReceiver + Lock)"]
        GUI["DotGraphViewer (PyQt5 Statechart Inspector)"]
        GV["StatechartGraphviz (SVG / PDF)"]
        ROS --> REP
        REP --> RCV
        REP --> GUI
        GUI --> GV
    end
```

- **Delta Recording (`statechart_changes.py`, `structure_change_recorder.py`)**: Every closed `modify()` block emits an ordered `StatechartChangeBlock` sorted by `ChangeApplicationOrder` (`NODE_ADDITION` → `CHILDREN_CHANGE` → `CONDITION_CHANGE` → `CHOSEN_CHILDREN_CHANGE` → `NODE_REMOVAL_OR_REQUEST`). Deferred `PendingChange` entries flush only once all referenced nodes have joined, and `create_structure_copy()` strips runtime-only changes for remote visualizers.
- **Sequenced State Streaming (`reported_statechart.py`)**: Built on `krrood_synchronization` (`Message`, `StreamPublisher`, `StreamReceiver`), `NodeStatesPublisher.report()` tags each tick's `ReportedNodeStates` (keyed by `_node_id`) with a monotonic `StreamPosition`. `NodeStatesReceiver` guards `take_over()` with a `threading.Lock` and drops stale/duplicate messages so concurrent ROS feedback and goal-result callbacks never overwrite newer states. `ReportedStatechart.take_over()` reconstructs the graph once per `GOAL_ID`, replays incremental `CHANGE_BLOCKS`, refreshes `rx_graph` edges, and applies `NODE_STATES`.
- **Plotting & Live Visualization**:
  - **Graphviz** (`plotters/graphviz.py`, `plotters/plot_specs.py`, `plotters/styles.py`): `Statechart.draw(file_name=...)` renders nested `CompositeNode` clusters, HTML state/observation badge tables, live syntax-colored transition conditions (graying out inactive transitions), collapsed subtrees (`collapse_children=True`), and cluster-clipped compound dependency edges (`ltail`/`lhead`).
  - **Gantt Charts** (`plotters/gantt_chart_plotter.py`): `Statechart.plot_gantt_chart(...)` renders preorder tree-glyph rows with split life-cycle/observation timeline bars (in ticks or seconds) plus a dedicated `final` state summary column.
  - **Interactive Browser Graphs** (`plotters/interactive_graph.py`): `Statechart.visualize(...)` exposes `PLOTLY`, `CYTOSCAPE`, `VIS_NETWORK`, and `THREE` renderers via `krrood.rustworkx_utils` over the parent-child tree.
  - **ROS 2 Statechart Inspector** (`plotters/statechart_inspector.py`): Standalone PyQt5 GUI (`DotGraphViewer`, `SvgGrahpicsView`) auto-discovering `json_msgs/action/JsonAction_FeedbackMessage` topics, incrementally updating `ReportedStatechart`, and offering pan/zoom SVG inspection plus keyboard/button history scrubbing across goals and updates.
  - **World Visualization Extensions** (`visualization.py`): `RvizVisualization` (soft-imported ROS `VizMarkerPublisher` + optional prefixed `TFPublisher` and collision markers) and `RerunVisualization` (`RerunAdapter` recording), both lifecycle-managed via `ExecutorExtension` (`after_compile` / `after_run`) and `ExitStack`.

### 2.8 How Downstream CRAM Packages Build on `cramph`

| Package | `Framework` Tag | Key Subclasses & Extensions Built on `cramph` | Primary `cramph` APIs Consumed |
|---|---|---|---|
| **`coraplex`** (217 prod cross-pkg refs) | `Framework.CORAPLEX` | `CoraplexTickedNode`, `Action`/`GoalAction`/`ParallelAction` hierarchy, `PlanExecutor`/`SimulatedPlanExecutor`/`RealRobotPlanExecutor`, `UnderspecifiedChildChooser`, `SubtreeRebuild`, `RecoveryByInsertion(LimitedRecovery)`, `FailureDiagnoser`, plan transformations (`SequentialInsertion`, `ParallelInsertion`, `DetectBeforeGrasp`) | `StatechartNode.context`, `world`, `descendants`, `path`, `rebuilt_by`, `Statechart.add_node`, `replace`, `get_nodes_by_type`, `ControlStructureNode`, `StatementNode`, `StatementsGroundedTogether`, `ChildChooser`, `StatechartRuns`, `CausalEdgeFinder`, `RunStartPositions`, `MoveBranch`, `RvizVisualization` |
| **`giskardpy`** (157 prod cross-pkg refs) | `Framework.GISKARDPY` | `GiskardTickedNode`, `MotionStatechartNode`, `MotionNodeArtifacts(NodeArtifacts)`, `Task`, `ConvergingTask`, `BindsGoalReferenceFrame`, `EndMotion(EndStatechart)`, `ConflictEdges(CausalEdgeFinder)`, `ActionFeedbackPublisher`, `GiskardClientExecutor(Executor)`, `ChildChoiceClient`/`ChildSentByClient` | `StatechartExecutor`, `TickingExecutorExtension`, `Pacer` (`NoPacing`, `RealTimePacer`, `SteppedSimulationPacer`), `StatechartNode.set_up`/`on_start`/`apply_artifacts`/`required_context_extensions`, `expanded_child_field`, `NodePlotSpec.create_task_style`, `NodeStatesPublisher`, `NodeStatesReceiver`, `WorldAccess` |
| **`segmind`** (9 prod cross-pkg refs) | `Framework.SEGMIND` | `SegmindContext(ContextExtension)`, `AbstractDetector(EndedByOwner, StatechartNode)` (`ContactDetector`, `SupportDetector`, `ContainmentDetector`, `TranslationDetector`, `PlacingDetector`, `InsertionDetector`, `PickUpDetector`), `DetectorStatechartBuilder`, `EpisodeSegmentation(TickingExecutorExtension)` | `Statechart`, `StatechartContext`, `StatechartExecutor`, `TickingExecutorExtension`, `EndedByOwner`, `ContextExtension`, `ObservationStateValue` |
| **`robokudo`** (3 prod cross-pkg refs) | `Framework.ROBOKUDO` | `PerceptionFrameContext(ContextExtension)`, `PerceptionStatechartNode(StatechartNode)`, `AnnotatorNode(SucceedsOnObservingTrue, FailsOnObservingFalse)`, `ThreadedAnnotatorNode(AnnotatorNode, ThreadedNode)` | `StatechartNode`, `ContextExtension`, `ThreadedNode.on_start`/`has_finished`, `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `ObservationStateValue` |
| **`experiments`** (19 prod cross-pkg refs) | — | Control-loop benchmark scenarios (`CartesianGoalScenario`, `CollisionAvoidanceScenario`, `ApartmentDrivingScenario`, `KitchenPointingScenario`, `LongSequenceScenario`) | `Statechart.add_node`, `EndStatechart.when_true`, `StatechartNode.start_condition`, `observes_true` |

---

## 3. What Is Currently Used (Active Usage Analysis)

Static cross-repository analysis (`manifest.json`) indexes **36 modules** (**31 substantive modules**) and **941 callables** in `cramph`:

| Usage Classification | Callable Count | Share | Meaning |
|---|---:|---:|---|
| `ACTIVE_INTRA_PACKAGE` | 447 | 47.5% | Core internal implementation called within `cramph` |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 283 | 30.1% | Implementations of base hooks (`build_artifacts`, `on_tick`, `expand`, exceptions, test nodes) |
| `ACTIVE_CROSS_PACKAGE` | 138 | 14.7% | Public APIs directly invoked by `coraplex`, `giskardpy`, `experiments`, `segmind`, `robokudo`, and templates |
| `ACTIVE_FRAMEWORK_HOOK` | 35 | 3.7% | Python dunder / dataclass / mapping hooks (`__post_init__`, `__exit__`, `__getitem__`, `__str__`, etc.) |
| `ACTIVE_ENTRY_POINT` | 1 | 0.1% | `cramph.plotters.statechart_inspector.main` (`__main__` ROS/PyQt5 inspector GUI) |
| `TEST_ONLY` | 26 | 2.8% | Exercised in tests only (public convenience helpers, history/observer utilities, tree-neighbour accessors) |
| `UNREFERENCED` | 10 | 1.1% | Unreferenced by static callers (includes Qt callback overrides and dynamically dispatched methods) |
| `FRAMEWORK_HOOK_INACTIVE_CLASS` | 1 | 0.1% | `SimulationPacer.__post_init__` (`SimulationPacer` is currently unused in production; tests & `RealTimePacer`/`SteppedSimulationPacer` are active) |

### Top Actively Used Cross-Package APIs

| Callable | Cross-Pkg Prod Refs | Same-Pkg Prod Refs | Test Refs | Primary Consumers |
|---|---:|---:|---:|---|
| `StatechartNode.context` | 165 | 10 | 642 | `coraplex` actions/perception/plans, `giskardpy` tasks/monitors, `robokudo` |
| `Statechart.add_node` | 40 | 2 | 950 | `coraplex` demos/plans, `giskardpy`, `experiments`, live sessions |
| `StatechartContext.require_extension` | 34 | 2 | 47 | `coraplex`, `giskardpy`, `robokudo`, `segmind` |
| `StatechartNode.world` | 30 | 0 | 56 | `coraplex` robot actions, `giskardpy` motion tasks |
| `StatechartContext.with_extensions` | 17 | 0 | 16 | `coraplex` MuJoCo/RViz/real-robot demos, live session templates |
| `StatechartNode.required_context_extensions` | 13 | 1 | 1 | `giskardpy` monitors, `coraplex` perception, `robokudo` |
| `StatechartNode.set_up` | 13 | 1 | 0 | `giskardpy` tasks/monitors, `coraplex` perception & variable-pose mixins |
| `StatechartNode.statechart` (getter/setter) | 11 | 24 | 124 | `coraplex` plan transformations & Garmi gripper adapters |
| `StatechartNode.parent_node` / `descendants` | 10 | 25 / 2 | 30 | `coraplex` plan transformations, failure diagnosis, underspecified rebuilds |
| `expanded_child_field` | 9 | 34 | 0 | `coraplex.GoalAction`, `giskardpy.InsertCylinder` |
| `Statechart.get_nodes_by_type` | 9 | 1 | 14 | `coraplex` `PlanExecutor` / `SimulatedPlanExecutor` / demos |
| `StatechartNode.start_condition` / `path` | 8 | 14 / 6 | 158 / 4 | `coraplex` executors/plan transforms, `giskardpy` progress monitors, `experiments` |
| `StatechartContext.get_extension` / `EndStatechart.when_true` / `Statechart.replace` | 7 each | 2 / 0 / 0 | 6 / 250 / 15 | `coraplex` executors/diagnosis/plan transforms, `experiments` |
| `StatechartRuns.all_runs` / `StatechartNode.on_start` | 5 each | 3 / 2 | 0 / 2 | `coraplex` `FailureDiagnoser`, `giskardpy` `ConflictEdges`/tasks, `robokudo` |

### Active Execution Paths & Live Workflows

1. **Local Simulated Plan Execution (`coraplex` + `giskardpy` + `cramph`)**: `StatechartContext.with_extensions(...)` → `Statechart(context=...)` → `add_node(...)` / `replace(...)` → `SimulatedPlanExecutor` (`StatechartExecutor` + `QPController` + `RunStartPositionRecording` + `RvizVisualization`) → `compile()` → `tick_until_end()` with `NoPacing` or `SteppedSimulationPacer` (MuJoCo lockstep).
2. **Distributed Real-Robot Execution over ROS 2 (`coraplex` client ↔ `giskardpy` server)**: `RealRobotPlanExecutor` delegates via `GiskardClientExecutor(Executor)` to a remote `giskardpy` `StatechartExecutor` action server paced by `RealTimePacer`. The server streams `STATECHART`, `CHANGE_BLOCKS`, and sequenced `ReportedNodeStates` (`NodeStatesPublisher`), while `ChildChoiceClient` ↔ `ChildSentByClient` resolves `CompositeNodeChoosingItsChild` / `StatementNode` choices back to the server.
3. **Live Inspection (`statechart_inspector.py`)**: Running `python -m cramph.plotters.statechart_inspector` launches `DotGraphViewer` (`ACTIVE_ENTRY_POINT`), which subscribes to ROS `JsonAction_FeedbackMessage` topics and renders live/historical Graphviz SVGs via `ReportedStatechart`.
4. **Post-Hoc Failure Diagnosis (`coraplex` + `giskardpy` + `cramph`)**: After execution, `FailureDiagnoser` builds `StatechartRuns` and combines `ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`, `giskardpy`'s `ConflictEdges`, and `RunStartPositions` to trace root causes of failed runs.
5. **Perception & Event Segmentation (`robokudo` / `segmind`)**: `DetectorStatechartBuilder` + `EpisodeSegmentation` runs event detectors inside `StatechartExecutor`; `robokudo` runs synchronous and threaded CAS annotators inside a perception `Statechart`.

### Test-Only & Unreferenced Summary

- **`TEST_ONLY` (26 callables)**:
  - `CancelStatechart` factories (`when_true`, `when_failed`, `when_all_true`, `when_any_true`) and `EndStatechart.when_failed`/`when_false` (production code mostly instantiates `CancelStatechart` directly inside `CancelledWhenTrue`/`RepeatUntil` or uses `EndStatechart.when_true`/`when_all_true`/`when_any_true`).
  - Tree-navigation helpers (`StatechartNode.is_leaf`, `siblings`, `left_neighbour`, `right_neighbour`, `Statechart.layers`, `unique_edges`, `get_preceding_node_by_type`, `ControlStructureNode.closest_above`, `CompositeNode.remove_child`).
  - State/history inspection & observer hooks (`StatechartNode.is_running`, `is_paused`, `StateHistory.add_observer`, `remove_observer`, `get_observation_history_of_node`, `nodes_started_in_latest_item`, `nodes_ended_in_latest_item`).
  - Miscellaneous utilities (`Executor.require_extension`, `ThreadPayloadMonitor.compute_observation`, and 2 test-fixture helpers in `nodes_for_testing.py`).
- **`UNREFERENCED` (10 callables)** & **`FRAMEWORK_HOOK_INACTIVE_CLASS` (1 callable)**:
  - Truly unused or superseded helpers: `StatechartNode.formatted_name` (superseded by HTML tables in `StatechartGraphviz`), `HistoryGanttChartPlotter.figure_width` (superseded by `_build_subplots`), `Statechart.visualize` (interactive browser visualizer entry point), `State.observation_symbols`, `State.last_observation_symbols`, `State.values`, `StatechartChangeBlock.create_structure_copy`, and `SimulationPacer.__post_init__` (`SimulationPacer` is only referenced in tests/docs).
  - Static-analysis false positives (actually live at runtime): `SvgGrahpicsView.wheelEvent` (Qt virtual event handler), `SvgGrahpicsView.load` (called at `statechart_inspector.py:326` on untyped `self.svg_widget`), and `StatechartChange.application_order` (abstract `classproperty` implemented by every change subclass and read in `StructureChangeRecorderInStatechart.close_change_block()`).

---

## 4. Key Classes & Abstractions

| Class / Abstraction | Module | Responsibility |
|---|---|---|
| `Statechart`, `StatechartModification` | `cramph.statechart` | Node graph, state arrays, transactional `modify()` blocks, tick orchestration, JSON I/O, plotting entry points |
| `StatechartNode`, `CompositeNode`, `TerminalNode` | `cramph.node` | Base node & hierarchy abstractions, symbolic life-cycle transitions, outcome mixins (`EndedByOwner`, `SucceedsOnObservingTrue`, `FailsOnObservingFalse`), framework ownership & stand-in JSON |
| `TransitionCondition`, `DerivedConditionVariable` | `cramph.node` | Two-valued transition condition validation, AST serialization/parsing, predicate substitution & subtree counterpart rewriting |
| `EndStatechart`, `CancelStatechart` | `cramph.node` | Normal completion and exception-raising statechart termination nodes |
| `StatechartContext`, `ContextExtension` | `cramph.context` | Shared `World`, tick duration/counter, framework scope, and typed service extension registry |
| `StatechartCompiler`, `RecompileCallback`, `CompiledTick` | `cramph.compiler`, `cramph.compiled_tick` | Scope/dependency validation, artifact building, rest-coordinated recompilation, and zero-copy fixed-point tick evaluation |
| `Executor`, `StatechartExecutor`, `Pacer`, `ExecutorExtension`, `TickingExecutorExtension` | `cramph.executor` | Execution loop, cycle pacing (`NoPacing`, `RealTimePacer`, `SimulationPacer`, `SteppedSimulationPacer`), and compile/tick/run plugin hooks |
| `Sequence`, `Parallel`, `TryInOrder`, `TryAll`, `RepeatUntil` | `cramph.composites` | Plan-language control structures and retry combinators |
| `PausedWhileTrue`, `PausedUntilTrue`, `StartedWhenTrue`, `StoppedWhenTrue`, `CancelledWhenTrue` | `cramph.composites` | Monitor-driven life-cycle wrappers around a sibling monitored node |
| `CompositeNodeChoosingItsChild`, `StatementNode`, `ChildChooser`, `ChildChooserAccess`, `StatementsGroundedTogether` | `cramph.composites` | Runtime child selection, failure-monitor attachment, and lazy `krrood.entity_query_language` candidate grounding |
| `FailureHandlingNode`, `HandledOnFailure`, `FailureHandlingStrategy`, `LimitedRecovery`, `RetryFailedNode` | `cramph.failure_handling` | In-plan reactive failure recovery strategies and containment wrappers |
| `LifeCycleValue`, `ObservationStateValue`, `TransitionKind`, `LifeCyclePredicate`, `ObservationPredicate`, `Framework` | `cramph.data_types` | Core enumerations, predicate truth tables, and cross-framework ownership tags |
| `State`, `LifeCycleState`, `ObservationState`, `LastObservationState` | `cramph.state` | Contiguous NumPy-backed mappings indexed by `StatechartNode.index` |
| `StateHistory`, `StateHistoryItem`, `NodeRun`, `StatechartRuns` | `cramph.state_history`, `cramph.node_runs` | Deduplicated snapshot timeline, observer notifications, and per-node run interval queries |
| `WorldAccess`, `CausalEdge`, `CausalEdgeFinder`, `RunStartPositions`, `RunStartPositionRecording` | `cramph.world_access`, `cramph.causal_edges`, `cramph.run_start_positions` | Declared DOF/frame reads & mutations, causal dependency graph extraction, and pre-run DOF position snapshots |
| `StatechartChangeBlock`, `StructureChangeRecorderInStatechart`, `ReportedStatechart`, `NodeStatesPublisher`, `NodeStatesReceiver` | `cramph.statechart_changes`, `cramph.reported_statechart` | Ordered delta capture/replay and `krrood_synchronization` cross-process state streaming |
| `StatechartGraphviz`, `HistoryGanttChartPlotter`, `StatechartGraphVisualizer`, `DotGraphViewer`, `RvizVisualization`, `RerunVisualization` | `cramph.plotters.*`, `cramph.visualization` | Static/live graph drawings, Gantt timelines, browser graphs, ROS PyQt5 inspector, and RViz/Rerun world visualizers |
| `StatechartMapping`, `NodeStatesAtTick` | `cramph.orm.model` | Custom `krrood.ormatic` `AlternativeMapping` database persistence for statecharts and history |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **36 Python files** and **941 functions/methods** (904 active, 26 test-only, 11 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `cramph.scripts.generate_orm` *(exports/metadata only)* | [`generate_orm.py`](../../../cramph/scripts/generate_orm.py) | 0 | 0 | 0 | 0 | 0 | Generate the ORM interface of the cramph package. |
| `cramph` *(exports/metadata only)* | [`__init__.py`](../../../cramph/src/cramph/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `cramph._version` *(exports/metadata only)* | [`_version.py`](../../../cramph/src/cramph/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`cramph.causal_edges`](modules/cramph/causal_edges.md) | [`causal_edges.py`](../../../cramph/src/cramph/causal_edges.py) | 11 | 15 | 15 | 0 | 0 | Constructs causal dependency graphs over recorded node runs (`StatechartRuns`) by inspecting a statechart's hierarchy, transiti... |
| [`cramph.compiled_tick`](modules/cramph/compiled_tick.md) | [`compiled_tick.py`](../../../cramph/src/cramph/compiled_tick.py) | 4 | 19 | 19 | 0 | 0 | Compiles and executes a statechart's synchronous fixed-point tick engine (`CompiledTick`) using `krrood.symbolic_math`. Package... |
| [`cramph.compiler`](modules/cramph/compiler.md) | [`compiler.py`](../../../cramph/src/cramph/compiler.py) | 2 | 19 | 19 | 0 | 0 | Manages initial compilation and safe runtime recompilation of a `Statechart` via `StatechartCompiler` and the `RecompileCallbac... |
| [`cramph.composites`](modules/cramph/composites.md) | [`composites.py`](../../../cramph/src/cramph/composites.py) | 19 | 91 | 90 | 1 | 0 | Implements the plan-language composite nodes and runtime child-selection primitives built atop `CompositeNode`. Provides sequen... |
| [`cramph.context`](modules/cramph/context.md) | [`context.py`](../../../cramph/src/cramph/context.py) | 2 | 10 | 10 | 0 | 0 | Defines `StatechartContext` and the `ContextExtension` base class that carry shared execution state across every node in a `Sta... |
| [`cramph.data_types`](modules/cramph/data_types.md) | [`data_types.py`](../../../cramph/src/cramph/data_types.py) | 9 | 16 | 16 | 0 | 0 | Defines the core enumerations and predicate definitions shared across `cramph` and every downstream framework. Provides `LifeCy... |
| [`cramph.exceptions`](modules/cramph/exceptions.md) | [`exceptions.py`](../../../cramph/src/cramph/exceptions.py) | 55 | 104 | 104 | 0 | 0 | Centralizes all 55 structured `DataclassException` classes for `cramph`, split across three families: `StatechartError` (and `N... |
| [`cramph.executor`](modules/cramph/executor.md) | [`executor.py`](../../../cramph/src/cramph/executor.py) | 10 | 42 | 40 | 1 | 1 | Provides the execution loop, loop-pacing strategies, and lifecycle extension hooks for running a compiled `Statechart`. Defines... |
| [`cramph.failure_handling`](modules/cramph/failure_handling.md) | [`failure_handling.py`](../../../cramph/src/cramph/failure_handling.py) | 5 | 10 | 10 | 0 | 0 | Implements reactive in-plan failure recovery strategies and wrapper nodes that mutate a running statechart after a node fails. ... |
| [`cramph.monitors`](modules/cramph/monitors.md) | [`monitors.py`](../../../cramph/src/cramph/monitors.py) | 8 | 12 | 12 | 0 | 0 | Provides generic, motion-agnostic monitor nodes built on `EndedByOwner` and `StatechartNode` for observing time, ticks, resets,... |
| [`cramph.node`](modules/cramph/node.md) | [`node.py`](../../../cramph/src/cramph/node.py) | 28 | 230 | 215 | 14 | 1 | Core node abstraction layer defining `StatechartNode`, `CompositeNode`, transition conditions (`TransitionCondition`), symbolic... |
| [`cramph.node_runs`](modules/cramph/node_runs.md) | [`node_runs.py`](../../../cramph/src/cramph/node_runs.py) | 1 | 5 | 5 | 0 | 0 | Provides `StatechartRuns`, a lightweight cached index over a `Statechart`'s `StateHistory` mapping every node to its chronologi... |
| [`cramph.nodes_for_testing`](modules/cramph/nodes_for_testing.md) | [`nodes_for_testing.py`](../../../cramph/src/cramph/nodes_for_testing.py) | 41 | 67 | 65 | 2 | 0 | Library of 41 deterministic test-fixture nodes, composites, and `NodeAssertionError` exceptions used across the CRAM test suite... |
| `cramph.orm` *(exports/metadata only)* | [`__init__.py`](../../../cramph/src/cramph/orm/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`cramph.orm.model`](modules/cramph/orm/model.md) | [`model.py`](../../../cramph/src/cramph/orm/model.py) | 2 | 5 | 5 | 0 | 0 | Implements custom `krrood.ormatic` `AlternativeMapping` persistence for `Statechart` (`StatechartMapping`) and tick snapshots (... |
| `cramph.plotters` *(exports/metadata only)* | [`__init__.py`](../../../cramph/src/cramph/plotters/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`cramph.plotters.gantt_chart_plotter`](modules/cramph/plotters/gantt_chart_plotter.md) | [`gantt_chart_plotter.py`](../../../cramph/src/cramph/plotters/gantt_chart_plotter.py) | 2 | 20 | 19 | 0 | 1 | Renders a `Statechart`'s `StateHistory` as a two-panel Matplotlib Gantt chart (`HistoryGanttChartPlotter` and `StateSpan`). Plo... |
| [`cramph.plotters.graphviz`](modules/cramph/plotters/graphviz.md) | [`graphviz.py`](../../../cramph/src/cramph/plotters/graphviz.py) | 2 | 25 | 25 | 0 | 0 | Generates Graphviz (`pydot`) structural and live-state diagrams of a `Statechart` (`StatechartGraphviz`, `ConditionDependency`,... |
| [`cramph.plotters.interactive_graph`](modules/cramph/plotters/interactive_graph.md) | [`interactive_graph.py`](../../../cramph/src/cramph/plotters/interactive_graph.py) | 1 | 4 | 4 | 0 | 0 | Wraps `krrood.rustworkx_utils` interactive graph visualizers (`StatechartGraphVisualizer`) to render a live parent-child `rustw... |
| [`cramph.plotters.plot_specs`](modules/cramph/plotters/plot_specs.md) | [`plot_specs.py`](../../../cramph/src/cramph/plotters/plot_specs.py) | 1 | 7 | 7 | 0 | 0 | Defines `NodePlotSpec` and the `plot_specification_field` dataclass field helper controlling how each `StatechartNode` appears ... |
| [`cramph.plotters.statechart_inspector`](modules/cramph/plotters/statechart_inspector.md) | [`statechart_inspector.py`](../../../cramph/src/cramph/plotters/statechart_inspector.py) | 2 | 25 | 23 | 0 | 2 | Standalone PyQt5 + ROS 2 live inspector GUI (`DotGraphViewer`, `SvgGrahpicsView`, `main`) and the sole ROS-dependent module in ... |
| [`cramph.plotters.styles`](modules/cramph/plotters/styles.md) | [`styles.py`](../../../cramph/src/cramph/plotters/styles.py) | 5 | 5 | 5 | 0 | 0 | Centralizes visual styling constants and layout metrics for `StatechartGraphviz`: `Font` (`SANS_SERIF`, `MONOSPACE`), `NodeDraw... |
| [`cramph.reported_statechart`](modules/cramph/reported_statechart.md) | [`reported_statechart.py`](../../../cramph/src/cramph/reported_statechart.py) | 5 | 9 | 9 | 0 | 0 | Implements cross-process statechart synchronization using `krrood_synchronization` streams (`StatechartPayloadKey`, `ReportedNo... |
| [`cramph.run_start_positions`](modules/cramph/run_start_positions.md) | [`run_start_positions.py`](../../../cramph/src/cramph/run_start_positions.py) | 3 | 7 | 7 | 0 | 0 | Records the world's degree-of-freedom positions immediately prior to each node run so post-hoc failure diagnosis can inspect wh... |
| [`cramph.state`](modules/cramph/state.md) | [`state.py`](../../../cramph/src/cramph/state.py) | 4 | 28 | 25 | 0 | 3 | Implements the NumPy-backed mutable node-to-scalar state mappings of a `Statechart`: abstract `State` plus concrete `LifeCycleS... |
| [`cramph.state_history`](modules/cramph/state_history.md) | [`state_history.py`](../../../cramph/src/cramph/state_history.py) | 5 | 28 | 23 | 5 | 0 | Records the deduplicated timeline of statechart execution snapshots and extracts per-node execution intervals. Defines `StateHi... |
| [`cramph.statechart`](modules/cramph/statechart.md) | [`statechart.py`](../../../cramph/src/cramph/statechart.py) | 3 | 52 | 48 | 3 | 1 | Central `Statechart` graph container and `StatechartModification` transaction context manager. Manages node registration/remova... |
| [`cramph.statechart_changes`](modules/cramph/statechart_changes.md) | [`statechart_changes.py`](../../../cramph/src/cramph/statechart_changes.py) | 21 | 54 | 52 | 0 | 2 | Implements structured, JSON-serializable delta recording and replay for runtime statechart mutations (`StatechartChange`, `Stat... |
| [`cramph.structure_change_recorder`](modules/cramph/structure_change_recorder.md) | [`structure_change_recorder.py`](../../../cramph/src/cramph/structure_change_recorder.py) | 2 | 6 | 6 | 0 | 0 | Defines the abstract `StructureChangeRecorder` interface (`_record_changed_children`, `_record_changed_chosen_children`, `_reco... |
| [`cramph.threaded_nodes`](modules/cramph/threaded_nodes.md) | [`threaded_nodes.py`](../../../cramph/src/cramph/threaded_nodes.py) | 2 | 6 | 6 | 0 | 0 | Provides `ThreadedNode` and `FunctionCall` for executing blocking Python work in a background daemon thread without stalling th... |
| [`cramph.visualization`](modules/cramph/visualization.md) | [`visualization.py`](../../../cramph/src/cramph/visualization.py) | 3 | 13 | 13 | 0 | 0 | Provides optional `ExecutorExtension` plugins (`WorldVisualization`, `RvizVisualization`, `RerunVisualization`) that automatica... |
| [`cramph.world_access`](modules/cramph/world_access.md) | [`world_access.py`](../../../cramph/src/cramph/world_access.py) | 1 | 4 | 4 | 0 | 0 | Defines the frozen `WorldAccess` value object describing which `semantic_digital_twin` entities a `StatechartNode` touches—`mov... |
| [`cramph.world_modification_nodes`](modules/cramph/world_modification_nodes.md) | [`world_modification_nodes.py`](../../../cramph/src/cramph/world_modification_nodes.py) | 1 | 3 | 3 | 0 | 0 | Defines `MoveBranch`, a `SucceedsOnObservingTrue` `StatechartNode` that reparents a `KinematicStructureEntity` subtree in `cont... |
<!-- END_MODULE_INDEX -->
