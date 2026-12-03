[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.experts`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py) (636 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 4 classes, 0 top-level functions, 26 total functions/methods (25 active, 0 test-only, 1 unreferenced)

## Overview

Implements the `Expert` hierarchy that supplies differentiating rule conditions and conclusions during RDR fitting: abstract `Expert` (managing answer replay and `.py`/`.json` persistence delimited by `'===New Answer==='`), `Human` (interactive IPython/editor prompting via `UserPrompt` with backward-compatible JSON-to-Python migration), `AI` (LLM-assisted prompting enriched with output class hierarchy source), and `Oracle` (deterministic programmatic expert that finds the first differing simple attribute against a rule's corner case).

> **Module docstring:** The experts that answer a ripple down rules tree's questions about a case: a human, an
AI model or an oracle.

## Contents

- **Classes:** [`Expert`](#class-expert) (10 methods), [`AI`](#class-ai) (5 methods), [`Human`](#class-human) (5 methods), [`Oracle`](#class-oracle) (5 methods)

## Classes

### Class `Expert`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L56-L280`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L56-L280) | **Bases:** `ABC` | **Class references:** 22 prod, 3 test

The Abstract Expert class, all experts should inherit from this class.

An expert is a class that can provide differentiating features and conclusions for a
case when asked. The expert can compare a case with a corner case and provide the
differentiating features and can also provide one or multiple conclusions for a
case.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `all_expert_answers` | `list \| None` | `None` | A list of all expert answers, used for testing purposes. |
| `use_loaded_answers` | `bool` | `False` | A flag to indicate if the expert should use loaded answers or not. |
| `answer_delimiter` | `str` | `"'===New Answer==='"` | The marker written between consecutive answers in a saved Python answers file. |

#### `Expert.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L81-L101`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L81-L101) (21 LOC)

```python
def __init__(self, use_loaded_answers: bool=False, append: bool=False, answers_save_path: str | None=None)
```

**Explanation:** Initializes base `Expert` state (`all_expert_answers`, `use_loaded_answers`, `answers_save_path`, and `append=True`). If an existing `.py` or `.json` answers file is found at `answers_save_path`, loads pre-recorded answers when `use_loaded_answers=True`, and removes any stale `.py` file when `append=False` so fresh sessions overwrite cleanly.

**Parameters:**
- `use_loaded_answers`: `bool` = `False`
- `append`: `bool` = `False`
- `answers_save_path`: `str | None` = `None`

