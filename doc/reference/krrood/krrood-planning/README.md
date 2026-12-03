[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-planning` — Declarative Symbolic Planning Over Entity Queries

## 1. Overview & Role in CRAM

`krrood-planning` (`krrood.planning`) provides a lightweight, purely functional symbolic planning layer built directly on top of `krrood-core` and `krrood-eql` (`krrood.entity_query_language`). Rather than introducing a separate PDDL-style string domain language, it lets developers model planning domains using ordinary Python dataclasses (`Symbol` objects) and express facts, preconditions, and effects directly as EQL symbolic expressions.

Its central design invariant is **non-destructive hypothetical state layering**: a planning `State` subclasses EQL's `TermReader` and overlays fluent assignments, collection insertions, newly created objects, and removed objects on top of live Python objects *without ever mutating the live objects or `SymbolGraph`*. Any standard EQL query (`a(...)`, `an(...)`, `set_of(...)`, predicates, quantifiers) can therefore be evaluated directly against hypothetical future states via `.tolist(state=state)` or `.evaluate(state=state)`.

At the current stage of CRAM development, `krrood-planning` is a **self-contained, test-verified foundational subpackage** (**0 non-test importers** across other packages, **5 test/dataset files**, **129 test call hits**) designed as the symbolic action/state substrate for future integration with task planning (`coraplex`) and reasoning layers.

Dependencies: `krrood-core` and `krrood-eql`.

## 2. Architecture & Subsystems

`krrood-planning` comprises **5 substantive modules** (7 files total, **1,147 LOC**, **22 classes**, **60 callables**):

1. **Immutable Planning States (`state.py`, ~311 LOC)**:
   - `State` is a frozen, hashable dataclass implementing EQL's `TermReader` interface (`value_of_term`, `existing_values`, `added_instances_of`, `without_removed_objects`).
   - Tracks four orthogonal immutable overlays:
     - `assignments: dict[GroundTerm, Any]` — overridden fluent values for attribute/predicate ground terms (once assigned, a derived EQL predicate keeps its assigned value instead of recomputing from inputs).
     - `insertions: dict[GroundTerm, CollectionInsertion]` — ordered element insertions layered atop a collection ground term's assigned or live value (dropped if a later assignment replaces the entire collection).
     - `added_objects: dict[int, Any]` — hypothetical objects created during planning (keyed by `id()`), automatically included in unbounded EQL variable domains.
     - `removed_objects: dict[int, Any]` — hypothetical objects removed during planning (keyed by `id()`), automatically stripped from EQL variable domains and element-sequence collection reads (`without_removed_objects`), though literals still name them.
   - Exposes functional transition builders returning new `State` instances: `add_facts`, `apply_effects`, `apply_action`, `add_objects`, and `remove_objects`. Validates single-effect conflicting assignments (`ConflictingAssignments`) and rejects actions referencing removed objects (`KnowledgeActionParameterIsRemoved`) or unsatisfied preconditions (`KnowledgeActionIsNotApplicable`).
2. **Declarative Actions (`assertive_knowledge_action.py`, ~112 LOC)**:
   - `AssertiveKnowledgeAction` (abstract dataclass) models parameterized planning operators where dataclass `init` fields (`parameters`, `parameter_values`) are the action parameters and subclasses implement `precondition() -> ConditionType` and `effects() -> list[Effect]`.
   - `applicable_actions()` synthesizes an EQL query `an(inference(cls)(**variables)).where(cls(**variables).precondition())`, binding each parameter to a `variable(...)` over its declared field type (`get_field_type_endpoint`) so evaluating `.tolist(state=state)` enumerates every valid ground action in `state`.
   - `to_symbolic()` lifts a concrete ground action's parameter objects into EQL `Literal` expressions so the exact same `precondition()` and `effects()` methods run for both applicability checking (`ConditionEvaluation.from_condition`) and effect computation.
3. **Facts & Term Validation (`fact.py`, ~160 LOC)**:
   - `Fact` (frozen dataclass) parses EQL conditions via `Fact.from_condition` from three forms: `ground_term_expr == value`, `Predicate(...)` (`value=True`), or `not_(Predicate(...))` (`value=False`), rejecting non-equality comparisons (`ComparisonIsNotAnEquality`) and non-fact conditions (`ConditionIsNotAFact`).
   - Supports both constant right-hand sides (`block.support.clear == True`) and symbolic value expressions evaluated alongside operands (`block.name == block.support.name`).
   - `check_term_can_change` and `assignments` enforce three safety invariants before emitting `{GroundTerm: value}` maps: the term must exist (`MissingGroundTerm`), setting it must not bypass custom Python setter code (`AssignmentBypassesSetter`), and the assigned value must match the `ClassDiagram` type (`AssignedValueHasWrongType`).
4. **Effects & Change Payloads (`effect.py`, ~246 LOC)**:
   - Immutable payloads: `CollectionInsertion` (copy-on-insert for mutable sequences, mutable sets, and immutable collections; composable via `extend`) and `StateChange` (bundling `assignments`, `insertions`, `added_objects`, and `removed_objects`).
   - Abstract `Effect` base class with optional universal/conditional filter `condition: ConditionType | None`. `get_change_to_state_query()` builds `set_of(*selected_expressions).distinct()` (optionally `.where(self.condition)`) so quantified and conditional effects evaluate natively in EQL against the pre-action `State`.
   - Four concrete effects:
     - `Assignment(fact=...)` — assigns ground terms specified by a `Fact`.
     - `ElementInsertion(collection=..., element=...)` — appends/adds elements to a collection ground term while verifying `CollectionKind.ELEMENT_SEQUENCE` (`ValueIsNotACollection`) and element type (`InsertedElementHasWrongType`).
     - `ObjectCreation(objects=...)` (subclassing `ObjectsEffect`) — adds newly constructed objects (e.g., via `inference(..., _persist_instance_=False)` so planned objects stay out of the live `SymbolGraph`).
     - `ObjectRemoval(objects=...)` (subclassing `ObjectsEffect`) — marks objects as removed from domains and collections.
5. **Structured Exceptions (`exceptions.py`, ~318 LOC)**:
   - Eleven `DataclassException` subclasses covering fact parsing/validation (`ConditionIsNotAFact`, `ComparisonIsNotAnEquality`, `FactHasVariables`, `MissingGroundTerm`, `AssignmentBypassesSetter`, `AssignedValueHasWrongType`, `ConflictingAssignments`), collection insertions (`InsertedElementHasWrongType`, `ValueIsNotACollection`), and action application (`KnowledgeActionIsNotApplicable`, `KnowledgeActionParameterIsRemoved`).

```mermaid
flowchart TB
    subgraph Domain["Python Domain & EQL (krrood-core / krrood-eql)"]
        SYM["Live Symbol Dataclasses & SymbolGraph (Untouched)"]
        EQL["EQL Queries, Predicates, GroundTerm & ConditionEvaluation"]
        TR["TermReader Interface"]
    end

    subgraph ActionLayer["Declarative Actions (assertive_knowledge_action.py)"]
        AKA["AssertiveKnowledgeAction (init fields = parameters)"]
        APP["applicable_actions() -> an(inference(cls)(**vars)).where(precondition)"]
        TOSYM["to_symbolic() -> Literal-lifted ground action"]
        AKA --> APP
        AKA --> TOSYM
    end

    subgraph EffectLayer["Facts & Effects (fact.py & effect.py)"]
        FACT["Fact (from_condition, assignments, check_term_can_change)"]
        EFF["Effect.get_change_to_state_query() -> set_of(...).distinct().where(condition)"]
        ASS["Assignment"]
        INS["ElementInsertion -> CollectionInsertion"]
        CRE["ObjectCreation"]
        REM["ObjectRemoval"]
        SC["StateChange (assignments, insertions, added_objects, removed_objects)"]
        EFF --> ASS --> FACT --> SC
        EFF --> INS --> SC
        EFF --> CRE --> SC
        EFF --> REM --> SC
    end

    subgraph StateLayer["Immutable Overlay State (state.py)"]
        ST["State (frozen, hashable TermReader)"]
        ST2["Next State (new immutable instance)"]
        ST -- "apply_action / apply_effects / add_facts" --> ST2
    end

    TR --> ST
    SYM -. "fallback live values" .-> ST
    ST -- "evaluate(state=self)" --> EQL
    APP -- "enumerates ground actions" --> EQL
    TOSYM -- "checks precondition()" --> EQL
    TOSYM -- "evaluates effects()" --> EFF
    SC -- "_apply_change_" --> ST2
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **60 total callables** across 5 substantive modules:
- **0** `ACTIVE_CROSS_PACKAGE` (**0 exact cross-package production call hits**, **4 inferred production hits**, **129 test hits**)
- **22** `ACTIVE_INTRA_PACKAGE` (**26 exact same-package production hits**)
- **32** `ACTIVE_POLYMORPHIC_OVERRIDE` (implementations of `TermReader`, `Effect`, and `DataclassException` abstract methods)
- **4** `TEST_ONLY`
- **1** `UNREFERENCED` + **1** `FRAMEWORK_HOOK_INACTIVE_CLASS` (2 total)

### Test-Verified End-to-End Workflows

`krrood-planning` is currently exercised exclusively by its dedicated test suite (`test/krrood_test/dataset/stacking_blocks.py` and `test/krrood_test/test_planning/test_{assertive_knowledge_action,effect,state}.py`), demonstrating the complete symbolic planning loop:

1. **Hypothetical State Initialization (`State.add_facts`, 50 test hits)**: Seeds or updates a `State` from equality facts, predicates, or negated predicates without touching the underlying Python objects.
2. **Action Enumeration (`AssertiveKnowledgeAction.applicable_actions`, 7 test hits)**: Evaluates an action class's synthesized EQL query against a `State` (e.g., `Stack`, `MoveToTable`, `PutOnTray`, object-creating/removing actions in `stacking_blocks.py`) to enumerate all valid ground actions whose preconditions hold in that state.
3. **Functional State Progression (`State.apply_action`, 22 test hits)**: Validates that no action parameter is removed in `state`, checks the lifted precondition via `ConditionEvaluation.from_condition`, computes all `Effect` changes against the pre-action state simultaneously (catching `ConflictingAssignments`), and returns the successor `State` (suitable for graph search / visited-state sets thanks to `State.__hash__` and immutability).
4. **Ground-Term Inspection (`Fact.ground_term`, 4 test hits)**: Extracts the single `GroundTerm` from a literal-only fact (raising `FactHasVariables` when free variables are present).

### Test-Only & Unreferenced Callables

- **Test-Only (4)**:
  - `State.add_facts` (50 test hits), `State.apply_action` (22 test hits), `AssertiveKnowledgeAction.applicable_actions` (7 test hits), and `Fact.ground_term` (4 test hits) — these are the primary public entry points of `krrood-planning`, classified `TEST_ONLY` solely because no production package outside `krrood-planning` currently imports `krrood.planning`.
- **Unreferenced (1)** + **Inactive Framework Hook (1)**:
  - `CollectionInsertion.extend` (`UNREFERENCED` by static call matching, though invoked directly inside `State._apply_change_` at `state.py:214` whenever multiple `ElementInsertion` effects append to the same collection ground term).
  - `State.__hash__` (`FRAMEWORK_HOOK_INACTIVE_CLASS`) — enables storing immutable `State` instances in sets and dicts (e.g., closed sets in forward state-space search), flagged because `State` currently has no production callers.

## 4. Key Classes & Abstractions

| Class | Module | Role & Key Details |
|---|---|---|
| `State` | `state.py` | Frozen, hashable `TermReader` overlaying `assignments`, `insertions`, `added_objects`, and `removed_objects` on top of live objects; exposes `add_facts`, `apply_effects`, `apply_action`, `add_objects`, and `remove_objects`. |
| `AssertiveKnowledgeAction` | `assertive_knowledge_action.py` | Abstract declarative planning operator whose `init` dataclass fields are action parameters; provides `precondition()`, `effects()`, `applicable_actions()`, and `to_symbolic()`. |
| `Fact` | `fact.py` | Immutable parser/validator turning EQL equality and predicate expressions into validated `{GroundTerm: value}` assignments while enforcing existence, setter-safety, and type-conformance checks. |
| `Effect` / `StateChange` / `CollectionInsertion` | `effect.py` | Abstract EQL-queried state transformation (`get_change_to_state_query`, `change_of_binding`) and immutable delta payloads. |
| `Assignment` / `ElementInsertion` / `ObjectsEffect` / `ObjectCreation` / `ObjectRemoval` | `effect.py` | Concrete declarative effects supporting conditional and universally quantified state updates, collection appends, and hypothetical object creation/deletion. |
| `ConditionIsNotAFact`, `ComparisonIsNotAnEquality`, `FactHasVariables`, `MissingGroundTerm`, `AssignmentBypassesSetter`, `AssignedValueHasWrongType`, `ConflictingAssignments`, `InsertedElementHasWrongType`, `ValueIsNotACollection`, `KnowledgeActionIsNotApplicable`, `KnowledgeActionParameterIsRemoved` | `exceptions.py` | Complete set of eleven `DataclassException` error types with structured diagnostics and correction hints for planning domain authoring and execution. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **7 Python files** and **60 functions/methods** (54 active, 4 test-only, 2 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.planning` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-planning/src/krrood/planning/__init__.py) | 0 | 0 | 0 | 0 | 0 | Domain-agnostic planning over the Entity Query Language. |
| `krrood.planning._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-planning/src/krrood/planning/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.planning.assertive_knowledge_action`](modules/krrood/planning/assertive_knowledge_action.md) | [`assertive_knowledge_action.py`](../../../../krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py) | 1 | 6 | 5 | 1 | 0 | Defines the abstract `AssertiveKnowledgeAction` dataclass representing declarative planning actions whose init fields are actio... |
| [`krrood.planning.effect`](modules/krrood/planning/effect.md) | [`effect.py`](../../../../krrood/krrood-planning/src/krrood/planning/effect.py) | 8 | 12 | 11 | 0 | 1 | Defines immutable change payloads (`CollectionInsertion`, `StateChange`) and the declarative `Effect` hierarchy (`Assignment`, ... |
| [`krrood.planning.exceptions`](modules/krrood/planning/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py) | 11 | 22 | 22 | 0 | 0 | Defines eleven `DataclassException` subclasses covering all validation and execution errors across fact parsing, effect evaluat... |
| [`krrood.planning.fact`](modules/krrood/planning/fact.md) | [`fact.py`](../../../../krrood/krrood-planning/src/krrood/planning/fact.py) | 1 | 6 | 5 | 1 | 0 | Implements the immutable `Fact` dataclass that parses EQL conditions (`expression == value`, `Predicate(...)`, or `not_(Predica... |
| [`krrood.planning.state`](modules/krrood/planning/state.md) | [`state.py`](../../../../krrood/krrood-planning/src/krrood/planning/state.py) | 1 | 14 | 11 | 2 | 1 | Implements the immutable, hashable `State` dataclass (subclassing EQL's `TermReader`) that layers fluent `assignments`, `insert... |
<!-- END_MODULE_INDEX -->
