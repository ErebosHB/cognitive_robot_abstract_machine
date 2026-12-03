[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.serialization`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py) (306 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Persists live EQL-native RDR rule trees directly as clean, importable Python modules (`RuleTreeSourceEmitter`, `RippleDownRulesSerializer`, `RippleDownRulesModuleAttribute`, `RippleDownRulesModuleLocalName`) without JSON or stringified rules. Decomposes the rule DAG via `DecomposedRuleTree`, emits Python `ast` statements rebuilding `with refinement(...) / alternative(...) / next_rule(...): add(...)` blocks, renders Jinja templates via `CodeGenerator`, and prunes unused imports.

> **Module docstring:** Persist an EQL-native RDR as a Python module — no JSON, no strings-as-rules.

The rule tree is a live EQL expression DAG. To save it we *unparse* the
DAG back into the same ``with refinement(...) / alternative(...):
add(...)`` syntax used to author rule trees by hand, using the stdlib
`ast` module to guarantee syntactically valid output; loading is
just importing that module and reading the rebuilt DAG.

## Contents

- **Classes:** [`RippleDownRulesModuleAttribute`](#class-rippledownrulesmoduleattribute) (0 methods), [`RuleTreeSourceEmitter`](#class-ruletreesourceemitter) (2 methods), [`RippleDownRulesModuleLocalName`](#class-rippledownrulesmodulelocalname) (0 methods), [`RippleDownRulesSerializer`](#class-rippledownrulesserializer) (9 methods)

## Classes

### Class `RippleDownRulesModuleAttribute`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L57-L74`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L57-L74) | **Bases:** `StrEnum` | **Class references:** 1 prod, 15 test

The attributes a saved RDR module defines so that loading it can rebuild
the RDR.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuleTreeSourceEmitter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L81-L130`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L81-L130) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Builds the `ast` statements that rebuild a rule tree in the syntax
rule trees are authored in by hand.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `ConditionEmissionContext` | *(required)* | The state shared by every emitter of the generated source. |
| `conclusion_target` | `ast.expr` | *(required)* | The expression every rule's `add(...)` adds its conclusion to. |

#### `RuleTreeSourceEmitter.emit_rule_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L91-L118`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L91-L118) (28 LOC)

```python
def emit_rule_body(self, *, rule_tree: DecomposedRuleTree) -> list[ast.stmt]
```

**Explanation:** Converts a `DecomposedRuleTree` recursively into Python `ast.stmt` nodes that rebuild the exact EQL rule tree without JSON or string rules. Emits an `add(target, <conclusion_ast>)` expression statement for `rule_tree.base_condition`'s conclusion via `ConditionSourceEmitter`, then recursively emits a `with <branch_opening>:` block (via `BranchSourceEmitter`) around each child branch's emitted body.

**Contract (Docstring):** Emit the `add(...)` statement of a rule, followed by a `with`
block for each of its branches.

**Parameters:**
- `rule_tree`: `DecomposedRuleTree` — The rule and its branches.

**Returns:** `list[ast.stmt]` — The statements that rebuild the rule.

**Implementation Details:**
- Recursive implementation.
- Key calls: `BranchSourceEmitter.emit_source`, `self.emit_rule_body`, `statements.append`, `ast_with_block`, `ast.Expr`, `ast_call`, `ConditionSourceEmitter.emit_source`, `self.conclusion_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:228 (RippleDownRulesSerializer.to_source)`

#### `RuleTreeSourceEmitter.conclusion_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L120-L130`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L120-L130) (11 LOC)

```python
def conclusion_node(self, *, condition: SymbolicExpression) -> SymbolicExpression
```

**Explanation:** The node holding the value a rule concludes.

**Parameters:**
- `condition`: `SymbolicExpression` — The rule's condition, which holds its `Add` conclusion.

**Returns:** `SymbolicExpression` — The node the `Add` conclusion adds.

**Implementation Details:**
- Key calls: `MissingAddConclusionError`, `isinstance`
- Raises: `MissingAddConclusionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:98 (RuleTreeSourceEmitter.emit_rule_body)`

### Class `RippleDownRulesModuleLocalName`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L136-L141`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L136-L141) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The names a saved RDR module binds for itself, which no case variable may
take.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RippleDownRulesSerializer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L148-L306`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L148-L306) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 14 test

Writes an `EQLSingleClassRDR` as a Python module that rebuilds it
on import.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rdr` | `EQLSingleClassRDR` | *(required)* | The RDR to write; it needs at least one rule. |

