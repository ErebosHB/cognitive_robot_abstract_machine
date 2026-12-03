# CRAM Monorepo — Complete Architecture & Function Reference

Welcome to the complete technical reference for **`cognitive_robot_abstract_machine` (CRAM)**, covering every production package, module, class, function, method, property, and helper across the repository (**1,463 production Python files**, **5,248 classes**, **15,847 functions/methods**, **362,227 LOC**, excluding `test/` while cross-referencing all 1,382 test files).

> **Looking for what is actively used right now?** Start with the **[Repository-Wide Active Usage Map](active_usage.md)**, which maps all **93 executable entry points**, the **Top 60 cross-package backbone APIs**, empirical **inter-package call matrices**, and complete lists of **test-only (439)** and **statically unreferenced (513)** callables.

---

## System-Wide CRAM Architecture

CRAM is a layered, strictly decoupled cognitive robotics architecture bridging abstract task intentions to whole-body physics-aware execution:

```mermaid
flowchart TB
    subgraph L6["Layer 6 — Applications, Benchmarks & Interactive Sessions"]
        experiments["experiments (34 demos, RoboCasa/PR2/Daisy/Garmi, live_session, benchmarks)"]
    end

    subgraph L5["Layer 5 — Cognitive Task Planning & Execution"]
        coraplex["coraplex (CRAM Plan Language, Action & Motion Designators, Failure Handling)"]
    end

    subgraph L4["Layer 4 — Specialized Robotics Frameworks"]
        giskardpy["giskardpy (Whole-Body QP Motion Control & CasADi Constraints)"]
        robokudo["robokudo (Perception Pipelines, Annotators, FoundationPose, Camera I/O)"]
        segmind["segmind (Episodic Event Detection & Contact/Containment Detectors)"]
    end

    subgraph L3["Layer 3 — Generic Execution Statecharts"]
        cramph["cramph (Generic Statechart Engine, Lifecycles, Composites, ROS Sync)"]
    end

    subgraph L2["Layer 2 — World & Robot Semantic Model"]
        sdt["semantic_digital_twin (Kinematic World Graph, Semantic Annotations, Robots, Sim/USD/URDF/ROS Adapters)"]
    end

    subgraph L1["Layer 1 — Shared Domain Models"]
        dm["domain_models (krrood_spatial_math, krrood_synchronization, krrood_compute_resources)"]
    end

    subgraph L0["Layer 0 — Foundations & Physics"]
        krrood["krrood (14 distributions: Core, EQL, ORMatic, Symbolic Math, Probabilistic Models, RDR, Ontomatic, Dev Tools)"]
        phys["physics_simulators (MuJoCoSimulator & BaseSimulator)"]
    end

    subgraph Tooling["Orthogonal Monorepo Tooling"]
        root["root (ORM Interface Builder, CI Job Selector, Version Sync, Cramployer, Agent Rules/Skills)"]
    end

    experiments --> coraplex
    experiments --> giskardpy
    experiments --> cramph
    experiments --> sdt
    experiments --> krrood

    coraplex --> giskardpy
    coraplex --> cramph
    coraplex --> sdt
    coraplex --> segmind

    giskardpy --> cramph
    giskardpy --> sdt
    robokudo --> sdt
    robokudo --> cramph
    segmind --> sdt
    segmind --> cramph

    cramph --> sdt
    cramph --> dm
    cramph --> krrood

    sdt --> dm
    sdt --> krrood
    sdt --> phys

    dm --> krrood
    root --> krrood
```

### Architectural Isolation Guarantees

Two strict dependency firewalls keep the monorepo modular and testable (enforced in `agent_rules.py` and empirically verified in [Active Usage Map](active_usage.md)):

1. **KRROOD Isolation**: `krrood` (all 14 distributions) never imports any higher-level CRAM package (`semantic_digital_twin`, `cramph`, `giskardpy`, `coraplex`, `robokudo`, `segmind`, `physics_simulators`, `experiments`); its sole workspace dependency is `krrood_compute_resources`.
2. **CRAMPH Isolation**: `cramph` imports only `krrood`, `krrood_synchronization`, and `semantic_digital_twin` — never motion-control (`giskardpy`), planning (`coraplex`), perception (`robokudo`), or event detection (`segmind`). Generic statechart mechanics live in `cramph`; motion-specific QP constraints and robot monitors live in `giskardpy`.