**Implementation Details:**
- Mutates state: `self.all_expert_answers`, `self.answers_save_path`, `self.append`, `self.use_loaded_answers`
- Key calls: `os.path.exists`, `self.load_answers`, `os.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.experts.AI.__init__`, `krrood.ripple_down_rules.experts.Human.__init__`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:293 (AI.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:389 (Human.__init__)`

#### `Expert.ask_for_conditions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L104-L116`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L104-L116) (13 LOC)

```python
@abstractmethod
def ask_for_conditions(self, *, case_query: CaseQuery, last_evaluated_rule: Rule | None=None) -> CallableExpression
```

**Explanation:** Ask the expert to provide the differentiating features between two cases or
unique features for a case that doesn't have a corner case to compare to.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify and the required target.
- `last_evaluated_rule`: `Rule | None` = `None` — The last evaluated rule.

**Returns:** `CallableExpression` — The differentiating features as new rule conditions.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.experts.AI.ask_for_conditions`, `krrood.ripple_down_rules.experts.Human.ask_for_conditions`, `krrood.ripple_down_rules.experts.Oracle.ask_for_conditions`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1337 (SingleClassRDR._fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1350 (SingleClassRDR.update_start_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1676 (MultiClassRDR.update_start_rule)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1742 (MultiClassRDR.stop_or_filter_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1768 (MultiClassRDR.add_rule_for_case)`

#### `Expert.ask_for_conclusion`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L119-L126`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L119-L126) (8 LOC)

```python
@abstractmethod
def ask_for_conclusion(self, *, case_query: CaseQuery) -> CallableExpression | None
```

**Explanation:** Ask the expert to provide a relational conclusion for the case.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to find a conclusion for.

**Returns:** `CallableExpression | None` — A callable expression that can be called with a new case as an argument.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.experts.AI.ask_for_conclusion`, `krrood.ripple_down_rules.experts.Human.ask_for_conclusion`, `krrood.ripple_down_rules.experts.Oracle.ask_for_conclusion`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:522 (RippleDownRules.fit_case)`

#### `Expert.clear_answers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L128-L144`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L128-L144) (17 LOC)

```python
def clear_answers(self, *, path: str | None=None)
```

**Explanation:** Clear the expert answers.

**Parameters:**
- `path`: `str | None` = `None` — The path to clear the answers from. If None, the answers will be cleared from the answers_save_path attribute.

**Implementation Details:**
- Mutates state: `self.all_expert_answers`
- Key calls: `os.path.exists`, `os.remove`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:534 (RippleDownRules.fit_case)`

#### `Expert.save_answers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L146-L165`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L146-L165) (20 LOC)

```python
def save_answers(self, *, path: str | None=None, expert_answers: list[tuple[dict, str]] | None=None)
```

**Explanation:** Save the expert answers to a file.

**Parameters:**
- `path`: `str | None` = `None` — The path to save the answers to.
- `expert_answers`: `list[tuple[dict, str]] | None` = `None` — The expert answers to save.

**Implementation Details:**
- Key calls: `self._save_to_python`, `NoSavePathFoundForExpertAnswers`, `any`
- Raises: `NoSavePathFoundForExpertAnswers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 17)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:447 (Human._get_conditions)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:478 (Human.convert_json_answer_to_python_answer)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:530 (Human.ask_for_conclusion)`
- Test references: `test/krrood_test/test_ripple_down_rules/conftest.py:105 (view_rdr)`, `test/krrood_test/test_ripple_down_rules/conftest.py:142 (drawer_rdr)`, `test/krrood_test/test_ripple_down_rules/test_expert_answer_loading.py:20 (test_load_answers_recovers_every_saved_answer)`, `test/krrood_test/test_ripple_down_rules/test_expert_answer_loading.py:42 (test_load_answers_recovers_the_last_answer_even_without_trailing_blank_lines)`, `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:87 (get_fit_scrdr)` (+12 more)

#### `Expert._save_to_json`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L167-L180`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L167-L180) (14 LOC)

```python
def _save_to_json(self, *, path: str)
```

**Explanation:** Save the expert answers to a JSON file.

**Parameters:**
- `path`: `str` — The path to save the answers to.

**Implementation Details:**
- Key calls: `open`, `json.dump`, `os.path.exists`, `json.load`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Expert._save_to_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L182-L219`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L182-L219) (38 LOC)

```python
def _save_to_python(self, *, path: str, expert_answers: list[tuple[dict, str]] | None=None)
```

**Explanation:** Persists `(scope, func_source)` expert answers into `{path}.py` (creating the parent directory and an empty `__init__.py` if needed). Opens the file in append or write mode based on `self.append`, writes import statements reconstructed from `scope` via `get_imports_from_scope` before each function body (or a `pass` placeholder when `func_source is None`), and separates entries with `self.answer_delimiter`.

**Contract (Docstring):** Save the expert answers to a Python file.

**Parameters:**
- `path`: `str` — The path to save the answers to.
- `expert_answers`: `list[tuple[dict, str]] | None` = `None` — The expert answers to save.

**Implementation Details:**
- Key calls: `open`, `len`, `'\n'.join`, `get_imports_from_scope`, `f.write`, `os.path.exists`, `f.read`, `os.makedirs`, `os.path.dirname`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:165 (Expert.save_answers)`

#### `Expert.load_answers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L221-L234`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L221-L234) (14 LOC)

```python
def load_answers(self, *, path: str | None=None)
```

**Explanation:** Load the expert answers from a file.

**Parameters:**
- `path`: `str | None` = `None` — The path to load the answers from.

**Implementation Details:**
- Key calls: `os.path.exists`, `self._load_answers_from_python`, `self._load_answers_from_json`, `NoLoadPathFoundForExpertAnswers`
- Raises: `NoLoadPathFoundForExpertAnswers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 20)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:95 (Expert.__init__)`
- Test references: `test/krrood_test/test_ripple_down_rules/conftest.py:92 (view_rdr)`, `test/krrood_test/test_ripple_down_rules/conftest.py:138 (drawer_rdr)`, `test/krrood_test/test_ripple_down_rules/test_expert_answer_loading.py:23 (test_load_answers_recovers_every_saved_answer)`, `test/krrood_test/test_ripple_down_rules/test_expert_answer_loading.py:50 (test_load_answers_recovers_the_last_answer_even_without_trailing_blank_lines)`, `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:64 (get_fit_scrdr)` (+15 more)

#### `Expert._load_answers_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L236-L244`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L236-L244) (9 LOC)

```python
def _load_answers_from_json(self, *, path: str)
```

**Explanation:** Load the expert answers from a JSON file.

**Parameters:**
- `path`: `str` — The path to load the answers from.

**Implementation Details:**
- Mutates state: `self.all_expert_answers`
- Key calls: `open`, `json.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:234 (Expert.load_answers)`

#### `Expert._load_answers_from_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L246-L280`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L246-L280) (35 LOC)

```python
def _load_answers_from_python(self, *, path: str)
```

**Explanation:** Replays recorded expert answers from `{path}.py` into `self.all_expert_answers`. Splits file text on the bare `self.answer_delimiter` marker (so code formatters trimming trailing newlines cannot drop the final entry), extracts each function definition via `extract_function_source`, recovers each block's import `scope` via `get_scope_from_imports`, normalizes function names to `CallableExpression.encapsulating_function_name`, and maps `pass`-only blocks to `({}, None)`.

**Contract (Docstring):** Load the expert answers from a Python file.

Splits on the bare delimiter marker rather than an exact run of surrounding
blank lines, since a formatter (e.g. black/docformatter) trimming trailing blank
lines at end of file would otherwise leave the delimiter after the last answer
without its usual trailing blank lines, silently dropping that last answer.

**Parameters:**
- `path`: `str` — The path to load the answers from.

**Implementation Details:**
- Key calls: `enumerate`, `self.all_expert_answers.append`, `get_scope_from_imports`, `ast.parse`, `all_function_sources[i].split('def ')[1].split`, `all_function_sources[i].split`, `all_function_sources[i].replace`, `extract_function_source`, `answer.strip`, `content.split` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:232 (Expert.load_answers)`

### Class `AI`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L283-L376`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L283-L376) | **Bases:** `Expert` | **Class references:** 0 prod, 2 test