#### `RippleDownRulesSerializer.rule_authoring_functions`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L156-L165`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L156-L165) (10 LOC)

```python
@classproperty
def rule_authoring_functions(cls) -> list[Callable[..., Any]]
```

**Explanation:** Every public function of `krrood.entity_query_language.factories`,
which a saved module may call.

**Returns:** `list[Callable[..., Any]]` — Returns `[member for member_name, member in vars(factories).items() if inspect.isfunction(member) and member.__module__ == factories.__name__ and (not member_name.startswith('_'))]`.

**Implementation Details:**
- Key calls: `vars(factories).items`, `vars`, `inspect.isfunction`, `member_name.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:171 (RippleDownRulesSerializer.rule_authoring_import)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:178 (RippleDownRulesSerializer.case_variable_name)`

#### `RippleDownRulesSerializer.rule_authoring_import`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L168-L171`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L168-L171) (4 LOC)

```python
@classproperty
def rule_authoring_import(cls) -> str
```

**Explanation:** The import statement for every rule authoring function, of which a
saved module keeps those it calls.

**Returns:** `str` — Returns `'\n'.join(get_imports_from_types(cls.rule_authoring_functions))`.

**Implementation Details:**
- Key calls: `'\n'.join`, `get_imports_from_types`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:243 (RippleDownRulesSerializer.to_source)`

#### `RippleDownRulesSerializer.case_variable_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L174-L184`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L174-L184) (11 LOC)

```python
@property
def case_variable_name(self) -> str
```

**Explanation:** The name the saved module gives the case variable: the case type's name
in lower camel case, with an underscore appended while a function the module
calls or a name it binds already has it.

**Returns:** `str` — Returns `name`.

**Implementation Details:**
- Key calls: `camel_case_to_lower_camel_case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:208 (RippleDownRulesSerializer.to_source)`

#### `RippleDownRulesSerializer.templates_directory`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L187-L189`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L187-L189) (3 LOC)

```python
@classproperty
def templates_directory(cls) -> Path
```

**Explanation:** The directory holding this package's code-generation templates.

**Returns:** `Path` — Returns `Path(__file__).parent / 'templates'`.

**Implementation Details:**
- Key calls: `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:239 (RippleDownRulesSerializer.to_source)`
- Test references: `test/krrood_test/test_eql_rdr/test_serialization.py:298 (_template_docstring)`

#### `RippleDownRulesSerializer.module_template_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L192-L195`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L192-L195) (4 LOC)

```python
@classproperty
def module_template_name(cls) -> str
```

**Explanation:** The file name of the template a saved RDR module is rendered
from.

**Returns:** `str` — Returns `'rdr_module.py.jinja'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:242 (RippleDownRulesSerializer.to_source)`
- Test references: `test/krrood_test/test_eql_rdr/test_serialization.py:299 (_template_docstring)`

#### `RippleDownRulesSerializer.to_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L197-L254`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L197-L254) (58 LOC)

```python
def to_source(self, *, case_type_is_local: bool=False) -> str
```

**Explanation:** Serializes a live EQL-native Ripple-Down Rules tree into clean, importable Python module source code. Raises `EmptyRuleTreeError` if `self.rdr.query is None`; decomposes `query._conditions_root_` via `DecomposedRuleTree.from_condition`, emits the base condition and nested `with`-block rule body using `ConditionSourceEmitter` and `RuleTreeSourceEmitter`, collects corner cases and required type imports (omitting the case type when `case_type_is_local=True`), renders the Jinja template via `CodeGenerator`, and prunes unused imports with `remove_unused_imports`.

