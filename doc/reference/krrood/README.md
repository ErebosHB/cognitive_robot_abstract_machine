[Master Index](../README.md) / [Active Usage Map](../active_usage.md)

# KRROOD — Knowledge Representation & Reasoning with Object-Oriented Design

`krrood` is the foundational knowledge representation, symbolic reasoning, serialization, ORM, symbolic mathematics, and probabilistic modeling framework underlying the entire CRAM cognitive architecture. It is organized as a meta-package (`krrood`) aggregating **14 modular `krrood-*` distributions** (plus a small root directory with plugin samples).

> **Isolation Architecture:** By repository invariant (`KrroodIsolationRules` in `agent_rules.py`), `krrood` and all its tests never import higher-level CRAM packages (`semantic_digital_twin`, `cramph`, `giskardpy`, `coraplex`, `robokudo`, `segmind`, `physics_simulators`, `experiments`). Its sole workspace dependency is `krrood_compute_resources`. Every higher-level package in CRAM builds directly on `krrood` (**2,289 exact cross-package calls** from other packages into `krrood`).

## Subpackage Architecture

```mermaid
flowchart TD
    core["krrood-core (Dataclass patterns, ClassDiagram, SymbolGraph, Exceptions)"]
    ser["krrood-serialization (DataclassJSONSerializer, to_json/from_json)"]
    codegen["krrood-code-generation (AST/Jinja code generators)"]
    rx["krrood-rustworkx-utils (RWXNode, GraphVisualizer)"]
    sym["krrood-symbolic-math (CasADi SymbolicMathType, matrices, compilation)"]
    re["krrood-random-events (Intervals, Sets, Variables, ProductAlgebra)"]
    pm["krrood-probabilistic-models (Probabilistic Circuits, Distributions, JPTs, BN)"]
    eql["krrood-eql (Entity Query Language, Rule Engine, Matchers)"]
    orm["krrood-ormatic (Automatic SQLAlchemy ORM Generation & EQL-SQL Bridge)"]
    prob["krrood-probabilistic (Parametrization, Model Factories, EQL-Prob Integration)"]
    rdr["krrood-rdr (Ripple-Down Rules Incremental Knowledge Acquisition)"]
    onto["krrood-ontomatic (OWL/RDF Ontology Loading & Python Class Generation)"]
    plan["krrood-planning (Task/Symbolic Planning Primitives)"]
    dev["krrood-development-tools (krrood CLI, AGENTS.md/Skills Gen, Code Checkers, CI Selector)"]

    ser --> core
    codegen --> core
    rx --> core
    sym --> core
    eql --> core
    eql --> rx
    eql --> ser
    orm --> core
    orm --> codegen
    orm --> eql
    onto --> core
    onto --> codegen
    plan --> core
    plan --> eql
    pm --> re
    pm --> rx
    pm --> ser
    prob --> eql
    prob --> pm
    rdr --> core
    rdr --> codegen
    dev --> core
```

## What Is Currently Used Across CRAM

Empirical cross-package call analysis shows the highest-traffic `krrood` capabilities actively consumed by the rest of the CRAM stack:

1. **JSON Serialization (`krrood-serialization`)**: `to_json`, `from_json`, `DataclassJSONSerializer`, and `SubclassJSONSerializer` (**185+ exact cross-package calls**) serialize worlds, statecharts, motion tasks, beliefs, and ROS sync payloads across `semantic_digital_twin`, `cramph`, `giskardpy`, `coraplex`, `robokudo`, and `experiments`.
2. **Core Patterns & Exceptions (`krrood-core`)**: `FieldMetadata.as_dict`, `DataclassException`, `classproperty`, `SubClassSafeGeneric`, `DataclassFieldDescriptor`, `SymbolGraph`, and `ClassDiagram` form the structural spine of every CRAM package.
3. **Entity Query Language (`krrood-eql`)**: `variable`, `a`/`an`, `entity`, `an_entity`, `and_`/`or_`/`not_`, `in_`, `the`, and the symbolic rule engine (**350+ cross-package calls**) drive world querying in `semantic_digital_twin`, plan parameter resolution in `coraplex`, event detection in `segmind`, and benchmarks in `experiments`.
4. **Symbolic Math (`krrood-symbolic-math`)**: `SymbolicMathType.to_np`, `Vector`, `Matrix`, `FloatVariable`, and CasADi compilation power `krrood_spatial_math`, kinematic chains in `semantic_digital_twin`, and QP constraint generation in `giskardpy`.
5. **Automatic ORM (`krrood-ormatic`)**: Generates `ormatic_interface.py` SQLAlchemy mappings for 7 workspace packages (`krrood.probabilistic_models`, `semantic_digital_twin`, `cramph`, `segmind`, `giskardpy`, `coraplex`, `experiments`) via `scripts/regenerate_all_orm.py`.
6. **Probabilistic Reasoning (`krrood-random-events`, `krrood-probabilistic-models`, `krrood-probabilistic`)**: Probabilistic circuits (both rustworkx-based and tensorized PyTorch/JAX-style layers), distributions, JPTs, and Bayesian networks used in `experiments` (circuit learning) and `coraplex` / `semantic_digital_twin` reasoning.
7. **Developer & CI Tooling (`krrood-development-tools`)**: Installed `krrood` CLI running pre-commit formatting (`krrood format`), rule checking (`krrood check`), `AGENTS.md` generation (`krrood agents-md`), skill generation (`krrood skills`), and CI job selection.

