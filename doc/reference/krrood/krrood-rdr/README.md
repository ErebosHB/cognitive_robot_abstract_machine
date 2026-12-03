[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-rdr` — Ripple Down Rules Incremental Knowledge Acquisition & Code-Generating Classifiers

## 1. Overview & Role in CRAM

`krrood-rdr` (`krrood.ripple_down_rules`) implements **Ripple Down Rules (RDR)**—an incremental, case-driven knowledge acquisition and rule-based classification framework covering **Single-Class RDR (`SingleClassRDR` / SCRDR)**, **Multi-Class RDR (`MultiClassRDR` / MCRDR)**, and **General RDR (`GeneralRDR` / GRDR)** with iterative forward chaining across heterogeneous attributes. Instead of authoring monolithic rule bases up front, domain experts refine rules incrementally whenever a classifier misclassifies a case, comparing the new case side-by-side against the firing rule's stored `corner_case` to supply a differentiating Python condition and/or conclusion.

A signature architectural feature of `krrood-rdr` is **bidirectional Python code generation (`RDRWithCodeWriter`)**: every fitted RDR tree compiles into readable, standalone Python source modules (`<model>.py` containing nested `if`/`elif`/`else` logic and `<model>_defs.py` containing typed `conditions_<uid>` / `conclusion_<uid>` helper functions) that can be version-controlled, debugged directly, hand-edited, and parsed back into an in-memory `Rule` tree via AST (`TreeBuilder` / `from_python` / `update_from_python`).

In live CRAM production, `krrood-rdr` powers **`semantic_digital_twin`'s semantic reasoning engine** (`CaseReasoner` and `WorldReasoner`), which executes the generated `world_rdr` (`GeneralRDR` + `world_semantic_annotations_mcrdr`) to automatically infer semantic annotations (handles, doors, drawers, containers, supporting surfaces, etc.) from a robot's kinematic `World`.

Dependencies: `krrood-core`, `krrood-code-generation`, `sqlalchemy`, `ipython`, `anytree`, `colorama`, `graphviz`, `omegaconf`, `pandas`, `pygments`, `requests`, `six`, `tabulate`, `networkx`.

## 2. Architecture & Subsystems

`krrood-rdr` comprises **16 substantive modules** (20 files total, **8,689 LOC**, **56 classes**, **427 callables**) organized into five subsystems:

1. **Core Classifier Engine & Bidirectional Code Generation (`rdr.py`, `rules.py`, `helpers.py`, `rdr_decorators.py`, ~3,414 LOC)**:
   - **Rule Nodes (`rules.py`)**: `Rule` (mirrored on `anytree.Node` with incoming `RDREdge` weight and runtime tracking flags `evaluated`, `fired`, `contributed`, `contributed_to_case_query`, `color`), edge mixins `HasAlternativeRule` and `HasRefinementRule`, mutually-exclusive `SingleClassRule`, and multi-class `MultiClassTopRule`, `MultiClassRefinementRule`, `MultiClassStopRule` (suppresses false conclusions), and `MultiClassFilterRule` (narrows a firing parent's multi-valued conclusion).
   - **Classifiers (`rdr.py`)**: Abstract `RippleDownRules` (`classify`, `fit`, `fit_case`, `save`, `load`, `render_evaluated_rule_tree`), `RDRWithCodeWriter` (`_write_to_python`, `from_python`, `update_from_python`), `TreeBuilder` (`ast.NodeVisitor` rebuilding rule trees from generated `if`/`elif`/`else` blocks), `SingleClassRDR`, `MultiClassRDR` (supporting `MCRDRMode.StopOnly`, `StopPlusRule`, and `StopPlusRuleCombined`), and `GeneralRDR` (orchestrating per-attribute SCRDR/MCRDR trees).
   - **Forward-Chaining & Decorators (`helpers.py`, `rdr_decorators.py`)**: `general_rdr_classify` runs a fixpoint classification loop across `classifiers_dict`, feeding newly inferred attributes back into the case via `update_case_in_case_query` until convergence. `RDRDecorator` wraps arbitrary Python functions/methods with an auto-managed `GeneralRDR` model.
2. **Case, Query & Compiled Expression Data Structures (`datastructures/{callable_expression,case,dataclasses,enums,field_info}.py`, ~1,594 LOC)**:
   - `CallableExpression` (`callable_expression.py`) wraps expert source code or concrete conclusions into `_get_value(case)` functions, prunes unused scope symbols via `get_used_scope`, analyzes AST nodes via `VariableVisitor`, compiles bytecode once, and enforces `conclusion_type` and `mutually_exclusive` contracts at runtime.
   - `Case` (`case.py`) is a case-insensitive `UserDict` mirroring keys as attributes alongside `CaseAttribute` (multi-valued list with scalar-aware `__eq__`), recursive `create_case` converters (handling plain objects, dicts, dataclasses, DataFrames, and SQLAlchemy `SQLTable` rows), and `show_current_and_corner_cases` side-by-side tabular formatting.
   - `CaseQuery`, `CaseConf`, and `RDRConclusion` (`dataclasses.py`) carry classification targets, resolved typing hints (`attribute_type`), and stack-based dependency tracking (`_record_dependency`).
   - `enums.py` defines `InferMode`, `ExitStatus`, `Editor`, `Category`, `Stop`, `PromptFor`, `MCRDRMode`, and `RDREdge`; `field_info.py` (`FieldInfo`) inspects dataclass field annotations with forward-reference fallback across `sys.modules`.
3. **Experts (`experts.py`, ~636 LOC)**:
   - Abstract `Expert` manages answer replay and `.py`/`.json` persistence delimited by `'===New Answer==='`.
   - `Human` drives interactive acquisition via `UserPrompt` (with replay mode `use_loaded_answers=True` for deterministic CI tests and legacy JSON-to-Python migration).
   - `AI` builds LLM prompts enriched with the complete source hierarchy of expected output types (`get_output_type_class_source`).
   - `Oracle` programmatically synthesizes `return case.<attr> == <val>` conditions by finding the first simple (`bool`/`int`/`float`/`str`/`None`) attribute distinguishing a case from its corner case (raising `NoDistinguishingAttributeFound` or `OracleCannotInferConclusionWithoutTarget`).
4. **Interactive Acquisition UI & Visualization (`user_interface/{prompt,ipython_custom_shell,template_file_creator,object_diagram}.py`, ~1,043 LOC)**:
   - `UserPrompt` (`prompt.py`) serializes interaction behind `shell_lock`, validates parsed ASTs and trial-executes `CallableExpression`s against the live case in a retry loop.
   - `IPythonShell` / `CustomInteractiveShell` / `MyMagics` (`ipython_custom_shell.py`) embed IPython with `return`-capturing `run_cell`, AST dependency slicing (`extract_dependencies`), line magics (`%edit`, `%load`, `%current_value`, `%show_rule_tree`, `%help`), and a non-TTY guard (`NonInteractiveTerminalError`).
   - `TemplateFileCreator` (`template_file_creator.py`) generates typed `edit_code_here.py` boilerplate files, launches PyCharm, VS Code, `code-server`, or `$RDR_EDITOR_CMD`, and reloads edited functions via `load_from_source`.
   - `object_diagram.py` (`generate_object_graph`) renders color-coded Graphviz SVG HTML-table diagrams of arbitrary object graphs.
5. **Exceptions & Shared Utilities (`exceptions.py`, `utils.py`, ~1,985 LOC)**:
   - `exceptions.py` provides 7 `DataclassException` / `InputError` subclasses (`RDRLoadError`, `NoSavePathFoundForExpertAnswers`, `NoLoadPathFoundForExpertAnswers`, `NonInteractiveTerminalError`, `NoDistinguishingAttributeFound`, `OracleCannotInferConclusionWithoutTarget`, `NoUserInputOrConclusionForCallableExpression`).
   - `utils.py` houses shared helpers for collection coercion (`make_set`, `make_list`), AST backward slicing (`extract_dependencies`), SQLAlchemy/dataclass case copying (`copy_case`, `copy_orm_instance`), type-hint introspection, dynamic module reloading, terminal tables (`table_rows_as_str`), and filtered Graphviz/NetworkX tree export (`FilteredDotExporter`, `render_tree`, `draw_tree`).

```mermaid
flowchart TB
    subgraph Cases["Case & Expression Layer (datastructures/)"]
        OBJ["Domain Object / World / SQLTable / DataFrame"]
        CASE["Case & CaseAttribute (create_case)"]
        CQ["CaseQuery (target, attribute_type, scope)"]
        CE["CallableExpression (AST + compiled _get_value)"]
        OBJ --> CASE --> CQ
        CE --> CQ
    end

    subgraph Engine["RDR Classifier & Rule Trees (rdr.py & rules.py)"]
        GRDR["GeneralRDR (per-attribute SCRDR / MCRDR dict)"]
        SCRDR["SingleClassRDR -> SingleClassRule (refinement / alternative)"]
        MCRDR["MultiClassRDR -> MultiClassTopRule / StopRule / FilterRule"]
        FC["general_rdr_classify (fixpoint loop in helpers.py)"]
        GRDR --> SCRDR
        GRDR --> MCRDR
        GRDR --> FC
    end

    subgraph CodeGen["Bidirectional Python CodeGen"]
        PY["Generated <model>.py + <model>_defs.py"]
        TB["TreeBuilder (AST parser for from_python / update_from_python)"]
        Engine -- "save / _write_to_python" --> PY
        PY -- "from_python / update_from_python" --> TB --> Engine
    end

    subgraph Acquisition["Experts & Interactive UI (experts.py & user_interface/)"]
        EXP["Expert: Human / AI / Oracle"]
        UP["UserPrompt -> IPythonShell + MyMagics"]
        TFC["TemplateFileCreator (PyCharm / VSCode / code-server)"]
        VIZ["FilteredDotExporter / render_tree / generate_object_graph"]
        EXP --> UP --> TFC
    end

    CQ --> Engine
    Engine -- "misclassification -> ask_for_conditions / conclusion" --> EXP
    EXP -- "new CallableExpression" --> CE
    Engine --> VIZ
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **427 total callables** across 16 substantive modules:
- **6** `ACTIVE_CROSS_PACKAGE`
- **263** `ACTIVE_INTRA_PACKAGE`
- **74** `ACTIVE_POLYMORPHIC_OVERRIDE` (rule subclasses, RDR subclasses, expert subclasses, AST visitors, exception methods)
- **25** `ACTIVE_FRAMEWORK_HOOK`
- **6** `TEST_ONLY`
- **47** `UNREFERENCED` + **6** `FRAMEWORK_HOOK_INACTIVE_CLASS` (53 total)

### Live Cross-Package Production Workflows (`semantic_digital_twin`)

`krrood-rdr` has one high-value, live production integration in **`semantic_digital_twin`**:

1. **Semantic World Reasoning (`CaseReasoner` & `WorldReasoner`)**:
   - `semantic_digital_twin/reasoning/reasoner.py` (`CaseReasoner.rdr`, `CaseReasoner.reason`) instantiates `GeneralRDR(save_dir=..., model_name=f'{cls}_rdr')` and executes `RippleDownRules.classify(case=self.case, modify_case=True)` (2 cross-package calls, 19 test hits).
   - `semantic_digital_twin/reasoning/world_reasoner.py` (`WorldReasoner.reason`, `infer_semantic_annotations`) caches reasoning against the `World` model version and calls `self.reasoner.rdr.classify(case=self.world)` to infer and attach `SemanticAnnotation` instances to the world.
2. **Generated Standalone World RDR Modules (`world_rdr/`)**:
   - `semantic_digital_twin/reasoning/world_rdr/world_rdr.py` (generated by `GeneralRDR._write_to_python`) directly imports and invokes `create_case` (2 cross-package calls) and `general_rdr_classify` (1 cross-package call).
   - `semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py` (generated by `MultiClassRDR._write_to_python`) directly calls `make_set` (**20 cross-package calls**) and `create_case` to accumulate inferred semantic annotations across all firing top rules.

### Test-Only, Dynamically Dispatched & Unreferenced Callables

- **Test-Only (6)**:
  - `RippleDownRules.fit` (13 test hits) and `RippleDownRules.load` (6 test hits) — core training and persistence APIs exercised throughout `test/krrood_test/test_ripple_down_rules/` (with production models currently shipped pre-generated in `semantic_digital_twin/reasoning/world_rdr/`).
  - `CustomInteractiveShell.run_cell`, `TemplateFileCreator.load`, `generate_object_graph`, and `utils.flatten_list`.
- **Dynamically Dispatched / Framework-Invoked (flagged `UNREFERENCED` statically)**:
  - `MyMagics.{edit, load, current_value, show_rule_tree, help}` — registered with `@line_magic` and dispatched dynamically by IPython when interactive human experts type `%edit`, `%load`, etc.
  - `Rule.color` — accessed dynamically via `getattr(node, 'color', 'white')` inside `render_tree`.
  - `Rule._post_detach` — `anytree.NodeMixin` detachment hook.
- **Unreferenced / Inactive Legacy or Experimental Utilities (remaining ~40 `UNREFERENCED` + 6 `FRAMEWORK_HOOK_INACTIVE_CLASS`)**:
  - Function-wrapping decorators (`RDRDecorator.decorator`, `MockRDRDecorator`) not currently attached to production functions.
  - Introspection/helper classes and utilities: `FieldInfo` (`field_info.py`, 6 property predicates + `__init__`), `RDRConclusion` (`__hash__`, `__eq__`), `CaseAttributeValue.__hash__`, `IDGenerator.__call__`, `utils.ask_llm` (local Ollama prototype), `utils.filter_data`, `utils.get_attribute_name`, `utils.get_attribute_values_transitively`, `Category.{from_strs, as_dict}`, `Case.from_obj`, `CaseAttribute.{from_obj, as_dict}`, and `Expert._save_to_json` (legacy JSON answer writer superseded by `_save_to_python`).

## 4. Key Classes & Abstractions

| Class / Function | Module | Role & Key Details |
|---|---|---|
| `RippleDownRules` / `RDRWithCodeWriter` | `rdr.py` | Base classifier and bidirectional Python code generator (`classify`, `fit`, `fit_case`, `save`, `load`, `from_python`, `update_from_python`, `render_evaluated_rule_tree`). |
| `SingleClassRDR` / `MultiClassRDR` / `GeneralRDR` | `rdr.py` | Concrete mutually-exclusive (SCRDR), multi-label with stop/filter refinements (MCRDR), and multi-attribute forward-chaining (GRDR) classifiers. |
| `TreeBuilder` | `rdr.py` | `ast.NodeVisitor` reconstructing in-memory `Rule` trees from generated Python `if`/`elif`/`else` classifier code. |
| `Rule` / `SingleClassRule` / `MultiClassTopRule` / `MultiClassStopRule` / `MultiClassFilterRule` | `rules.py` | `anytree`-backed decision-tree nodes tracking corner cases, evaluation/contribution flags, color states, incremental `fit_rule`, and Python source emission. |
| `CallableExpression` / `VariableVisitor` | `datastructures/callable_expression.py` | Compiles expert Python snippets or values into scope-pruned, return-type-checked `_get_value(case)` callables. |
| `Case` / `CaseAttribute` / `create_case` | `datastructures/case.py` | Case-insensitive attribute-mirroring dictionary and recursive object/ORM/DataFrame converter with corner-case comparison tables. |
| `CaseQuery` / `CaseConf` / `RDRConclusion` | `datastructures/dataclasses.py` | Encapsulates a case, target attribute, normalized type hints, conditions, target expression, and rule-tree reference. |
| `Expert` / `Human` / `AI` / `Oracle` | `experts.py` | Knowledge-acquisition expert backends supporting interactive prompting, recorded Python answer replay, LLM assistance, and deterministic corner-case differencing. |
| `UserPrompt` / `IPythonShell` / `TemplateFileCreator` | `user_interface/*` | Interactive terminal/IDE workflow combining embedded IPython, backward AST dependency slicing, and external editor launch/reload. |
| `general_rdr_classify` / `make_set` / `FilteredDotExporter` / `render_tree` | `helpers.py`, `utils.py` | Fixpoint multi-classifier execution loop, cross-package set normalization, and color-coded Graphviz/Matplotlib rule-tree visualization. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **20 Python files** and **427 functions/methods** (368 active, 6 test-only, 53 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.ripple_down_rules` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.ripple_down_rules._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| `krrood.ripple_down_rules.datastructures` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.ripple_down_rules.datastructures.callable_expression`](modules/krrood/ripple_down_rules/datastructures/callable_expression.md) | [`callable_expression.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py) | 3 | 24 | 22 | 0 | 2 | Wraps expert-authored Python source snippets or constant conclusions into executable, AST-analyzed `CallableExpression` objects... |
| [`krrood.ripple_down_rules.datastructures.case`](modules/krrood/ripple_down_rules/datastructures/case.md) | [`case.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py) | 3 | 22 | 18 | 0 | 4 | Defines the runtime `Case` container (a case-insensitive `UserDict` mirroring keys as attributes), `CaseAttribute` (multi-value... |
| [`krrood.ripple_down_rules.datastructures.dataclasses`](modules/krrood/ripple_down_rules/datastructures/dataclasses.md) | [`dataclasses.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py) | 3 | 26 | 24 | 0 | 2 | Defines core RDR query and conclusion dataclasses: `CaseQuery` (bundling the case, target attribute name, resolved type hints, ... |
| [`krrood.ripple_down_rules.datastructures.enums`](modules/krrood/ripple_down_rules/datastructures/enums.md) | [`enums.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py) | 8 | 7 | 4 | 0 | 3 | Centralizes the enumerations governing RDR behavior, UI interaction, and graph semantics: `InferMode` (`Auto`, `Always`, `Never... |
| [`krrood.ripple_down_rules.datastructures.field_info`](modules/krrood/ripple_down_rules/datastructures/field_info.md) | [`field_info.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py) | 2 | 9 | 2 | 0 | 7 | Provides dataclass field introspection (`FieldInfo`) that resolves forward-referenced type annotations (falling back to `manual... |
| [`krrood.ripple_down_rules.exceptions`](modules/krrood/ripple_down_rules/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py) | 7 | 14 | 14 | 0 | 0 | Defines seven `DataclassException` / `InputError` types raised across RDR model loading, expert persistence, interactive shell ... |
| [`krrood.ripple_down_rules.experts`](modules/krrood/ripple_down_rules/experts.md) | [`experts.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py) | 4 | 26 | 25 | 0 | 1 | Implements the `Expert` hierarchy that supplies differentiating rule conditions and conclusions during RDR fitting: abstract `E... |
| [`krrood.ripple_down_rules.helpers`](modules/krrood/ripple_down_rules/helpers.md) | [`helpers.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py) | 1 | 11 | 7 | 0 | 4 | Provides execution and method-wrapping helpers for RDR classification: `general_rdr_classify` (fixpoint loop across a `classifi... |
| [`krrood.ripple_down_rules.rdr`](modules/krrood/ripple_down_rules/rdr.md) | [`rdr.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py) | 8 | 113 | 105 | 2 | 6 | Core RDR classifier engine implementing `RippleDownRules`, `RDRWithCodeWriter`, `SingleClassRDR` (SCRDR), `MultiClassRDR` (MCRD... |
| [`krrood.ripple_down_rules.rdr_decorators`](modules/krrood/ripple_down_rules/rdr_decorators.md) | [`rdr_decorators.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py) | 1 | 6 | 3 | 0 | 3 | Implements `RDRDecorator`, a dataclass decorator that wraps any Python function or method with a `GeneralRDR` model persisted u... |
| [`krrood.ripple_down_rules.rules`](modules/krrood/ripple_down_rules/rules.md) | [`rules.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py) | 8 | 47 | 44 | 0 | 3 | Defines the rule node hierarchy backing RDR decision trees using `anytree.Node`: abstract `Rule`, edge mixins `HasAlternativeRu... |
| `krrood.ripple_down_rules.user_interface` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.ripple_down_rules.user_interface.ipython_custom_shell`](modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md) | [`ipython_custom_shell.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py) | 3 | 12 | 6 | 1 | 5 | Implements the embedded interactive IPython expert shell (`IPythonShell`, `CustomInteractiveShell`, and `MyMagics`) used by `Us... |
| [`krrood.ripple_down_rules.user_interface.object_diagram`](modules/krrood/ripple_down_rules/user_interface/object_diagram.md) | [`object_diagram.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py) | 0 | 3 | 2 | 1 | 0 | Generates color-coded Graphviz SVG object diagrams (`generate_object_graph`, `get_colored_value`, `is_simple`) from arbitrary P... |
| [`krrood.ripple_down_rules.user_interface.prompt`](modules/krrood/ripple_down_rules/user_interface/prompt.md) | [`prompt.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py) | 1 | 7 | 7 | 0 | 0 | Implements `UserPrompt`, which serializes terminal interaction behind a `shell_lock` and orchestrates prompting a human expert ... |
| [`krrood.ripple_down_rules.user_interface.template_file_creator`](modules/krrood/ripple_down_rules/user_interface/template_file_creator.md) | [`template_file_creator.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py) | 1 | 20 | 19 | 1 | 0 | Implements `TemplateFileCreator` and editor launch utilities (`is_port_in_use`, `detect_available_editor`, `start_code_server`)... |
| [`krrood.ripple_down_rules.utils`](modules/krrood/ripple_down_rules/utils.md) | [`utils.py`](../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py) | 3 | 80 | 66 | 1 | 13 | Large shared utility library (1,812 LOC) supporting all RDR subsystems: collection normalization (`make_set`—heavily called cro... |
<!-- END_MODULE_INDEX -->