**Contract (Docstring):** Python module source that rebuilds the same rule tree on import.

**Parameters:**
- `case_type_is_local`: `bool` = `False` — Whether the case type is defined in the same file, so the module must not import it.

**Returns:** `str` — The module source.

**Implementation Details:**
- Key calls: `remove_unused_imports`, `generator.render`, `CodeGenerator`, `str`, `self._render_type_imports`, `self._render_corner_cases`, `indent`, `ast_unparse_statements`, `emitter.emit_rule_body`, `ast_unparse_expression` (+7 more)
- Raises: `EmptyRuleTreeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 11)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:304 (RippleDownRulesSerializer.save)`
- Test references: `test/krrood_test/test_eql_rdr/test_serialization.py:139 (test_generated_source_rebuilds_an_equivalent_rule_tree)`, `test/krrood_test/test_eql_rdr/test_serialization.py:154 (test_generated_tree_has_the_same_backward_inference_knowledge_as_the_original)`, `test/krrood_test/test_eql_rdr/test_serialization.py:178 (test_generated_tree_evaluates_a_bird_case_the_same_as_the_original)`, `test/krrood_test/test_eql_rdr/test_serialization.py:218 (test_generated_tree_concludes_the_same_as_the_original_for_every_case)`, `test/krrood_test/test_eql_rdr/test_serialization.py:242 (test_a_case_type_named_like_a_factory_does_not_shadow_the_factory)` (+6 more)

#### `RippleDownRulesSerializer._render_corner_cases`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L256-L277`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L256-L277) (22 LOC)

```python
def _render_corner_cases(self, *, rule_tree: DecomposedRuleTree, referenced_types: set[type]) -> str
```

**Explanation:** Render the `{index: constructor, ...}` dict literal of the corner
cases.

**Parameters:**
- `rule_tree`: `DecomposedRuleTree` — The decomposed rule tree, whose rule order sets the indices.
- `referenced_types`: `set[type]` — Extended in place with the types the corner cases need.

**Returns:** `str` — The dict literal source, `"{}"` when there are no corner cases.

**Implementation Details:**
- Key calls: `render_dict_literal`, `repr`, `sorted`, `corner_case_sources.items`, `corner_case_sources.values`, `referenced_types.update`, `self.rdr.corner_cases.to_ordered_sources`, `rule_tree.rule_conditions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:231 (RippleDownRulesSerializer.to_source)`

#### `RippleDownRulesSerializer._render_type_imports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L279-L296`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L279-L296) (18 LOC)

```python
def _render_type_imports(self, *, referenced_types: set[type], case_type_is_local: bool) -> str
```

**Explanation:** Render the import statements for every type the generated module
references.

**Parameters:**
- `referenced_types`: `set[type]` — The types the rule tree and the corner cases reference.
- `case_type_is_local`: `bool` — Whether to leave out the case type's own import.

**Returns:** `str` — The newline-joined import statements.

**Implementation Details:**
- Key calls: `'\n'.join`, `get_imports_from_types`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:234 (RippleDownRulesSerializer.to_source)`

#### `RippleDownRulesSerializer.save`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:L298-L306`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py#L298-L306) (9 LOC)

```python
def save(self, *, path: str) -> str
```

**Explanation:** Generates Python source code for the EQL-native RDR via `self.to_source()`, writes it directly to `Path(path)`, and returns the written source string for verification or logging.

**Contract (Docstring):** Write the RDR's module to `path`.

**Parameters:**
- `path`: `str` — The destination `.py` file.

**Returns:** `str` — The source written.

**Implementation Details:**
- Key calls: `Path(path).write_text`, `Path`, `self.to_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 8)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:361 (NumpyArrayType.process_bind_param)`, `robokudo/src/robokudo/io/cas_view_codecs.py:301 (NumpyCodec.encode)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:217 (RerunAdapter.__post_init__)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:100 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:128 (TestRDR.test_load_scrdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:137 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:173 (TestRDR.test_load_mcrdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:186 (TestRDR.test_load_grdr_from_python)` (+3 more)