## Subpackage Reference Guides

| Subpackage | Files | Callables | Active | Test-Only | Unref | Primary Role |
|---|---:|---:|---:|---:|---:|---|
| [`krrood-core`](krrood-core/README.md) | 46 | 441 | 406 | 5 | 30 | Core OOP patterns, exceptions, `ClassDiagram`, `SymbolGraph`, source analysis |
| [`krrood-serialization`](krrood-serialization/README.md) | 9 | 82 | 80 | 1 | 1 | Dataclass JSON round-trip serialization (`DataclassJSONSerializer`, `SubclassJSONSerializer`) |
| [`krrood-code-generation`](krrood-code-generation/README.md) | 15 | 64 | 58 | 3 | 3 | Code generation utilities used by ORMatic, Ontomatic, and RDR |
| [`krrood-rustworkx-utils`](krrood-rustworkx-utils/README.md) | 12 | 99 | 93 | 1 | 5 | `RWXNode` tree/DAG abstraction and graph visualization on top of `rustworkx` |
| [`krrood-symbolic-math`](krrood-symbolic-math/README.md) | 5 | 269 | 243 | 11 | 15 | CasADi-backed symbolic scalars, vectors, matrices, differentiation, and compilation |
| [`krrood-eql`](krrood-eql/README.md) | 157 | 1,717 | 1,627 | 64 | 26 | Entity Query Language (EQL), symbolic query AST, matchers, rule engine, and evaluators |
| [`krrood-ormatic`](krrood-ormatic/README.md) | 35 | 487 | 456 | 1 | 30 | Automated SQLAlchemy ORM generator from Python dataclasses and EQL-to-SQL bridge |
| [`krrood-ontomatic`](krrood-ontomatic/README.md) | 14 | 155 | 138 | 5 | 12 | OWL/RDF ontology import, inspection, and Python dataclass generation |
| [`krrood-planning`](krrood-planning/README.md) | 7 | 60 | 54 | 4 | 2 | Generic planning abstractions built on `krrood-core` and `krrood-eql` |
| [`krrood-random-events`](krrood-random-events/README.md) | 11 | 186 | 181 | 3 | 2 | Continuous/discrete variables, intervals, sets, and product-algebra events |
| [`krrood-probabilistic-models`](krrood-probabilistic-models/README.md) | 170 | 2,128 | 2,002 | 70 | 56 | Probabilistic circuits (rx & tensorized), distributions, JPTs, Bayesian networks, GUI |
| [`krrood-probabilistic`](krrood-probabilistic/README.md) | 24 | 227 | 215 | 12 | 0 | Probabilistic parametrization, model factories, and EQL-probabilistic integration |
| [`krrood-rdr`](krrood-rdr/README.md) | 20 | 427 | 368 | 6 | 53 | Ripple-Down Rules (SCRDR/MCRDR/GeneralRDR) incremental rule acquisition |
| [`krrood-development-tools`](krrood-development-tools/README.md) | 41 | 195 | 184 | 3 | 8 | `krrood` CLI, AST rule checkers, `AGENTS.md`/skills/issue-form generators, CI job selector |
| [`krrood` (root meta-package)](krrood/README.md) | 2 | 4 | 3 | 0 | 1 | Meta-package wiring and PyCharm plugin sample |