---

## End-to-End Active Runtime Pipelines ("What Is Currently Used")

Across all **15,847** production callables, **14,895 (94.0%)** participate in active production execution paths (`1,201` cross-package calls, `8,427` intra-package calls, `93` entry points, `4,421` polymorphic overrides, and `753` active framework/dunder hooks). Five primary execution pipelines run through this codebase today:

1. **Cognitive Manipulation Pipeline (`experiments` -> `coraplex` -> `giskardpy` -> `cramph` -> `semantic_digital_twin` -> `physics_simulators`)**:
   - A scenario/demo or `live_session` constructs a `World` (`semantic_digital_twin.world.World`) via predefined maps, URDF/USD/MJCF parsers, or RoboCasa loaders and attaches a `MultiSim` / `MuJoCoSimulator` bridge.
   - `coraplex` builds a `Plan` of action designators (`PickUpAction`, `PlaceAction`, `NavigateAction`, `OpenAction`, `TransportAction`, etc.), resolving underspecified objects/locations via `krrood.entity_query_language` (`variable`, `a`/`an`, `entity`, `the`).
   - Action nodes compile motion goals into `giskardpy` motion statecharts (built on `cramph.Statechart` & `StatechartNode`), formulate CasADi symbolic QP constraints via `krrood.symbolic_math` and `krrood_spatial_math`, solve joint velocities each control tick, and advance the `World` and `MuJoCoSimulator`.
2. **Perception-to-Digital-Twin Pipeline (`robokudo` -> `semantic_digital_twin` + `cramph`)**:
   - `robokudo` reads RGB-D / stereo camera streams or recorded storage, executes annotator trees/statecharts (segmentation, FoundationPose 6-DoF pose estimation, shape fitting), maintains belief states in `CAS`, and updates bodies/poses in `semantic_digital_twin.world.World`.
3. **Episodic Memory & Event Detection (`segmind` -> `semantic_digital_twin` + `cramph` + `krrood-eql`)**:
   - `segmind` replays or observes world state timelines through event detectors (contact, containment, support, motion, opening/closing) to segment continuous robot/human activity into symbolic events persisted via ORM.
4. **Knowledge Representation, Querying, ORM & Probabilistic Learning (`krrood` + `domain_models`)**:
   - Every CRAM data model uses `krrood-core` dataclasses/exceptions, `krrood-serialization` (`to_json`/`from_json`), `krrood-eql` queries/rules, and `krrood-ormatic` generated SQLAlchemy interfaces (`scripts/regenerate_all_orm.py`).
   - `krrood-probabilistic-models` and `krrood-random-events` power probabilistic circuits (rx and tensorized layers), JPTs, and Bayesian networks exercised by `experiments/circuit_learning` and semantic reasoning.
5. **Developer, ORM & CI Automation (`root` + `krrood-development-tools` + `.claude`)**:
   - `krrood` CLI (`format`, `check`, `agents-md`, `skills`, `issue-forms`), `scripts/regenerate_all_orm.py`, `scripts/select_continuous_integration_jobs.py`, `scripts/sync_version.py`, `scripts/cramployer/`, and `.claude/skills/cram-live-session/scripts/live_kernel.py`.

---

## Package Reference Directory

Click any package below for its deep **Architecture & Active-Usage Guide** and **Complete Module Index** linking to every single per-module function reference:

| Package | Guide | Files | LOC | Classes | Callables | Active | Test-Only | Unref | Role |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Root & Tooling** | [`root/README.md`](root/README.md) | 29 | 4,988 | 97 | 168 | 163 | 2 | 3 | Workspace ORM builder, CI selectors, version sync, Cramployer, rules/skills, live-kernel tooling |
| **Domain Models** | [`domain_models/README.md`](domain_models/README.md) | 24 | 5,508 | 65 | 344 | 324 | 14 | 6 | Shared spatial math (`krrood_spatial_math`), ROS/delta sync (`krrood_synchronization`), compute resources |
| **KRROOD** | [`krrood/README.md`](krrood/README.md) | 568 | 147,892 | 1,744 | 6,483 | 6,054 | 189 | 240 | 14-package KRR foundation (Core, Serialization, EQL, ORMatic, Symbolic Math, Prob Models, RDR, Ontomatic, Dev Tools) |
| **Physics Simulators** | [`physics_simulators/README.md`](physics_simulators/README.md) | 4 | 2,471 | 13 | 99 | 97 | 2 | 0 | `BaseSimulator` and `MuJoCoSimulator` physics backend |
| **Semantic Digital Twin** | [`semantic_digital_twin/README.md`](semantic_digital_twin/README.md) | 243 | 80,553 | 1,506 | 3,729 | 3,482 | 103 | 144 | Kinematic `World` graph, robots, semantic annotations, collision checking, MuJoCo/USD/URDF/ROS adapters |
| **CRAMPH** | [`cramph/README.md`](cramph/README.md) | 36 | 16,317 | 260 | 941 | 904 | 26 | 11 | Generic statechart execution engine, life cycles, composites, ownership, ROS sync & plotting |
| **GiskardPy** | [`giskardpy/README.md`](giskardpy/README.md) | 140 | 25,591 | 370 | 1,026 | 997 | 6 | 23 | Whole-body QP motion control, motion statechart tasks/monitors, collision avoidance, ROS 2 middleware |
| **CoraPlex** | [`coraplex/README.md`](coraplex/README.md) | 76 | 18,156 | 268 | 664 | 644 | 9 | 11 | CRAM Plan Language (CPL), action & motion designators, failure recovery, EQL parameter resolution |
| **RoboKudo** | [`robokudo/README.md`](robokudo/README.md) | 212 | 41,356 | 569 | 1,329 | 1,225 | 49 | 55 | Modular perception pipelines, CAS, annotators, FoundationPose, camera I/O, SDT world updating |
| **Segmind** | [`segmind/README.md`](segmind/README.md) | 29 | 3,924 | 58 | 180 | 152 | 18 | 10 | Episodic event detection (contact, support, containment, motion, openings) & timeline players |
| **Experiments** | [`experiments/README.md`](experiments/README.md) | 102 | 25,064 | 299 | 826 | 799 | 21 | 6 | End-to-end robot demos, RoboCasa/PR2/Daisy/Garmi workflows, `live_session`, benchmarks |
| **Total** | **[Active Usage Map](active_usage.md)** | **1,463** | **362,227** | **5,248** | **15,847** | **14,895** | **439** | **513** | Complete production codebase (excluding `test/`) |

---

## How Each Per-Module Reference Is Structured

Every substantive production module has a dedicated reference file at `doc/reference/<package>/modules/<module>.md` containing:

- **Module Overview & Metadata**: Exact source file link, LOC, package path, executable/export flags, and active-usage summary counts.
- **Top-Level Functions & Nested Helpers**: Exact signature (with decorators), clickable source line link, detailed behavioral explanation, inherited contracts, parameters, return type/value, AST-verified implementation details (state mutations, helper calls, raised exceptions, generator/async/recursive flags), and exact production/test call sites.
- **Classes**: Inheritance hierarchy, decorators, class-level reference counts, complete **Fields** table (preserving post-field docstrings), and every method in source order.
- **Usage Badges**:
  - 🟢 **Active (Cross-Package / Intra-Package / Entry Point)** — directly called or executed in production
  - 🔵 **Active (Polymorphic Override / Framework Hook)** — concrete override of a called base method or Python/framework protocol hook on an active class
  - 🟡 **Test-Only** — referenced only in `test/`
  - ⚪ **Public API Export** — re-exported via `__init__.py`/`__all__` without internal callers
  - ⚫ **Unreferenced (Static)** — no static references found inside this repository