The AI Expert class, an expert that uses AI to provide differentiating features and
conclusions.

#### `AI.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L289-L294`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L289-L294) (6 LOC)

```python
def __init__(self, **kwargs)
```

**Explanation:** Initialize the AI expert.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.user_prompt`
- Key calls: `UserPrompt`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.experts.Expert.__init__`

#### `AI.ask_for_conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L296-L303`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L296-L303) (8 LOC)

```python
def ask_for_conditions(self, *, case_query: CaseQuery, last_evaluated_rule: Rule | None=None) -> CallableExpression
```

**Explanation (Inherited from `krrood.ripple_down_rules.experts.Expert.ask_for_conditions`):** Ask the expert to provide the differentiating features between two cases or
unique features for a case that doesn't have a corner case to compare to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify and the required target.
- `last_evaluated_rule`: `Rule | None` = `None` — The last evaluated rule.

**Returns:** `CallableExpression` — The differentiating features as new rule conditions.

**Implementation Details:**
- Key calls: `sys.exit`, `print`, `self.get_prompt_for_ai`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.ask_for_conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.experts.Expert.ask_for_conditions`

#### `AI.ask_for_conclusion`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L305-L314`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L305-L314) (10 LOC)

```python
def ask_for_conclusion(self, *, case_query: CaseQuery) -> CallableExpression | None
```

**Explanation (Inherited from `krrood.ripple_down_rules.experts.Expert.ask_for_conclusion`):** Ask the expert to provide a relational conclusion for the case.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to find a conclusion for.

**Returns:** `CallableExpression | None` — A callable expression that can be called with a new case as an argument.

**Implementation Details:**
- Key calls: `sys.exit`, `print`, `self.get_output_type_class_source`, `self.get_prompt_for_ai`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.ask_for_conclusion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.experts.Expert.ask_for_conclusion`

#### `AI.get_output_type_class_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L316-L357`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L316-L357) (42 LOC)

```python
def get_output_type_class_source(self, *, case_query: CaseQuery) -> str
```

**Explanation:** Collects the complete Python source code of every class in `case_query.core_attribute_type` (together with its base-class hierarchy via the recursive inner `get_class_source` helper) and joins them with blank lines. Supplies the `AI` expert's LLM prompt with exact field and constructor definitions for expected conclusion types.

**Contract (Docstring):** Get the output type class source for the AI expert.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify.

**Returns:** `str` — The output type class source.

**Implementation Details:**
- Key calls: `'\n\n\n'.join`, `found_class_sources.append`, `get_class_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:309 (AI.ask_for_conclusion)`

##### `AI.get_output_type_class_source.<locals>.get_class_source`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L325-L351`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L325-L351) (27 LOC)

