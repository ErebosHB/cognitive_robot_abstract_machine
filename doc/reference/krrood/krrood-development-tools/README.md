[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-development-tools` — CLI, Rule-as-Code Checkers, Agent/Issue Generators & CI Selector

## 1. Overview & Role in CRAM

`krrood-development-tools` (`krrood.development_tools`) is the **engineering governance, pre-commit automation, and CI orchestration engine** of the CRAM monorepo. Installed as the `krrood` console script (`krrood = "krrood.development_tools.command_line:CommandLine.main"`), it turns repository conventions, AI-agent instructions, skill definitions, GitHub issue forms, and incremental CI test selection into executable, version-controlled Python dataclasses.

Every commit in CRAM runs **five of the six hooks** in `.pre-commit-config.yaml` directly through `krrood-development-tools`:
- `krrood format` — converges `ruff format` and `docformatter` without oscillation.
- `krrood check` — executes AST, runtime-reflection, core-boundary, and Ruff checkers scoped to git-staged or diff-changed lines.
- `krrood agents-md` — regenerates the repository-root `AGENTS.md` from `shipped_rules` + root `agent_rules.py`.
- `krrood skills` — regenerates `.claude/skills/*/SKILL.md` from root `agent_skills.py`.
- `krrood issue-forms` — regenerates `.github/ISSUE_TEMPLATE/*.yml` from `BugReportIssueForm` and repo-local forms.
- Plus `krrood issue-answer` for machine-reading structured sections from GitHub issue bodies in automated workflows.

Beyond the CLI, root repository automation scripts (`scripts/select_continuous_integration_jobs.py`, `scripts/run_library_tests.py`, `scripts/sync_version.py`, `agent_rules.py`, `agent_skills.py`, and `cognitive_robot_abstract_machine/orm_interface_imports.py`) import `krrood-development-tools` directly to compute affected CI matrices from git diffs and synchronize workspace versions.

## 2. Architecture & Subsystems

`krrood-development-tools` spans **41 Python files** (**6,524 LOC**, **119 classes**, **195 callables**) organized into six modular subsystems:

1. **CLI & Generated-File Infrastructure (`command_line.py`, `subcommand.py`, `generated_file.py`, `exceptions.py`)**:
   - `Subcommand` (`StrEnum`) enumerates all six subcommands (`format`, `agents-md`, `skills`, `issue-forms`, `issue-answer`, `check`).
   - `CommandLine.main` parses CLI options (`Option`) and follows pre-commit exit semantics (`ExitStatus`: `0` clean/unchanged, `1` modified/stale/violations).
   - Abstract `GeneratedFile` standardizes `path`, `text`, `is_current()`, and idempotent `write()`, shared across `AgentsInstructions`, `SkillInstructions`, and `IssueFormFile`.
2. **Convergent Formatter (`formatting.py`)**:
   - `Formatter` + `DocstringFormatter` run isolated `ruff format`, apply `docformatter` in a temporary directory, and re-run `ruff format`; docformatter's changes are kept only when Ruff converges on them, eliminating ruff/docformatter ping-pong loops.
3. **Rule-as-Code & Agent Instruction System (`agents/rule.py`, `rule_module.py`, `instructions.py`, `skill.py`, `repository_files.py`, `shipped_rules/` [10 modules])**:
   - Rules live as frozen `AgentRule(statement, details, checker)` members inside nested `Section` enums (`ClassNamedDeclaration`).
   - Ten shipped rule modules (`ask_the_developer`, `code_style`, `design_principles`, `documentation`, `entity_query_language`, `imports`, `rule_application`, `testing`, `type_hints`, `version_control`) pair human-readable prose directly with automated `CodeRuleChecker` instances, ensuring `AGENTS.md` and `krrood check` can never drift apart.
   - `RuleModule` dynamically discovers repository-local `Section`, `Skill`, and checker declarations from `agent_rules.py` / `agent_skills.py`; `AgentsInstructions` and `SkillInstructions` render them via `krrood-code-generation`'s `CodeGenerator`.
4. **Static & Hybrid Code Rule Checkers (`agents/checker.py`, `ruff_rules.py`, `core_boundary.py`, `docstring_presence.py`, `field_accessor_definition.py`, `leading_preposition.py`, `positional_parameters.py`, `prose_length.py`, `imported_module.py`, `excluded_files.py`)**:
   - `CodeRulesCheck` evaluates `CodeRuleChecker` implementations and filters `CodeRuleViolation` diagnostics against `ChangedLines` (`StagedLines` or `LinesChangedSince`, parsing zero-context git diff hunks with rename tracking) and `ExcludedFiles` (`[tool.krrood.check].exclude` regexes).
   - **AST / Token / Runtime Checkers**:
     - `PositionalFieldsChecker` (`@dataclass(kw_only=True)`, exempting `Enum` mixins) and `PositionalParametersChecker` (keyword-only parameters after `self`/`cls`, exempting dunders, properties, `@called_positionally`, installed base overrides via `InstalledCode`, and `ast.NodeVisitor.visit_*`).
     - `HandWrittenFieldAccessorChecker` (bans `__set__` outside `DataclassFieldDescriptor` and `@dataclass` property setters mirroring fields).
     - `MissingDocstringChecker` (verifies module/class/function/field docstrings, exempting concrete implementations of `ABCMeta` abstract methods via `ImportedModule`).
     - `ProseLengthChecker` (enforces <= 4 prose lines for docstrings and <= 3 lines for comments via `SourceProse` + `tokenize`).
     - `LeadingPrepositionChecker` (flags `as_`, `for_`, `with_`, `of_` prefixes using `krrood-eql`'s English `Prepositions`).
     - `CoreBoundaryChecker` (uses `krrood-core`'s `ModuleGraph` and `importlib.metadata` transitive requirement closures to enforce `[tool.krrood.core-boundary]`).
   - **Ruff Wrapper (`ruff_rules.py`)**: `RuffRuleChecker` drives `ruff.find_ruff_bin()` with 40+ typed `RuffRule` codes, `RuffSetting` overrides (banning `typing`, `Protocol`, relative imports, `unittest.TestCase`, `assert` outside tests, `global`, commented-out code, mutable defaults), and `CheckedModules` scopes (`EVERY_MODULE`, `TESTS`, `OUTSIDE_TESTS`).
5. **GitHub Issue Forms (`issue_forms/issue_form.py`, `bug_report.py`, `issue_form_files.py`, `exceptions.py`)**:
   - Declarative `IssueForm` + `TextArea` model rendering `.github/ISSUE_TEMPLATE/*.yml` via Jinja2 (`IssueFormFile`) and extracting structured Markdown/code-fence answers (`find_answer` / `read_answer`) for `krrood issue-answer`.
6. **Workspace & CI Job Selection (`pyproject.py`, `continuous_integration_jobs.py`)**:
   - `Pyproject.from_directory` parses PEP 621 metadata, dependencies, package dirs, and `[tool.uv.workspace].members`.
   - `Workspace`, `RepositoryTestSuite`, `ContinuousIntegrationJobLayout`, and `ContinuousIntegrationJobMatrix` intersect git-changed paths with uv workspace dependency closures, AST-derived `ModuleGraph` test import graphs, and `conftest.py` inheritance to schedule only affected GitHub Actions test jobs.

```mermaid
flowchart TB
    CLI["krrood CLI (CommandLine.main / Subcommand)"]

    subgraph Formatting["krrood format"]
        FMT["Formatter + DocstringFormatter (ruff and docformatter convergence)"]
    end

    subgraph Generation["GeneratedFile Renderers (CodeGenerator)"]
        AGM["AgentsInstructions (shipped_rules + agent_rules.py to AGENTS.md)"]
        SKL["SkillInstructions (agent_skills.py to SKILL.md)"]
        ISF["IssueFormFile (BugReportIssueForm to .github/ISSUE_TEMPLATE/*.yml)"]
        ISA["IssueForm.find_answer (krrood issue-answer)"]
    end

    subgraph Checking["krrood check (CodeRulesCheck)"]
        DIFF["ChangedLines (StagedLines / LinesChangedSince) + ExcludedFiles"]
        RUFF["RuffRuleChecker (40+ RuffRule codes, CheckedModules scopes)"]
        ASTC["Custom Checkers (PositionalFields/Params, DocstringPresence, ProseLength, FieldAccessor, LeadingPreposition)"]
        COREB["CoreBoundaryChecker (ModuleGraph + importlib.metadata)"]
        IMPMOD["ImportedModule & InstalledCode (ABC / stdlib override detection)"]
        ASTC --> IMPMOD
    end

    subgraph CI["CI & Workspace Scripts"]
        PYP["Pyproject (pyproject.toml parser)"]
        CIJ["Workspace / RepositoryTestSuite / ContinuousIntegrationJobLayout / Matrix"]
        CIJ --> PYP
    end

    CLI --> FMT
    CLI --> AGM
    CLI --> SKL
    CLI --> ISF
    CLI --> ISA
    CLI --> DIFF
    DIFF --> RUFF
    DIFF --> ASTC
    DIFF --> COREB
    AGM -. "supplies attached checkers" .-> DIFF
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Across **195 callables** in 41 modules (**184 active**, **3 test-only**, **7 unreferenced**, **1 framework hook on inactive class**):
- **1** `ACTIVE_ENTRY_POINT`: `CommandLine.main` (installed console script `krrood`, 39 test hits)
- **12** `ACTIVE_CROSS_PACKAGE` (**12 exact cross-package production call hits** from root `scripts/`)
- **127** `ACTIVE_INTRA_PACKAGE` (**231** same-package production call hits)
- **40** `ACTIVE_POLYMORPHIC_OVERRIDE` (checker `check()` implementations, `GeneratedFile` properties, exception formatters)
- **4** `ACTIVE_FRAMEWORK_HOOK` (dunders / visitor hooks)
- **3** `TEST_ONLY`
- **7** `UNREFERENCED` + **1** `FRAMEWORK_HOOK_INACTIVE_CLASS`

### Entry Points & Cross-Package Consumers

| Consumer / Entry Point | Callables / APIs Invoked | Live Workflow |
|---|---|---|
| Console script `krrood` (`.pre-commit-config.yaml` & CI) | `CommandLine.main` -> `format`, `check`, `agents-md`, `skills`, `issue-forms`, `issue-answer` | Runs on every pre-commit invocation and PR CI check across the entire monorepo |
| `scripts/select_continuous_integration_jobs.py` | `ContinuousIntegrationJobLayout.from_toml`, `Workspace.from_repository_root`, `RepositoryTestSuite.all_tests`, `affected_tests`, `library_names`, `ContinuousIntegrationJobLayout.jobs_running`, `ContinuousIntegrationJobMatrix.to_json`, `write_github_output` | Computes the minimal GitHub Actions test matrix from git diffs on pull requests |
| `scripts/run_library_tests.py` | `ContinuousIntegrationJobLayout.from_toml`, `LibraryTests.from_test_paths_json` | Executes selected per-library pytest shards inside CI matrix jobs |
| `scripts/sync_version.py` | `Pyproject.from_directory` (2 call sites) | Propagates root `VERSION` into every workspace package and internal dependency bound |
| `agent_rules.py` & `agent_skills.py` (repo root) | `Section`, `AgentRule`, `CodeReference`, `Skill`, `AgentTool`, `RuffRuleChecker` | Declares CRAM-specific architectural rules (e.g., `CramphIsolationRules`, `KrroodIsolationRules`) and Claude skills |
| `cognitive_robot_abstract_machine/orm_interface_imports.py` | `Pyproject` / workspace utilities | Inspects ORM package layout for automated regeneration |

### Test-Only, Inactive Hook & Unreferenced Summary

- **Test-Only (3)**:
  - `ClassNamedDeclaration.source_path` (4 test hits) — used in tests verifying declaration module paths (template rendering accesses it dynamically via Jinja2).
  - `CoreBoundary.core_modules` (3 test hits) — directly unit-tested property of `CoreBoundary`.
  - `LibraryTests.run` (2 test hits) — programmatic pytest launcher exercised in unit tests (`scripts/run_library_tests.py` builds the command from `LibraryTests` directly).
- **Unreferenced (7) & Framework Hook on Inactive Class (1)**:
  - **Jinja2-template / reflection-invoked classproperties (6)**: `BugReportIssueForm.code_example`, `issue_description`, `error_message` (`FRAMEWORK_HOOK_INACTIVE_CLASS`), `issue_type`, `IssueForm.issue_type`, and `Skill.path` — discovered dynamically at runtime via MRO inspection (`IssueForm.text_areas`) or Jinja2 templates rather than direct Python call sites.
  - **CLI/helper methods (2)**: `CodeRuleViolation.render` and `Formatter.run` — flagged because callers format violations or invoke `Formatter.format_file` directly.

## 4. Key Classes & Abstractions

| Class / Enum | Module | Purpose & Key Details |
|---|---|---|
| `CommandLine` / `Subcommand` / `ExitStatus` | `command_line.py`, `subcommand.py` | Main `krrood` CLI dispatcher implementing pre-commit exit codes across 6 subcommands. |
| `Formatter` / `DocstringFormatter` | `formatting.py` | Convergent `ruff format` + `docformatter` pipeline ensuring deterministic formatting. |
| `GeneratedFile` | `generated_file.py` | Abstract contract (`path`, `text`, `is_current()`, `write()`) shared by `AgentsInstructions`, `SkillInstructions`, and `IssueFormFile`. |
| `Section` / `AgentRule` / `CodeReference` / `Skill` | `agents/rule.py`, `skill.py` | Declarative rule-as-code and skill-as-code dataclasses attaching live checkers directly to documentation sections. |
| `CodeRuleChecker` / `CodeRulesCheck` / `ChangedLines` | `agents/checker.py` | Extensible static/runtime checker runner with zero-context git diff scoping (`StagedLines`, `LinesChangedSince`). |
| `RuffRuleChecker` / `RuffRule` / `CheckedModules` | `agents/ruff_rules.py` | Typed wrapper over Ruff supporting 40+ lint codes, custom TOML overrides, and test vs. production file scopes. |
| `CoreBoundaryChecker` / `PositionalParametersChecker` / `MissingDocstringChecker` / `ProseLengthChecker` / `HandWrittenFieldAccessorChecker` / `LeadingPrepositionChecker` | `agents/*.py` | Specialized CRAM rule checkers enforcing `[tool.krrood.core-boundary]`, keyword-only APIs, docstring/prose rules, descriptor conventions, and naming hygiene. |
| `IssueForm` / `TextArea` / `BugReportIssueForm` | `issue_forms/*.py` | Declarative GitHub issue-template emitter and structured Markdown answer parser. |
| `Pyproject` / `Workspace` / `RepositoryTestSuite` / `ContinuousIntegrationJobLayout` / `ContinuousIntegrationJobMatrix` | `pyproject.py`, `continuous_integration_jobs.py` | uv workspace parser and AST+dependency-graph CI test matrix selector. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **41 Python files** and **195 functions/methods** (184 active, 3 test-only, 8 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.development_tools` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.development_tools._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| `krrood.development_tools.agents` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.development_tools.agents.checker`](modules/krrood/development_tools/agents/checker.md) | [`checker.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py) | 8 | 11 | 10 | 0 | 1 | Defines the core static-analysis framework behind `krrood check`: frozen `CodeRuleViolation` diagnostics, abstract `CodeRuleChe... |
| [`krrood.development_tools.agents.core_boundary`](modules/krrood/development_tools/agents/core_boundary.md) | [`core_boundary.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py) | 4 | 12 | 11 | 1 | 0 | Implements `CoreBoundary` and `CoreBoundaryChecker` to enforce `[tool.krrood.core-boundary]` rules declared in `pyproject.toml`... |
| [`krrood.development_tools.agents.docstring_presence`](modules/krrood/development_tools/agents/docstring_presence.md) | [`docstring_presence.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py) | 2 | 6 | 6 | 0 | 0 | Implements `MissingDocstringChecker` and `DocumentedKind` to verify that every module, class, function, and annotated class fie... |
| [`krrood.development_tools.agents.excluded_files`](modules/krrood/development_tools/agents/excluded_files.md) | [`excluded_files.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py) | 1 | 2 | 2 | 0 | 0 | Provides `ExcludedFiles`, which parses `[tool.krrood.check].exclude` regex patterns from a repository's root `pyproject.toml` a... |
| [`krrood.development_tools.agents.field_accessor_definition`](modules/krrood/development_tools/agents/field_accessor_definition.md) | [`field_accessor_definition.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py) | 2 | 5 | 5 | 0 | 0 | Implements `HandWrittenFieldAccessorChecker` and `HandWrittenAccessor` to enforce descriptor standardization: flags any class o... |
| [`krrood.development_tools.agents.imported_module`](modules/krrood/development_tools/agents/imported_module.md) | [`imported_module.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py) | 3 | 6 | 6 | 0 | 0 | Defines `ImportedModule` (which safely imports a checked Python file as a runtime `ModuleType`, resolves nested class scopes, a... |
| [`krrood.development_tools.agents.instructions`](modules/krrood/development_tools/agents/instructions.md) | [`instructions.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py) | 4 | 7 | 7 | 0 | 0 | Implements `GeneratedFile` renderers `AgentsInstructions` (producing `AGENTS.md` from `shipped_rules` plus repository `agent_ru... |
| [`krrood.development_tools.agents.leading_preposition`](modules/krrood/development_tools/agents/leading_preposition.md) | [`leading_preposition.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/leading_preposition.py) | 1 | 2 | 2 | 0 | 0 | Implements `LeadingPrepositionChecker`, which walks function/method AST nodes and reports violations whenever a callable's firs... |
| [`krrood.development_tools.agents.positional_parameters`](modules/krrood/development_tools/agents/positional_parameters.md) | [`positional_parameters.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py) | 9 | 9 | 9 | 0 | 0 | Provides AST/runtime helpers (`SourceClasses`, `ClassDefinition`, `NameDispatchingBase`) and two `CodeRuleChecker` classes: `Po... |
| [`krrood.development_tools.agents.prose_length`](modules/krrood/development_tools/agents/prose_length.md) | [`prose_length.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py) | 5 | 7 | 7 | 0 | 0 | Implements `SourceProse` (extracting docstrings via AST and consecutive standalone comment blocks via `tokenize`, excluding sec... |
| [`krrood.development_tools.agents.repository_files`](modules/krrood/development_tools/agents/repository_files.md) | [`repository_files.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/repository_files.py) | 1 | 0 | 0 | 0 | 0 | Defines the `RepositoryInstructionsFile` `StrEnum` naming the standard repository-root instruction file (`AGENTS.md`) and hook ... |
| [`krrood.development_tools.agents.ruff_rules`](modules/krrood/development_tools/agents/ruff_rules.md) | [`ruff_rules.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py) | 8 | 5 | 5 | 0 | 0 | Wraps Ruff's binary (`ruff.find_ruff_bin()`) behind `RuffRuleChecker`, `RuffRule` (40+ typed Ruff lint codes), `RuffSetting` (T... |
| [`krrood.development_tools.agents.rule`](modules/krrood/development_tools/agents/rule.md) | [`rule.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py) | 4 | 13 | 12 | 1 | 0 | Defines the declarative rule-as-code model: `CodeReference` (rename-safe Markdown symbol links), frozen `AgentRule` (statement,... |
| [`krrood.development_tools.agents.rule_module`](modules/krrood/development_tools/agents/rule_module.md) | [`rule_module.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/rule_module.py) | 1 | 6 | 6 | 0 | 0 | Implements `RuleModule`, which dynamically imports a repository's local module or package (`import_from`), walks subpackages vi... |
| `krrood.development_tools.agents.shipped_rules` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.development_tools.agents.shipped_rules.ask_the_developer`](modules/krrood/development_tools/agents/shipped_rules/ask_the_developer.md) | [`ask_the_developer.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/ask_the_developer.py) | 1 | 0 | 0 | 0 | 0 | Declares `AskTheDeveloperRules`, the shipped `AGENTS.md` section instructing contributors and coding agents when to consult dev... |
| [`krrood.development_tools.agents.shipped_rules.code_style`](modules/krrood/development_tools/agents/shipped_rules/code_style.md) | [`code_style.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py) | 2 | 1 | 1 | 0 | 0 | Declares `CodeStyleRules` and its nested `NamingRules` section, combining prose guidelines with automated checkers (`Positional... |
| [`krrood.development_tools.agents.shipped_rules.design_principles`](modules/krrood/development_tools/agents/shipped_rules/design_principles.md) | [`design_principles.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py) | 6 | 5 | 5 | 0 | 0 | Declares `DesignPrinciplesRules` and five subsections (`MethodsRules`, `ExceptionModellingRules`, `ConstantsAndClassLevelValues... |
| [`krrood.development_tools.agents.shipped_rules.documentation`](modules/krrood/development_tools/agents/shipped_rules/documentation.md) | [`documentation.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/documentation.py) | 1 | 0 | 0 | 0 | 0 | Declares `DocumentationRules`, encoding RST docstring conventions and attaching `MissingDocstringChecker`, `ProseLengthChecker`... |
| [`krrood.development_tools.agents.shipped_rules.entity_query_language`](modules/krrood/development_tools/agents/shipped_rules/entity_query_language.md) | [`entity_query_language.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/entity_query_language.py) | 1 | 0 | 0 | 0 | 0 | Declares `EntityQueryLanguageRules`, instructing authors to match English indefinite articles `a(...)` vs. `an(...)` from `krro... |
| [`krrood.development_tools.agents.shipped_rules.imports`](modules/krrood/development_tools/agents/shipped_rules/imports.md) | [`imports.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/imports.py) | 1 | 0 | 0 | 0 | 0 | Declares `ImportsRules`, pairing absolute/top-of-file/type-checking import policies with Ruff checks (`TID252`, `E402`, `TC004`... |
| [`krrood.development_tools.agents.shipped_rules.rule_application`](modules/krrood/development_tools/agents/shipped_rules/rule_application.md) | [`rule_application.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/rule_application.py) | 2 | 0 | 0 | 0 | 0 | Declares `RuleApplicationRules` (scope of rule enforcement on existing vs. modified code and asking before exceptions) and `Rul... |
| [`krrood.development_tools.agents.shipped_rules.testing`](modules/krrood/development_tools/agents/shipped_rules/testing.md) | [`testing.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/testing.py) | 5 | 4 | 4 | 0 | 0 | Declares `TestingRules` and four subsections (`WritingTestsRules`, `AssertionsRules`, `ExternalServicesAndCIRules`, `RunningTes... |
| [`krrood.development_tools.agents.shipped_rules.type_hints`](modules/krrood/development_tools/agents/shipped_rules/type_hints.md) | [`type_hints.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/type_hints.py) | 1 | 0 | 0 | 0 | 0 | Declares `TypeHintsRules`, enforcing full parameter/return annotations outside tests (`ANN*`), PEP 585/604 builtin generics wit... |
| [`krrood.development_tools.agents.shipped_rules.version_control`](modules/krrood/development_tools/agents/shipped_rules/version_control.md) | [`version_control.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/version_control.py) | 1 | 0 | 0 | 0 | 0 | Declares `VersionControlRules`, governing human commit authorship, plain AI assistance acknowledgement, fork-only pushing, and ... |
| [`krrood.development_tools.agents.skill`](modules/krrood/development_tools/agents/skill.md) | [`skill.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py) | 2 | 7 | 6 | 0 | 1 | Defines `AgentTool` (`Bash`, `Read`, `Write`, `Edit`, `Grep`, `Glob`) and the abstract `Skill` declaration base (`ClassNamedDec... |
| [`krrood.development_tools.command_line`](modules/krrood/development_tools/command_line.md) | [`command_line.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py) | 3 | 9 | 9 | 0 | 0 | Main CLI entry point for the `krrood` console script (`CommandLine.main`), defining `Option`, `ExitStatus` (pre-commit conventi... |
| [`krrood.development_tools.continuous_integration_jobs`](modules/krrood/development_tools/continuous_integration_jobs.md) | [`continuous_integration_jobs.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py) | 14 | 30 | 29 | 1 | 0 | Computes affected CI test jobs and GitHub Actions matrices from git diffs across uv workspaces (`Workspace`, `WorkspaceMember`,... |
| [`krrood.development_tools.exceptions`](modules/krrood/development_tools/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py) | 4 | 8 | 8 | 0 | 0 | Defines `DataclassException` subclasses for `krrood-development-tools`: `FormatterNotInstalled`, `GitCommandFailed`, `RuffCheck... |
| [`krrood.development_tools.formatting`](modules/krrood/development_tools/formatting.md) | [`formatting.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py) | 7 | 6 | 5 | 0 | 1 | Implements `DocstringFormatter`, `Formatter`, and `FileFormattingOutcome` powering `krrood format`: runs isolated `ruff format`... |
| [`krrood.development_tools.generated_file`](modules/krrood/development_tools/generated_file.md) | [`generated_file.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py) | 1 | 4 | 4 | 0 | 0 | Defines the abstract `GeneratedFile` base class (requiring `path` and `text` properties) with `is_current()` verification and i... |
| `krrood.development_tools.issue_forms` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.development_tools.issue_forms.bug_report`](modules/krrood/development_tools/issue_forms/bug_report.md) | [`bug_report.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py) | 1 | 5 | 1 | 0 | 4 | Defines the shipped `BugReportIssueForm(IssueForm)` class with `IssueType.BUG` and three structured `TextArea` fields (`describ... |
| [`krrood.development_tools.issue_forms.exceptions`](modules/krrood/development_tools/issue_forms/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py) | 2 | 4 | 4 | 0 | 0 | Defines `UnknownIssueForm` and `UnknownTextArea` `DataclassException` subclasses raised when `krrood issue-answer` or `Reposito... |
| [`krrood.development_tools.issue_forms.issue_form`](modules/krrood/development_tools/issue_forms/issue_form.md) | [`issue_form.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py) | 4 | 11 | 10 | 0 | 1 | Provides the declarative GitHub issue-form model: `IssueType`, `CodeLanguage`, `TextArea` (with Markdown heading formatting and... |
| [`krrood.development_tools.issue_forms.issue_form_files`](modules/krrood/development_tools/issue_forms/issue_form_files.md) | [`issue_form_files.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py) | 4 | 5 | 5 | 0 | 0 | Implements `IssueFormTemplateFile`, `RepositoryIssueFormsModule`, `IssueFormFile(GeneratedFile)` (rendering `.github/ISSUE_TEMP... |
| [`krrood.development_tools.pyproject`](modules/krrood/development_tools/pyproject.md) | [`pyproject.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py) | 2 | 3 | 3 | 0 | 0 | Defines `PyprojectKey` and frozen dataclass `Pyproject`, parsing distribution name (canonicalized via `packaging.utils`), decla... |
| [`krrood.development_tools.subcommand`](modules/krrood/development_tools/subcommand.md) | [`subcommand.py`](../../../../krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py) | 1 | 2 | 2 | 0 | 0 | Defines the `Subcommand` `StrEnum` listing all six `krrood` CLI subcommands (`format`, `agents-md`, `skills`, `issue-forms`, `i... |
<!-- END_MODULE_INDEX -->