```python
def get_class_source(cls)
```

**Explanation:** Recursive local helper inside `AI.get_output_type_class_source` that locates `cls`'s source file via `get_class_file_path`, extracts its class definition with `extract_class_source`, parses base-class names from its header to resolve parent classes from `cls.__module__`, prepends `@dataclass` when `is_dataclass(cls)` holds, and returns parent sources followed by the class source.

**Implementation Details:**
- Recursive implementation.
- Key calls: `'\n'.join`, `get_class_source`, `is_dataclass`, `list`, `map`, `x.strip`, `class_signature.split('(')[1].split(')')[0].split`, `class_signature.split('(')[1].split`, `class_signature.split`, `importlib.import_module(cls.__module__).__dict__.get` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `get_output_type_class_source` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AI.get_prompt_for_ai`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L359-L376`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L359-L376) (18 LOC)

```python
def get_prompt_for_ai(self, *, case_query: CaseQuery, prompt_for: PromptFor) -> str
```

**Explanation:** Get the prompt for the AI expert.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify.
- `prompt_for`: `PromptFor` — The type of prompt to get.

**Returns:** `str` — The prompt for the AI expert.

**Implementation Details:**
- Key calls: `self.user_prompt.build_prompt_str_for_ai`, `template_file_creator.build_boilerplate_code`, `TemplateFileCreator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:299 (AI.ask_for_conditions)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:306 (AI.ask_for_conclusion)`

### Class `Human`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L379-L534`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L379-L534) | **Bases:** `Expert` | **Class references:** 4 prod, 44 test

The Human Expert class, an expert that asks the human to provide differentiating
features and conclusions.

#### `Human.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L385-L390`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L385-L390) (6 LOC)

```python
def __init__(self, **kwargs)
```

**Explanation:** Initialize the Human expert.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.user_prompt`
- Key calls: `UserPrompt`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.experts.Expert.__init__`

#### `Human.ask_for_conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L392-L402`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L392-L402) (11 LOC)

```python
def ask_for_conditions(self, *, case_query: CaseQuery, last_evaluated_rule: Rule | None=None) -> CallableExpression
```

**Explanation (Inherited from `krrood.ripple_down_rules.experts.Expert.ask_for_conditions`):** Ask the expert to provide the differentiating features between two cases or
unique features for a case that doesn't have a corner case to compare to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify and the required target.
- `last_evaluated_rule`: `Rule | None` = `None` — The last evaluated rule.

**Returns:** `CallableExpression` — The differentiating features as new rule conditions.

**Implementation Details:**
- Key calls: `self._get_conditions`, `len`, `show_current_and_corner_cases`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.ask_for_conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.experts.Expert.ask_for_conditions`

#### `Human._get_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L404-L449`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L404-L449) (46 LOC)

```python
def _get_conditions(self, *, case_query: CaseQuery, data_to_show: str | None=None) -> CallableExpression
```

**Explanation:** Obtains a boolean condition `CallableExpression` for `case_query` either by popping the next pre-recorded `(loaded_scope, user_input)` from `self.all_expert_answers` (automatically switching back to interactive prompting once loaded answers are exhausted and migrating legacy JSON answers via `convert_json_answer_to_python_answer`) or by invoking `self.user_prompt.prompt_user_for_expression`. Exits the process on `'exit'`/`'quit'`, records and saves newly authored answers when `answers_save_path` is set, stores `case_query.conditions`, and returns the compiled expression.

**Contract (Docstring):** Ask the expert to provide the differentiating features between two cases or
unique features for a case that doesn't have a corner case to compare to.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify.
- `data_to_show`: `str | None` = `None`

**Returns:** `CallableExpression` — The differentiating features as new rule conditions.

**Implementation Details:**
- Mutates state: `self.use_loaded_answers`
- Key calls: `self.all_expert_answers.append`, `self.save_answers`, `sys.exit`, `case_query.scope.update`, `CallableExpression`, `any`, `self.convert_json_answer_to_python_answer`, `self.user_prompt.prompt_user_for_expression`, `self.all_expert_answers.pop`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:402 (Human.ask_for_conditions)`

#### `Human.convert_json_answer_to_python_answer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L451-L478`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L451-L478) (28 LOC)

```python
def convert_json_answer_to_python_answer(self, *, case_query: CaseQuery, user_input: str, callable_expression: CallableExpression, prompt_for: PromptFor)
```

**Explanation:** Migrates a legacy JSON-formatted expert answer string into the modern Python answers file format by generating function boilerplate via `TemplateFileCreator.build_boilerplate_code()`, substituting the dedented function body (or `return {user_input}` for single-line expressions) into the `pass` placeholder, and persisting it via `self.save_answers`.

**Contract (Docstring):** Convert a JSON answer to a Python answer and save it.

This is used for backward compatibility for answers that were saved as JSON but
need to be converted to Python code.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify.
- `user_input`: `str` — The user input to convert.
- `callable_expression`: `CallableExpression` — The callable expression to use for the answer.
- `prompt_for`: `PromptFor` — The prompt for the expert.

**Implementation Details:**
- Key calls: `self.save_answers`, `user_input.startswith`, `'\n'.join`, `user_input.split`, `indent(dedent(user_input), ' ' * 4).strip`, `indent`, `dedent`, `code.replace`, `tfc.build_boilerplate_code`, `TemplateFileCreator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:430 (Human._get_conditions)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:507 (Human.ask_for_conclusion)`

#### `Human.ask_for_conclusion`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L480-L534`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L480-L534) (55 LOC)

```python
def ask_for_conclusion(self, *, case_query: CaseQuery) -> CallableExpression | None
```

**Explanation:** Implements `Expert.ask_for_conclusion` for `Human` experts by popping a pre-recorded `(loaded_scope, expert_input)` when `use_loaded_answers` is enabled or prompting interactively via `UserPrompt.prompt_user_for_expression` with `show_current_and_corner_cases(case_query.case)`. Compiles the response into a typed `CallableExpression`, handles `'exit'`/`'quit'` termination, migrates/saves answers when `answers_save_path` is configured, binds `case_query.target`, and returns the expression.

**Contract (Docstring):** Ask the expert to provide a conclusion for the case.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to find a conclusion for.

**Returns:** `CallableExpression | None` — The conclusion for the case as a callable expression.

**Implementation Details:**
- Mutates state: `self.use_loaded_answers`
- Key calls: `sys.exit`, `show_current_and_corner_cases`, `self.user_prompt.prompt_user_for_expression`, `self.all_expert_answers.append`, `self.save_answers`, `self.all_expert_answers.pop`, `case_query.scope.update`, `CallableExpression`, `any`, `self.convert_json_answer_to_python_answer` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.ask_for_conclusion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.ripple_down_rules.experts.Expert.ask_for_conclusion`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:216 (TestRDR.test_expert_incremental_save)`

### Class `Oracle`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L537-L636`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L537-L636) | **Bases:** `Expert` | **Class references:** 0 prod, 11 test

A programmatic expert that answers ripple-down-rule queries by comparing a case's
attributes with those of the corner case it conflicts with, instead of asking a
human or replaying pre-recorded answers.

Every case query fit against this expert must already carry a known target value:
the oracle never guesses a conclusion, it only ever describes which of the case's
simple (bool/int/float/str) attributes single it out from the corner case, mirroring
how a human expert would compare two rows of a table and point at the column that
differs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simple_attribute_value_types` | `tuple[type, ...]` | `(bool, int, float, str, type(None))` | The attribute value types the oracle is willing to build a differentiating condition from. |

#### `Oracle.ask_for_conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L556-L565`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L556-L565) (10 LOC)

```python
def ask_for_conditions(self, *, case_query: CaseQuery, last_evaluated_rule: Rule | None=None) -> CallableExpression
```

**Explanation (Inherited from `krrood.ripple_down_rules.experts.Expert.ask_for_conditions`):** Ask the expert to provide the differentiating features between two cases or
unique features for a case that doesn't have a corner case to compare to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to classify and the required target.
- `last_evaluated_rule`: `Rule | None` = `None` — The last evaluated rule.

**Returns:** `CallableExpression` — The differentiating features as new rule conditions.

**Implementation Details:**
- Key calls: `self.all_expert_answers.append`, `CallableExpression`, `self._differentiating_condition_source`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.ask_for_conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.ripple_down_rules.experts.Expert.ask_for_conditions`
- Test references: `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:66 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_condition_is_true_for_the_case_and_false_for_the_corner_case)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:79 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_picks_the_first_differing_attribute_in_declaration_order)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:95 (TestOracleBuildsAConditionTrueForTheCaseAndFalseForTheCornerCase.test_never_builds_a_condition_on_the_attribute_being_predicted)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:108 (TestOracleReturnsAnUnconditionalRuleWithNoCornerCase.test_returns_an_unconditional_rule_when_no_rule_was_evaluated_yet)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:123 (TestOracleRaisesWhenNoAttributeDistinguishesTheCaseFromItsCornerCase.test_raises_when_the_case_and_corner_case_are_identical)`

#### `Oracle.ask_for_conclusion`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L567-L570`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L567-L570) (4 LOC)

```python
def ask_for_conclusion(self, *, case_query: CaseQuery) -> CallableExpression | None
```

**Explanation (Inherited from `krrood.ripple_down_rules.experts.Expert.ask_for_conclusion`):** Ask the expert to provide a relational conclusion for the case.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to find a conclusion for.

**Returns:** `CallableExpression | None` — A callable expression that can be called with a new case as an argument.

**Implementation Details:**
- Key calls: `OracleCannotInferConclusionWithoutTarget`
- Raises: `OracleCannotInferConclusionWithoutTarget`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.experts.Expert.ask_for_conclusion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ripple_down_rules.experts.Expert.ask_for_conclusion`
- Test references: `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:133 (TestOracleNeverGuessesAConclusion.test_returns_the_known_target_as_the_conclusion)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:147 (TestOracleNeverGuessesAConclusion.test_raises_when_the_case_query_has_no_known_target)`

#### `Oracle._differentiating_condition_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L572-L595`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L572-L595) (24 LOC)

```python
def _differentiating_condition_source(self, *, case_query: CaseQuery, last_evaluated_rule: Rule | None) -> str
```

**Explanation:** Build the source of a condition that is true for the case in the given case
query, and, if a corner case is available, false for that corner case.

**Parameters:**
- `case_query`: `CaseQuery` — The case query containing the case to build a condition for.
- `last_evaluated_rule`: `Rule | None` — The last evaluated rule, whose corner case (if any) the built condition must exclude.

**Returns:** `str` — The source code of a `return` statement usable as a `CallableExpression`.

**Implementation Details:**
- Key calls: `self._first_distinguishing_attribute`, `case_query.attribute_name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:559 (Oracle.ask_for_conditions)`

#### `Oracle._first_distinguishing_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L597-L620`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L597-L620) (24 LOC)

```python
def _first_distinguishing_attribute(self, *, case: Any, corner_case: Any, exclude: set) -> tuple[str, Any]
```

**Explanation:** Find the first simple attribute that differs between a case and its corner case.

**Parameters:**
- `case`: `Any` — The case to classify.
- `corner_case`: `Any` — The corner case to differentiate the case from.
- `exclude`: `set` — Attribute names to never consider, such as the attribute the case query is trying to determine a value for.

**Returns:** `tuple[str, Any]` — The name and value of the first differing simple attribute, taken from `case`.

**Implementation Details:**
- Key calls: `NoDistinguishingAttributeFound`, `case_attributes.items`, `isinstance`, `corner_case_attributes.get`, `object`, `self._attribute_dict`
- Raises: `NoDistinguishingAttributeFound` (if no such attribute exists.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:590 (Oracle._differentiating_condition_source)`

#### `Oracle._attribute_dict`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L623-L636`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py#L623-L636) (14 LOC)

```python
@staticmethod
def _attribute_dict(*, obj: Any) -> dict[str, Any]
```

**Explanation:** Get a name-to-value mapping of an object's attributes, regardless of whether it
is a SQLAlchemy mapped instance, a dataclass, or any other object.

**Parameters:**
- `obj`: `Any` — The object to get the attributes of.

**Returns:** `dict[str, Any]` — The name-to-value mapping of the object's attributes.

**Implementation Details:**
- Key calls: `isinstance`, `row_to_dict`, `is_dataclass`, `dataclass_to_dict`, `dict`, `create_case(obj).items`, `create_case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:611 (Oracle._first_distinguishing_attribute)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:612 (Oracle._first_distinguishing_attribute)`
