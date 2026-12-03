[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.rdr`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py) (2123 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 8 classes, 0 top-level functions, 113 total functions/methods (105 active, 2 test-only, 6 unreferenced)

## Overview

Core RDR classifier engine implementing `RippleDownRules`, `RDRWithCodeWriter`, `SingleClassRDR` (SCRDR), `MultiClassRDR` (MCRDR with stopping and filtering rules), `GeneralRDR` (GRDR coordinating heterogeneous SCRDR/MCRDR trees per attribute), and AST-based `TreeBuilder` parsers. Supports interactive/automated `fit` and `fit_case`, runtime `classify` (used cross-package by `semantic_digital_twin`'s `CaseReasoner` and `WorldReasoner`), bidirectional Python code generation (`save`, `_write_to_python`, `from_python`, `update_from_python`), and Graphviz/Matplotlib rule-tree visualization.

> **Module docstring:** Ripple down rules classifiers: single-class, multi-class and general.

## Contents

- **Classes:** [`RippleDownRules`](#class-rippledownrules) (31 methods), [`TreeBuilder`](#class-treebuilder) (10 methods), [`SingleClassTreeBuilder`](#class-singleclasstreebuilder) (5 methods), [`MultiClassTreeBuilder`](#class-multiclasstreebuilder) (9 methods), [`RDRWithCodeWriter`](#class-rdrwithcodewriter) (14 methods), [`SingleClassRDR`](#class-singleclassrdr) (12 methods), [`MultiClassRDR`](#class-multiclassrdr) (15 methods), [`GeneralRDR`](#class-generalrdr) (17 methods)

## Classes

### Class `RippleDownRules`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L86-L733`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L86-L733) | **Bases:** `ABC` | **Class references:** 9 prod, 0 test

The abstract base class for the ripple down rules classifiers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fig` | `Figure \| None` | `None` | The figure to draw the tree on. |
| `expert_accepted_conclusions` | `list[CaseAttribute] \| None` | `None` | The conclusions that the expert has accepted, such that they are not asked again. |
| `_generated_python_file_name` | `str \| None` | `None` | The name of the generated python file. |
| `name` | `str \| None` | `None` | The name of the classifier. |
| `case_type` | `type \| None` | `None` | The type of the case (input) to the RDR classifier. |
| `case_name` | `str \| None` | `None` | The name of the case type. |
| `metadata_folder` | `str` | `'rdr_metadata'` | The folder to save the metadata of the RDR classifier. |
| `model_name` | `str \| None` | `None` | The name of the model. If None, the model name will be the generated python file name. |
| `mutually_exclusive` | `bool \| None` | `None` | Whether the output of the classification of this rdr allows only one possible conclusion or not. |

#### `RippleDownRules.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L128-L143`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L128-L143) (16 LOC)

```python
def __init__(self, start_rule: Rule | None=None, save_dir: str | None=None, model_name: str | None=None)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `start_rule`: `Rule | None` = `None` — The starting rule for the classifier.
- `save_dir`: `str | None` = `None` — The directory to save the classifier to.
- `model_name`: `str | None` = `None`

**Implementation Details:**
- Mutates state: `self.fig`, `self.input_node`, `self.model_name`, `self.save_dir`, `self.start_rule`
- Key calls: `self.update_model`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.__init__`, `krrood.ripple_down_rules.rdr.MultiClassRDR.__init__`, `krrood.ripple_down_rules.rdr.GeneralRDR.__init__`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1309 (SingleClassRDR.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1504 (MultiClassRDR.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1843 (GeneralRDR.__init__)`

#### `RippleDownRules.update_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L145-L155`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L145-L155) (11 LOC)

```python
def update_model(self)
```

**Explanation:** Update the model from the model directory if it exists.

**Implementation Details:**
- Key calls: `os.path.join`, `os.path.exists`, `self.update_from_python`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:143 (RippleDownRules.__init__)`

#### `RippleDownRules.write_rdr_metadata_to_pyton_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L157-L167`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L157-L167) (11 LOC)

```python
def write_rdr_metadata_to_pyton_file(self, *, file: TextIOWrapper)
```

**Explanation:** Write the metadata of the RDR classifier to a python file.

**Parameters:**
- `file`: `TextIOWrapper` — The file to write the metadata to.

**Implementation Details:**
- Key calls: `file.write`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1202 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2056 (GeneralRDR._write_to_python)`

#### `RippleDownRules.update_rdr_metadata_from_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L169-L191`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L169-L191) (23 LOC)

```python
def update_rdr_metadata_from_python(self, *, module: ModuleType)
```

**Explanation:** Update the RDR metadata from the module that contains the RDR classifier function.

**Parameters:**
- `module`: `ModuleType` — The module that contains the RDR classifier function.

**Implementation Details:**
- Mutates state: `self.case_name`, `self.case_type`, `self.name`
- Key calls: `hasattr`, `logger.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1047 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2031 (GeneralRDR.update_from_python)`

#### `RippleDownRules.render_evaluated_rule_tree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L193-L207`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L193-L207) (15 LOC)

```python
def render_evaluated_rule_tree(self, *, filename: str, show_full_tree: bool=False) -> None
```

**Explanation:** Exports the rule tree as Graphviz DOT/SVG via `render_tree(..., use_dot_exporter=True)` to `filename`. Renders either the entire tree rooted at `self.input_node` (or `self.start_rule`) when `show_full_tree=True`, or restricts the export to `only_nodes=self.get_evaluated_rule_tree()` to highlight only the rules traversed during the most recent classification.

**Parameters:**
- `filename`: `str`
- `show_full_tree`: `bool` = `False`

**Returns:** `None`

**Implementation Details:**
- Key calls: `render_tree`, `self.get_evaluated_rule_tree`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:234 (RDRDecorator.decorator.wrapper)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr_world/test_rdr_world.py:39 (test_draw_evaluated_tree_for_drawer_cabinet_rdr)`

#### `RippleDownRules.get_contributing_rules`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L209-L217`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L209-L217) (9 LOC)

```python
def get_contributing_rules(self) -> list[Rule] | None
```

**Explanation:** Get the contributing rules of the classifier.

**Returns:** `list[Rule] | None` — The contributing rules.

**Implementation Details:**
- Key calls: `self.get_fired_rule_tree`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RippleDownRules.get_fired_rule_tree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L219-L227`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L219-L227) (9 LOC)

```python
def get_fired_rule_tree(self) -> list[Rule] | None
```

**Explanation:** Get the fired rule tree of the classifier.

**Returns:** `list[Rule] | None` — The fired rule tree.

**Implementation Details:**
- Key calls: `self.get_evaluated_rule_tree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:217 (RippleDownRules.get_contributing_rules)`

#### `RippleDownRules.get_evaluated_rule_tree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L229-L241`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L229-L241) (13 LOC)

```python
def get_evaluated_rule_tree(self) -> list[Rule] | None
```

**Explanation:** Get the evaluated rule tree of the classifier.

**Returns:** `list[Rule] | None` — The evaluated rule tree.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:200 (RippleDownRules.render_evaluated_rule_tree)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:227 (RippleDownRules.get_fired_rule_tree)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:230 (RDRDecorator.decorator.wrapper)`

#### `RippleDownRules.save`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L243-L276`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L243-L276) (34 LOC)

```python
def save(self, *, save_dir: str | None=None, model_name: str | None=None, package_name: str | None=None) -> str
```

**Explanation:** Persists the trained RDR classifier as executable Python source code under `{save_dir}/{model_name}`. Validates `save_dir` (raising `ValueError` if missing), ensures `{save_dir}/__init__.py` exists, defaults `self.model_name` to `self.generated_python_file_name`, creates `model_dir`, calls `self._write_to_python(model_dir=model_dir, package_name=package_name)`, and returns the resolved `model_name`.

**Contract (Docstring):** Save the classifier to a file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `save_dir`: `str | None` = `None` — The directory to save the classifier to.
- `model_name`: `str | None` = `None` — The name of the model to save. If None, a default name is generated.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Returns:** `str` — The name of the saved model.

**Implementation Details:**
- Mutates state: `self.model_name`
- Key calls: `self._write_to_python`, `os.makedirs`, `os.path.join`, `os.path.exists`, `open`, `f.write`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 8)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:532 (RippleDownRules.fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:256 (RDRDecorator.initialize_rdr_model_name_and_load)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:100 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:128 (TestRDR.test_load_scrdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:137 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:173 (TestRDR.test_load_mcrdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:186 (TestRDR.test_load_grdr_from_python)` (+3 more)

#### `RippleDownRules.load`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L279-L303`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L279-L303) (25 LOC)

```python
@classmethod
def load(cls, *, load_dir: str, model_name: str, package_name: str | None=None) -> Self
```

**Explanation:** Classmethod that reconstructs a saved RDR classifier from `{load_dir}/{model_name}` by invoking `cls.from_python(model_path=model_dir, parent_package_name=package_name)`. Catches `FileNotFoundError`, `ValueError`, `SyntaxError`, and `ModuleNotFoundError` to log a warning and raise a structured `RDRLoadError`, then restores `save_dir` and `model_name` on the loaded instance. Currently exercised in tests (`TEST_ONLY`).

**Contract (Docstring):** Load the classifier from a file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `load_dir`: `str` — The path to the model directory to load the classifier from.
- `model_name`: `str` — The name of the model to load.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_python`, `logger.warning`, `RDRLoadError`, `os.path.join`
- Raises: `RDRLoadError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:101 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:140 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:229 (TestRDR.test_scrdr_incremental_save_and_load)`, `test/krrood_test/test_ripple_down_rules/test_rdr_world/conftest.py:206 (SavedRDRModel.load)`, `test/krrood_test/test_ripple_down_rules/test_rdr_world/test_rdr_model_loading.py:23 (test_load_chains_the_error_that_prevented_it)` (+1 more)

#### `RippleDownRules.from_python`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L306-L329`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L306-L329) (24 LOC)

```python
@classmethod
def from_python(cls, *, model_path: str, python_file_path: str | None=None, parent_package_name: str | None=None) -> Self
```

**Explanation:** Load the RDR classifier from a generated python file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_path`: `str` — The directory where the generated python file is located.
- `python_file_path`: `str | None` = `None` — The path to the generated python file that contains the RDR classifier function.
- `parent_package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Returns:** `Self` — An instance of the RDR classifier.

**Implementation Details:**
- Key calls: `rdr.update_from_python`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Overridden by: `krrood.ripple_down_rules.rdr.GeneralRDR.from_python`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:292 (RippleDownRules.load)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:130 (TestRDR.test_load_scrdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:177 (TestRDR.test_load_mcrdr_from_python)`

#### `RippleDownRules._write_to_python`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L332-L340`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L332-L340) (9 LOC)

```python
@abstractmethod
def _write_to_python(self, *, model_dir: str, package_name: str | None=None)
```

**Explanation:** Write the tree of rules as source code to a file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_dir`: `str` — The path to the directory to write the source code to.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 11)
- Overridden by: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter._write_to_python`, `krrood.ripple_down_rules.rdr.SingleClassRDR._write_to_python`, `krrood.ripple_down_rules.rdr.GeneralRDR._write_to_python`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:275 (RippleDownRules.save)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:260 (test_write_two_molecules_model_to_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:292 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:332 (TestRDR.test_write_mcrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:389 (TestRDR.test_write_grdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:426 (TestRDR.test_write_multi_line_scrdr_to_python_file)` (+6 more)

#### `RippleDownRules.fit`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L342-L409`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L342-L409) (68 LOC)

```python
def fit(self, *, case_queries: list[CaseQuery], expert: Expert | None=None, n_iter: int=None, animate_tree: bool=False, **kwargs_for_fit_case)
```

**Explanation:** Batch-training loop that repeatedly runs `fit_case` over `case_queries` until every labeled query matches `self.classify` or `n_iter` iterations elapse. Optionally initializes interactive Matplotlib rendering (`animate_tree=True`) and refreshes the tree figure via `self.update_figures()` whenever new rules are added, logging accuracy after each pass. Currently exercised in tests (`TEST_ONLY`).

**Contract (Docstring):** Fit the classifier to a batch of cases and categories.

**Parameters:**
- `case_queries`: `list[CaseQuery]` — The cases and categories to fit the classifier to.
- `expert`: `Expert | None` = `None` — The expert to ask for differentiating features as new rule conditions.
- `n_iter`: `int` = `None` — The number of iterations to fit the classifier for.
- `animate_tree`: `bool` = `False` — Whether to draw the tree while fitting the classifier.
- `**kwargs_for_fit_case` — The keyword arguments to pass to the fit_case method.

**Implementation Details:**
- Key calls: `plt.ioff`, `plt.show`, `logger.info`, `self.fit_case`, `case_query.target`, `len`, `targets.append`, `is_matching`, `self.classify`, `print` (+3 more)
- Raises: `ModuleNotFoundError` (If the tree is animated and matplotlib is not installed.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (13 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Test references: `test/krrood_test/test_optional_modules.py:107 (test_animating_a_rule_tree_without_matplotlib_raises)`, `test/krrood_test/test_ripple_down_rules/conftest.py:140 (drawer_rdr)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:230 (get_two_molecules_model)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:178 (TestOracleFitsASingleClassRDRWithoutAnyPreRecordedAnswers.test_fits_and_classifies_a_small_multi_class_dataset)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:520 (TestRDR.test_fit_mcrdr_stop_only)` (+8 more)

#### `RippleDownRules.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L411-L414`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L411-L414) (4 LOC)

```python
def __call__(self, case: Case | SQLTable) -> CallableExpression | dict[str, CallableExpression]
```

**Explanation:** Makes any `RippleDownRules` instance directly callable as `rdr(case)` by forwarding to `self.classify(case=case)`.

**Parameters:**
- `case`: `Case | SQLTable`

**Returns:** `CallableExpression | dict[str, CallableExpression]`

**Implementation Details:**
- Key calls: `self.classify`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RippleDownRules.classify`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L416-L443`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L416-L443) (28 LOC)

```python
def classify(self, *, case: Case | SQLTable, modify_case: bool=False, case_query: CaseQuery | None=None) -> CallableExpression | dict[str, CallableExpression] | None
```

**Explanation:** Public classification entry point for all RDR variants (`SCRDR`, `MCRDR`, `GRDR`). Resets evaluation flags across `self.start_rule` and all its descendants, lazily attaches a root `self.input_node` labeled with `type(case).__name__` for tree visualization, and delegates to the subclass `_classify` implementation. Actively called cross-package by `semantic_digital_twin` (`CaseReasoner.reason` and `WorldReasoner.reason`).

**Contract (Docstring):** Classify a case using the RDR classifier.

**Parameters:**
- `case`: `Case | SQLTable` — The case to classify.
- `modify_case`: `bool` = `False` — Whether to modify the original case attributes with the conclusion or not.
- `case_query`: `CaseQuery | None` = `None` — The case query containing the case to classify and the target category to compare the case with.

**Returns:** `CallableExpression | dict[str, CallableExpression] | None` — The category that the case belongs to.

**Implementation Details:**
- Mutates state: `self.input_node`
- Key calls: `self._classify`, `type`, `type(self.start_rule)`, `list`, `rule.reset`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 9, dynamic: 2, tests: 19)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:65 (CaseReasoner.reason)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:63 (WorldReasoner.reason)`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:394 (RippleDownRules.fit)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:384 (RippleDownRules.fit)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:414 (RippleDownRules.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:525 (RippleDownRules.fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:506 (RippleDownRules.fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1340 (SingleClassRDR._fit_case)` (+3 more)
- Test references: `test/krrood_test/test_ripple_down_rules/conftest.py:107 (view_rdr)`, `test/krrood_test/test_ripple_down_rules/conftest.py:144 (drawer_rdr)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:233 (get_two_molecules_model)`, `test/krrood_test/test_ripple_down_rules/test_oracle_expert.py:181 (TestOracleFitsASingleClassRDRWithoutAnyPreRecordedAnswers.test_fits_and_classifies_a_small_multi_class_dataset)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:132 (TestRDR.test_load_scrdr_from_python)` (+14 more)

#### `RippleDownRules._classify`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L446-L461`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L446-L461) (16 LOC)

```python
@abstractmethod
def _classify(self, *, case: Case | SQLTable, modify_case: bool=False, case_query: CaseQuery | None=None) -> CallableExpression | dict[str, CallableExpression] | None
```

**Explanation:** Classify a case.

**Parameters:**
- `case`: `Case | SQLTable` — The case to classify.
- `modify_case`: `bool` = `False` — Whether to modify the original case attributes with the conclusion or not.
- `case_query`: `CaseQuery | None` = `None` — The case query containing the case to classify and the target category to compare the case with.

**Returns:** `CallableExpression | dict[str, CallableExpression] | None` — The category that the case belongs to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR._classify`, `krrood.ripple_down_rules.rdr.MultiClassRDR._classify`, `krrood.ripple_down_rules.rdr.GeneralRDR._classify`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:443 (RippleDownRules.classify)`

#### `RippleDownRules.fit_case`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L463-L536`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L463-L536) (74 LOC)

```python
def fit_case(self, *, case_query: CaseQuery, expert: Expert | None=None, update_existing_rules: bool=True, ask_now: Callable=lambda _: False, clear_expert_answers: bool=True, ask_now_target: Any | None=None, **kwargs) -> CallableExpression | dict[str, CallableExpression]
```

**Explanation:** Fits the RDR tree to a single `case_query` with incremental expert knowledge acquisition. Populates classifier metadata (`name`, `case_type`, `case_name`), defaults `expert` to `Human`, and when `case_query.target is None` classifies a copy of the case, checks `should_i_ask_the_expert_for_a_target` and `ask_now`, and either constructs a target from `ask_now_target` or queries `expert.ask_for_conclusion`. Calls `update_start_rule` and subclass `_fit_case`, and auto-saves the model (optionally clearing expert answers) whenever `self.save_dir` is set.

**Contract (Docstring):** Fit the classifier to a case and ask the expert for refinements or alternatives if the classification is
incorrect by comparing the case with the target category.

some conclusions with the type required by the case query.

**Parameters:**
- `case_query`: `CaseQuery` — The query containing the case to classify and the target category to compare the case with.
- `expert`: `Expert | None` = `None` — The expert to ask for differentiating features as new rule conditions.
- `update_existing_rules`: `bool` = `True` — Whether to update the existing same conclusion type rules that already gave
- `ask_now`: `Callable` = `lambda _: False` — Whether to ask the expert for refinements or alternatives.
- `clear_expert_answers`: `bool` = `True` — Whether to clear expert answers after saving the new rule.
- `ask_now_target`: `Any | None` = `None` — The target output for the case that is triggers the ask_now function to return True.
- `**kwargs`

**Returns:** `CallableExpression | dict[str, CallableExpression]` — The category that the case belongs to.

**Implementation Details:**
- Mutates state: `self.case_name`, `self.case_type`, `self.name`
- Key calls: `self.save`, `expert.clear_answers`, `self._fit_case`, `self.update_start_rule`, `copy`, `self.classify`, `self.should_i_ask_the_expert_for_a_target`, `ask_now`, `CallableExpression`, `expert.ask_for_conclusion` (+2 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 8)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:372 (RippleDownRules.fit)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:206 (RDRDecorator.decorator.wrapper.fit)`
- Test references: `test/krrood_test/test_ripple_down_rules/conftest.py:95 (view_rdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:76 (TestRDR.test_classify_scrdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:250 (TestRDR.test_scrdr_incremental_save_and_load)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:499 (TestRDR.test_classify_mcrdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr_world/conftest.py:134 (drawer_rdr)` (+3 more)

#### `RippleDownRules.should_i_ask_the_expert_for_a_target`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L539-L570`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L539-L570) (32 LOC)

```python
@staticmethod
def should_i_ask_the_expert_for_a_target(*, conclusions: Any | dict[str, Any], case_query: CaseQuery, update_existing: bool) -> bool
```

**Explanation:** Static decision predicate determining whether `fit_case` must prompt the expert for a target conclusion given current `conclusions` and `case_query`. Returns `True` if `conclusions` is `None` (when `NoneType` is not allowed), an empty iterable, a dict missing `case_query.attribute_name`, contains no value matching `case_query.core_attribute_type`, or if `update_existing` is `True`; otherwise returns `False`.

**Contract (Docstring):** Determine if the rdr should ask the expert for the target of a given case query.

**Parameters:**
- `conclusions`: `Any | dict[str, Any]` — The conclusions of the case.
- `case_query`: `CaseQuery` — The query containing the case to classify.
- `update_existing`: `bool` — Whether to update rules that gave the required type of conclusions.

**Returns:** `bool` — True if the rdr should ask the expert, False otherwise.

**Implementation Details:**
- Key calls: `all`, `isinstance`, `make_list`, `type`, `is_iterable`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:509 (RippleDownRules.fit_case)`

#### `RippleDownRules._fit_case`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L573-L584`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L573-L584) (12 LOC)

```python
@abstractmethod
def _fit_case(self, *, case_query: CaseQuery, expert: Expert | None=None, **kwargs) -> CallableExpression | dict[str, CallableExpression]
```

**Explanation:** Fit the RDR on a case, and ask the expert for refinements or alternatives if the classification is incorrect by
comparing the case with the target category.

**Parameters:**
- `case_query`: `CaseQuery` — The query containing the case to classify and the target category to compare the case with.
- `expert`: `Expert | None` = `None` — The expert to ask for differentiating features as new rule conditions.
- `**kwargs`

**Returns:** `CallableExpression | dict[str, CallableExpression]` — The category that the case belongs to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR._fit_case`, `krrood.ripple_down_rules.rdr.MultiClassRDR._fit_case`, `krrood.ripple_down_rules.rdr.GeneralRDR._fit_case`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:529 (RippleDownRules.fit_case)`

#### `RippleDownRules.update_start_rule`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L587-L594`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L587-L594) (8 LOC)

```python
@abstractmethod
def update_start_rule(self, *, case_query: CaseQuery, expert: Expert)
```

**Explanation:** Update the starting rule of the classifier.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to update the starting rule with.
- `expert`: `Expert` — The expert to ask for differentiating features as new rule conditions.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.update_start_rule`, `krrood.ripple_down_rules.rdr.MultiClassRDR.update_start_rule`, `krrood.ripple_down_rules.rdr.GeneralRDR.update_start_rule`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:527 (RippleDownRules.fit_case)`

#### `RippleDownRules.update_figures`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L596-L612`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L596-L612) (17 LOC)

```python
def update_figures(self) -> None
```

**Explanation:** Update the figures of the classifier.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.fig`
- Key calls: `isinstance`, `enumerate`, `self.start_rules_dict.items`, `plt.figure`, `draw_tree`
- Raises: `ModuleNotFoundError` (If matplotlib is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:390 (RippleDownRules.fit)`
- Test references: `test/krrood_test/test_optional_modules.py:116 (test_updating_rule_tree_figures_without_matplotlib_raises)`

#### `RippleDownRules.type_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L615-L616`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L615-L616) (2 LOC)

```python
@property
def type_(self)
```

**Explanation:** Property returning `self.__class__`, exposing the concrete RDR subclass type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:55 (DataclassRenderer._initialized_base_classes)`, `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:124 (InstanceFilteredDomain.__iter__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:159 (InstancesOfType.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:170 (InstancesOfType.__iter__)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:53 (WrappedTableNotFound.__post_init__)`, `krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:99 (InvalidEllipsis.error_message)`

#### `RippleDownRules.get_generated_defs_file_path`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L619-L628`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L619-L628) (10 LOC)

```python
@classmethod
def get_generated_defs_file_path(cls, *, model_path: str) -> str
```

**Explanation:** Get the path to the python file that contains the RDR classifier function definitions.

**Parameters:**
- `model_path`: `str` — The path to the model directory.

**Returns:** `str` — The path to the generated python file.

**Implementation Details:**
- Key calls: `cls.get_generated_python_file_path(model_path=model_path).replace`, `cls.get_generated_python_file_path`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RippleDownRules.get_generated_python_file_path`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L631-L639`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L631-L639) (9 LOC)

```python
@classmethod
def get_generated_python_file_path(cls, *, model_path: str) -> str
```

**Explanation:** Get the path to the python file that contains the RDR classifier function.

**Parameters:**
- `model_path`: `str` — The path to the model directory.

**Returns:** `str` — The path to the generated python file.

**Implementation Details:**
- Key calls: `os.path.join`, `cls.get_model_name_from_model_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:626 (RippleDownRules.get_generated_defs_file_path)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:724 (RippleDownRules.get_rdr_classifier_from_python_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:968 (RDRWithCodeWriter.read_rule_tree_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1126 (RDRWithCodeWriter.get_and_import_model_python_modules)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2008 (GeneralRDR.update_from_python)`

#### `RippleDownRules.get_model_name_from_model_path`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L642-L656`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L642-L656) (15 LOC)

```python
@classmethod
def get_model_name_from_model_path(cls, *, model_path: str) -> str
```

**Explanation:** Get the model name from the model path.

**Parameters:**
- `model_path`: `str` — The path to the model directory.

**Returns:** `str` — The name of the model.

**Implementation Details:**
- Key calls: `file_name.replace`, `FileNotFoundError`, `get_file_that_ends_with`, `cls.get_acronym().lower`, `cls.get_acronym`
- Raises: `FileNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:638 (RippleDownRules.get_generated_python_file_path)`

#### `RippleDownRules.generated_python_file_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L659-L662`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L659-L662) (4 LOC)

```python
@property
def generated_python_file_name(self) -> str
```

**Explanation:** Property returning the base filename stem for generated classifier modules, lazily initializing `self._generated_python_file_name` from `self._default_generated_python_file_name` on first access.

**Returns:** `str`

**Implementation Details:**
- Mutates state: `self._generated_python_file_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:272 (RippleDownRules.save)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:721 (RippleDownRules.get_rdr_classifier_from_python_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1043 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1177 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1270 (RDRWithCodeWriter.generated_python_defs_file_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1389 (SingleClassRDR._write_to_python)` (+1 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:102 (TestRDR.test_read_scrdr_tree)`

#### `RippleDownRules.generated_python_file_name[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L665-L670`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L665-L670) (6 LOC)

```python
@generated_python_file_name.setter
def generated_python_file_name(self, value: str)
```

**Explanation:** Set the generated python file name.

**Parameters:**
- `value`: `str` — The new value for the generated python file name.

**Implementation Details:**
- Mutates state: `self._generated_python_file_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:272 (RippleDownRules.save)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:721 (RippleDownRules.get_rdr_classifier_from_python_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1043 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1177 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1270 (RDRWithCodeWriter.generated_python_defs_file_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1389 (SingleClassRDR._write_to_python)` (+1 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:102 (TestRDR.test_read_scrdr_tree)`

#### `RippleDownRules._default_generated_python_file_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L674-L678`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L674-L678) (5 LOC)

```python
@property
@abstractmethod
def _default_generated_python_file_name(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The default generated python file name.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter._default_generated_python_file_name`, `krrood.ripple_down_rules.rdr.GeneralRDR._default_generated_python_file_name`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:661 (RippleDownRules.generated_python_file_name)`

#### `RippleDownRules.update_from_python`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L681-L698`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L681-L698) (18 LOC)

```python
@abstractmethod
def update_from_python(self, *, model_dir: str, parent_package_name: str | None=None, python_file_path: str | None=None, update_rule_tree: bool=False)
```

**Explanation:** Update the rules from the generated python file, that might have been modified by the user.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_dir`: `str` — The directory where the generated python file is located.
- `parent_package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this
- `python_file_path`: `str | None` = `None` — The path to the generated python file that contains the RDR classifier function.
- `update_rule_tree`: `bool` = `False` — Whether to update the rule tree from the python file or not.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.update_from_python`, `krrood.ripple_down_rules.rdr.GeneralRDR.update_from_python`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:153 (RippleDownRules.update_model)`

#### `RippleDownRules.get_acronym`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L701-L710`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L701-L710) (10 LOC)

```python
@classmethod
def get_acronym(cls) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The acronym of the classifier.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:650 (RippleDownRules.get_model_name_from_model_path)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1266 (RDRWithCodeWriter._default_generated_python_file_name)`

#### `RippleDownRules.get_rdr_classifier_from_python_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L712-L733`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L712-L733) (22 LOC)

```python
def get_rdr_classifier_from_python_file(self, *, package_name: str) -> Callable[[Any], Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `package_name`: `str` — The name of the package that contains the RDR classifier function.

**Returns:** `Callable[[Any], Any]` — The module that contains the rdr classifier function.

**Implementation Details:**
- Key calls: `importlib.reload`, `importlib.import_module`, `Path`, `self.get_generated_python_file_path`, `get_import_path_from_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:222 (RDRDecorator.decorator.wrapper)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:261 (test_write_two_molecules_model_to_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:293 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:333 (TestRDR.test_write_mcrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:390 (TestRDR.test_write_grdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:427 (TestRDR.test_write_multi_line_scrdr_to_python_file)` (+6 more)

### Class `TreeBuilder`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L736-L843`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L736-L843) | **Bases:** `ast.NodeVisitor`, `ABC` | **Class references:** 5 prod, 0 test

Parses an AST of nested if-elif statements and reconstructs the tree.

#### `TreeBuilder.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L739-L743`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L739-L743) (5 LOC)

```python
def __init__(self)
```

**Explanation:** Initializes the `ast.NodeVisitor` parser state (`root`, `current_parent`, `current_edge`, `default_conclusion`) used by `from_python` to reconstruct an in-memory `Rule` tree from generated `if`/`elif`/`else` classifier code.

**Implementation Details:**
- Mutates state: `self.current_edge`, `self.current_parent`, `self.default_conclusion`, `self.root`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TreeBuilder.visit_FunctionDef`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L745-L748`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L745-L748) (4 LOC)

```python
def visit_FunctionDef(self, node)
```

**Explanation:** Finds the main function and starts parsing its body.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `self.visit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `ast.NodeVisitor.visit_FunctionDef`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:978 (RDRWithCodeWriter.read_rule_tree_from_python)`

#### `TreeBuilder.visit_If`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L750-L784`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L750-L784) (35 LOC)

```python
def visit_If(self, node)
```

**Explanation:** AST visitor method that reconstructs `Rule` nodes and refinement/alternative edges from a generated classifier's `if`/`elif`/`else` tree. Extracts the `rule_uid` from `conditions_<uid>`, instantiates `get_new_rule_type(node=node)`, attaches it under `current_parent` via `update_current_parent` (or sets `self.root`), recursively visits `node.body` along the refinement edge, and traverses `node.orelse` along the alternative edge (handling nested `elif` chains and `else` return statements).

**Contract (Docstring):** Handles if-elif blocks and creates nodes.

**Parameters:**
- `node`

**Implementation Details:**
- Recursive implementation.
- Mutates state: `self.current_edge`, `self.current_parent`, `self.root`
- Key calls: `self.get_alternative_edge`, `isinstance`, `self.visit_If`, `self.process_else_statement`, `self.get_refinement_edge`, `self.visit`, `self.update_current_parent`, `new_rule_type`, `self.get_new_rule_type`, `condition.split` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_If`
- Overridden by: `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.visit_If`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:877 (MultiClassTreeBuilder.visit_If)`

#### `TreeBuilder.process_else_statement`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L787-L793`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L787-L793) (7 LOC)

```python
@abstractmethod
def process_else_statement(self, *, stmt: ast.AST)
```

**Explanation:** Process the else statement in the if-elif-else block.

**Parameters:**
- `stmt`: `ast.AST` — The else statement to process.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassTreeBuilder.process_else_statement`, `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.process_else_statement`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:782 (TreeBuilder.visit_If)`

#### `TreeBuilder.get_refinement_edge`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L796-L801`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L796-L801) (6 LOC)

```python
@abstractmethod
def get_refinement_edge(self, *, node: ast.AST) -> RDREdge
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the edge type from.

**Returns:** `RDREdge` — The refinement edge type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassTreeBuilder.get_refinement_edge`, `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.get_refinement_edge`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:771 (TreeBuilder.visit_If)`

#### `TreeBuilder.get_alternative_edge`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L804-L809`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L804-L809) (6 LOC)

```python
@abstractmethod
def get_alternative_edge(self, *, node: ast.AST) -> RDREdge
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the alternative edge type from.

**Returns:** `RDREdge` — The alternative edge type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassTreeBuilder.get_alternative_edge`, `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.get_alternative_edge`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:777 (TreeBuilder.visit_If)`

#### `TreeBuilder.get_new_rule_type`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L812-L818`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L812-L818) (7 LOC)

```python
@abstractmethod
def get_new_rule_type(self, *, node: ast.AST) -> type[Rule]
```

**Explanation:** Get the new rule type to create.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the rule type from.

**Returns:** `type[Rule]` — The new rule type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassTreeBuilder.get_new_rule_type`, `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.get_new_rule_type`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:757 (TreeBuilder.visit_If)`

#### `TreeBuilder.update_current_parent`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L821-L826`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L821-L826) (6 LOC)

```python
@abstractmethod
def update_current_parent(self, *, new_node: Rule)
```

**Explanation:** Update the current parent rule with the new node.

**Parameters:**
- `new_node`: `Rule` — The new node to set as the current parent.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassTreeBuilder.update_current_parent`, `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.update_current_parent`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:762 (TreeBuilder.visit_If)`

#### `TreeBuilder.visit_Return`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L828-L837`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L828-L837) (10 LOC)

```python
def visit_Return(self, node)
```

**Explanation:** Handles return statements as leaf nodes.

**Parameters:**
- `node`

**Implementation Details:**
- Mutates state: `self.default_conclusion`
- Key calls: `isinstance`, `ast.literal_eval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Return`
- Overridden by: `krrood.ripple_down_rules.rdr.MultiClassTreeBuilder.visit_Return`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:868 (SingleClassTreeBuilder.process_else_statement)`

#### `TreeBuilder.get_condition_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L839-L843`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L839-L843) (5 LOC)

```python
def get_condition_name(self, *, node)
```

**Explanation:** Extracts the condition function name from an AST expression.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:752 (TreeBuilder.visit_If)`

### Class `SingleClassTreeBuilder`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L846-L870`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L846-L870) | **Bases:** `TreeBuilder` | **Class references:** 1 prod, 0 test

Parses an AST of generated SingleClassRDR classifier and reconstructs the rdr tree.

#### `SingleClassTreeBuilder.get_new_rule_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L849-L850`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L849-L850) (2 LOC)

```python
def get_new_rule_type(self, *, node: ast.AST) -> type[Rule]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.TreeBuilder.get_new_rule_type`):** Get the new rule type to create.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the rule type from.

**Returns:** `type[Rule]` — The new rule type.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.get_new_rule_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.get_new_rule_type`

#### `SingleClassTreeBuilder.get_refinement_edge`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L852-L853`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L852-L853) (2 LOC)

```python
def get_refinement_edge(self, *, node: ast.AST) -> RDREdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the edge type from.

**Returns:** `RDREdge` — The refinement edge type.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.get_refinement_edge) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.get_refinement_edge`

#### `SingleClassTreeBuilder.get_alternative_edge`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L855-L856`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L855-L856) (2 LOC)

```python
def get_alternative_edge(self, *, node: ast.AST) -> RDREdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the alternative edge type from.

**Returns:** `RDREdge` — The alternative edge type.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.get_alternative_edge) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.get_alternative_edge`

#### `SingleClassTreeBuilder.update_current_parent`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L858-L862`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L858-L862) (5 LOC)

```python
def update_current_parent(self, *, new_node: Rule)
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.TreeBuilder.update_current_parent`):** Update the current parent rule with the new node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `new_node`: `Rule` — The new node to set as the current parent.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.update_current_parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.update_current_parent`

#### `SingleClassTreeBuilder.process_else_statement`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L864-L870`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L864-L870) (7 LOC)

```python
def process_else_statement(self, *, stmt: ast.AST)
```

**Explanation:** Handles the else statement in the if-elif-else block.

**Parameters:**
- `stmt`: `ast.AST` — The else statement to process.

**Implementation Details:**
- Mutates state: `self.current_parent`
- Key calls: `isinstance`, `self.visit_Return`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.process_else_statement) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.process_else_statement`

### Class `MultiClassTreeBuilder`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L873-L955`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L873-L955) | **Bases:** `TreeBuilder` | **Class references:** 1 prod, 0 test

Parses an AST of generated MultiClassRDR classifier and reconstructs the rdr tree.

#### `MultiClassTreeBuilder.visit_If`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L876-L881`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L876-L881) (6 LOC)

```python
def visit_If(self, stmt: ast.If)
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.TreeBuilder.visit_If`):** Handles if-elif blocks and creates nodes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `stmt`: `ast.If`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `isinstance`, `self.current_parent.conditions.replace`, `super().visit_If`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.visit_If, ast.NodeVisitor.visit_If) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.visit_If`, `ast.NodeVisitor.visit_If`

#### `MultiClassTreeBuilder.visit_Return`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L883-L884`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L883-L884) (2 LOC)

```python
def visit_Return(self, node)
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.TreeBuilder.visit_Return`):** Handles return statements as leaf nodes.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `node`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.visit_Return, ast.NodeVisitor.visit_Return) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.visit_Return`, `ast.NodeVisitor.visit_Return`

#### `MultiClassTreeBuilder.get_new_rule_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L886-L896`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L886-L896) (11 LOC)

```python
def get_new_rule_type(self, *, node: ast.AST) -> type[Rule]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.TreeBuilder.get_new_rule_type`):** Get the new rule type to create.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the rule type from.

**Returns:** `type[Rule]` — The new rule type.

**Implementation Details:**
- Key calls: `self.get_refinement_rule_type`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.get_new_rule_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.get_new_rule_type`

#### `MultiClassTreeBuilder.get_alternative_edge`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L898-L902`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L898-L902) (5 LOC)

```python
def get_alternative_edge(self, *, node: ast.AST) -> RDREdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the alternative edge type from.

**Returns:** `RDREdge` — The alternative edge type.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.get_alternative_edge) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.get_alternative_edge`

#### `MultiClassTreeBuilder.get_refinement_edge`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L904-L906`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L904-L906) (3 LOC)

```python
def get_refinement_edge(self, *, node: ast.AST) -> RDREdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the edge type from.

**Returns:** `RDREdge` — The refinement edge type.

**Implementation Details:**
- Key calls: `self.get_refinement_edge_from_refinement_rule`, `self.get_refinement_rule_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.get_refinement_edge) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.get_refinement_edge`

#### `MultiClassTreeBuilder.get_refinement_edge_from_refinement_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L908-L920`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L908-L920) (13 LOC)

```python
def get_refinement_edge_from_refinement_rule(self, *, rule_type: type[Rule]) -> RDREdge
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rule_type`: `type[Rule]` — The type of the rule to determine the refinement edge from.

**Returns:** `RDREdge` — The refinement edge type based on the rule type.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:906 (MultiClassTreeBuilder.get_refinement_edge)`

#### `MultiClassTreeBuilder.get_refinement_rule_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L922-L936`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L922-L936) (15 LOC)

```python
def get_refinement_rule_type(self, *, node: ast.AST) -> type[Rule]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.AST` — The current AST node to determine the rule type from.

**Returns:** `type[Rule]` — The rule type based on the node body.

**Implementation Details:**
- Recursive implementation.
- Key calls: `ValueError`, `len`, `isinstance`, `self.get_refinement_rule_type`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:894 (MultiClassTreeBuilder.get_new_rule_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:905 (MultiClassTreeBuilder.get_refinement_edge)`

#### `MultiClassTreeBuilder.update_current_parent`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L938-L951`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L938-L951) (14 LOC)

```python
def update_current_parent(self, *, new_node: Rule)
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.TreeBuilder.update_current_parent`):** Update the current parent rule with the new node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `new_node`: `Rule` — The new node to set as the current parent.

**Implementation Details:**
- Key calls: `isinstance`, `hasattr`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.update_current_parent) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.update_current_parent`

#### `MultiClassTreeBuilder.process_else_statement`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L953-L955`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L953-L955) (3 LOC)

```python
def process_else_statement(self, *, stmt: ast.AST)
```

**Explanation:** Handles the else statement in the if-elif-else block.

**Parameters:**
- `stmt`: `ast.AST` — The else statement to process.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.TreeBuilder.process_else_statement) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.TreeBuilder.process_else_statement`

### Class `RDRWithCodeWriter`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L958-L1295`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L958-L1295) | **Bases:** `RippleDownRules`, `ABC` | **Class references:** 2 prod, 0 test

#### `RDRWithCodeWriter.read_rule_tree_from_python`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L960-L980`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L960-L980) (21 LOC)

```python
@classmethod
def read_rule_tree_from_python(cls, *, model_path: str, python_file_path: str | None=None) -> Rule
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `model_path`: `str` — The path to the generated python file that contains the RDR classifier function.
- `python_file_path`: `str | None` = `None` — The path to the generated python file that contains the RDR classifier function.

**Returns:** `Rule` — Returns `builder.root`.

**Implementation Details:**
- Key calls: `isinstance`, `builder.visit_FunctionDef`, `cls.get_tree_builder_class()`, `cls.get_tree_builder_class`, `ast.parse`, `open`, `f.read`, `cls.get_generated_python_file_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1024 (RDRWithCodeWriter.update_from_python)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:105 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:146 (TestRDR.test_read_mcrdr_tree)`

#### `RDRWithCodeWriter.get_tree_builder_class`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L984-L989`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L984-L989) (6 LOC)

```python
@classmethod
@abstractmethod
def get_tree_builder_class(cls) -> type[TreeBuilder]
```

**Explanation:** This should be either SingleClassTreeBuilder or MultiClassTreeBuilder.

**Returns:** `type[TreeBuilder]` — The class that builds the rule tree from the generated python file.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.get_tree_builder_class`, `krrood.ripple_down_rules.rdr.MultiClassRDR.get_tree_builder_class`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:973 (RDRWithCodeWriter.read_rule_tree_from_python)`

#### `RDRWithCodeWriter.all_rules`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L992-L1004`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L992-L1004) (13 LOC)

```python
@property
def all_rules(self) -> list[Rule]
```

**Explanation:** Get all rules in the classifier.

**Returns:** `list[Rule]` — A list of all rules in the classifier.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1027 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1278 (RDRWithCodeWriter.conclusion_type)`

#### `RDRWithCodeWriter.update_from_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1006-L1106`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1006-L1106) (101 LOC)

```python
def update_from_python(self, *, model_dir: str, parent_package_name: str | None=None, python_file_path: str | None=None, update_rule_tree: bool=False)
```

**Explanation:** Synchronizes an RDR's rules, conditions, conclusions, and metadata with edits made directly to its generated Python modules (`<model>.py` and `<model>_defs.py`). Optionally rebuilds `self.start_rule` from the AST when `update_rule_tree=True`, imports both modules, extracts every `conditions_<uid>` and `conclusion_<uid>` function source via `extract_function_source`, recovers import scopes, parses return type annotations (handling both live function objects and signature strings), and recompiles each rule's `CallableExpression` objects.

**Contract (Docstring):** Update the rules from the generated python file, that might have been modified by the user.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_dir`: `str` — The directory where the generated python file is located.
- `parent_package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this
- `python_file_path`: `str | None` = `None` — The path to the generated python file that contains the RDR classifier function.
- `update_rule_tree`: `bool` = `False` — Whether to update the rule tree from the python file or not.

**Implementation Details:**
- Mutates state: `self.generated_python_file_name`, `self.start_rule`
- Key calls: `'\n'.join`, `user_input.split`, `CallableExpression`, `isinstance`, `ast.parse`, `ast.unparse`, `defs_module.__dict__.get`, `function_signature.split('->')[-1].strip`, `function_signature.split`, `eval` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.update_from_python`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:323 (RippleDownRules.from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1864 (GeneralRDR.from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2034 (GeneralRDR.update_from_python)`

#### `RDRWithCodeWriter.get_and_import_model_python_modules`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1109-L1138`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1109-L1138) (30 LOC)

```python
@classmethod
def get_and_import_model_python_modules(cls, *, model_dir: str, python_file_path: str | None=None, parent_package_name: str | None=None) -> tuple[ModuleType, ModuleType]
```

**Explanation:** Classmethod resolving and dynamically importing the paired `(main_module, defs_module)` Python files of a saved RDR model. Locates `main_file_path` via `get_generated_python_file_path` if not given (raising `ModuleNotFoundError` if absent), derives `defs_file_path` by replacing `'.py'` with `'_defs.py'`, and delegates to `get_and_import_python_modules_in_a_package`.

**Contract (Docstring):** Get and import the python modules that contain the RDR classifier function and definitions.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_dir`: `str` — The path to the directory where the generated python files are located.
- `python_file_path`: `str | None` = `None` — The path to the generated python file that contains the RDR classifier function.
- `parent_package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Returns:** `tuple[ModuleType, ModuleType]` — A tuple containing the main module and the defs module.

**Implementation Details:**
- Key calls: `get_and_import_python_modules_in_a_package`, `main_file_path.replace`, `os.path.exists`, `ModuleNotFoundError`, `cls.get_generated_python_file_path`
- Raises: `ModuleNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1038 (RDRWithCodeWriter.update_from_python)`

#### `RDRWithCodeWriter.write_rules_as_source_code_to_file`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1141-L1160`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1141-L1160) (20 LOC)

```python
@abstractmethod
def write_rules_as_source_code_to_file(self, *, rule: Rule, filename: str, parent_indent: str='', defs_file: str | None=None, package_name: str | None=None)
```

**Explanation:** Write the rules as source code to a file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `rule`: `Rule` — The rule to write as source code.
- `filename`: `str` — The file to write the source code to.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.
- `defs_file`: `str | None` = `None` — The file to write the definitions to.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.write_rules_as_source_code_to_file`, `krrood.ripple_down_rules.rdr.MultiClassRDR.write_rules_as_source_code_to_file`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1212 (RDRWithCodeWriter._write_to_python)`

#### `RDRWithCodeWriter._write_to_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1162-L1218`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1162-L1218) (57 LOC)

```python
def _write_to_python(self, *, model_dir: str, package_name: str | None=None)
```

**Explanation:** Serializes a single-class or multi-class RDR tree into two executable Python modules inside `model_dir`: `<name>_defs.py` (holding condition and conclusion helper functions plus their imports) and `<name>.py` (declaring `attribute_name`, `conclusion_type`, `mutually_exclusive`, RDR metadata, and the `classify(case, **kwargs)` entry point). Collects importable types via `_get_types_to_import`, writes headers and `create_case`/`copy_case` normalization boilerplate, and delegates recursive `if`/`elif`/`else` emission to `write_rules_as_source_code_to_file`.

**Contract (Docstring):** Write the tree of rules as source code to a file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_dir`: `str` — The path to the directory to write the source code to.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Implementation Details:**
- Key calls: `self.write_rules_as_source_code_to_file`, `open`, `imports.append`, `f.write`, `'\n'.join`, `', '.join`, `stringify_type_hint`, `self.write_rdr_metadata_to_pyton_file`, `defs_imports.append`, `get_imports_from_types` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 11)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._write_to_python`
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR._write_to_python`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1388 (SingleClassRDR._write_to_python)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:260 (test_write_two_molecules_model_to_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:292 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:332 (TestRDR.test_write_mcrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:389 (TestRDR.test_write_grdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:426 (TestRDR.test_write_multi_line_scrdr_to_python_file)` (+6 more)

#### `RDRWithCodeWriter.conclusion_type_hint`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1222-L1226`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1222-L1226) (5 LOC)

```python
@property
@abstractmethod
def conclusion_type_hint(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The type hint of the conclusion of the rdr as a string.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.conclusion_type_hint`, `krrood.ripple_down_rules.rdr.MultiClassRDR.conclusion_type_hint`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1191 (RDRWithCodeWriter._write_to_python)`

#### `RDRWithCodeWriter._get_types_to_import`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1228-L1257`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1228-L1257) (30 LOC)

```python
def _get_types_to_import(self) -> tuple[set[type | Callable], set[type]]
```

**Explanation:** Walks `self.start_rule` and all its descendants to assemble the pair `(main_types, defs_types)` of Python symbols needing `import` lines in the generated main and defs files. Harvests every hashable object referenced in each rule's condition and conclusion `scope` dictionaries into `defs_types`, adds `self.case_type`, `self.conclusion_type`, `Union`, `Optional`, `Case`, `create_case`, and `copy_case` to `main_types`, and returns both sets.

**Returns:** `tuple[set[type | Callable], set[type]]` — The types of the main and defs files of the RDR classifier that will be imported.

**Implementation Details:**
- Key calls: `main_types.update`, `defs_types.add`, `make_set`, `main_types.add`, `set`, `list`, `scope.values`, `hash`, `scope_values.add`, `defs_types.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR._get_types_to_import`, `krrood.ripple_down_rules.rdr.MultiClassRDR._get_types_to_import`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1181 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1448 (SingleClassRDR._get_types_to_import)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1660 (MultiClassRDR._get_types_to_import)`

#### `RDRWithCodeWriter._default_generated_python_file_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1260-L1266`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1260-L1266) (7 LOC)

```python
@property
def _default_generated_python_file_name(self) -> str | None
```

**Explanation:** Computes and returns the `_default_generated_python_file_name` value via `str_to_snake_case, self.get_acronym().lower, self.get_acronym`.

**Returns:** `str | None` — The default generated python file name.

**Implementation Details:**
- Key calls: `str_to_snake_case`, `self.get_acronym().lower`, `self.get_acronym`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._default_generated_python_file_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._default_generated_python_file_name`

#### `RDRWithCodeWriter.generated_python_defs_file_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1269-L1270`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1269-L1270) (2 LOC)

```python
@property
def generated_python_defs_file_name(self) -> str
```

**Explanation:** Property returning the companion definitions module stem `f'{self.generated_python_file_name}_defs'` where condition and conclusion helper functions are emitted.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1178 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1193 (RDRWithCodeWriter._write_to_python)`

#### `RDRWithCodeWriter.conclusion_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1273-L1280`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1273-L1280) (8 LOC)

```python
@property
def conclusion_type(self) -> tuple[type]
```

**Explanation:** Read-only property returning `tuple(set(all_types))`.

**Returns:** `tuple[type]` — The type of the conclusion of the RDR classifier.

**Implementation Details:**
- Key calls: `tuple`, `set`, `all_types.extend`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 14, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.conclusion_type`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1199 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1252 (RDRWithCodeWriter._get_types_to_import)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1460 (SingleClassRDR.conclusion_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1549 (MultiClassRDR._classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1649 (MultiClassRDR.conclusion_type_hint)`

#### `RDRWithCodeWriter.attribute_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1283-L1287`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1283-L1287) (5 LOC)

```python
@property
def attribute_name(self) -> str
```

**Explanation:** Read-only property returning `self.start_rule.conclusion_name`.

**Returns:** `str` — The name of the attribute that the classifier is classifying.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1195 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1266 (RDRWithCodeWriter._default_generated_python_file_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1548 (MultiClassRDR._classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1912 (GeneralRDR.start_rule)`

#### `RDRWithCodeWriter.start_rule_type`

- **Kind:** `abstract_staticmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1291-L1295`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1291-L1295) (5 LOC)

```python
@staticmethod
@abstractmethod
def start_rule_type() -> type[Rule]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `type[Rule]` — The type of the starting rule of the RDR classifier.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.ripple_down_rules.rdr.SingleClassRDR.start_rule_type`, `krrood.ripple_down_rules.rdr.MultiClassRDR.start_rule_type`

### Class `SingleClassRDR`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1298-L1467`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1298-L1467) | **Bases:** `RDRWithCodeWriter` | **Class references:** 8 prod, 33 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mutually_exclusive` | `bool` | `True` | The output of the classification of this rdr negates all other possible outputs, there can only be one true value. |

#### `SingleClassRDR.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1304-L1310`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1304-L1310) (7 LOC)

```python
def __init__(self, default_conclusion: Any | None=None, **kwargs)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `default_conclusion`: `Any | None` = `None` — The default conclusion for the classifier if no rules fire.
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.default_conclusion`
- Key calls: `super(SingleClassRDR, self).__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.__init__`

#### `SingleClassRDR.get_tree_builder_class`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1313-L1314`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1313-L1314) (2 LOC)

```python
@classmethod
def get_tree_builder_class(cls) -> type[TreeBuilder]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.get_tree_builder_class`):** This should be either SingleClassTreeBuilder or MultiClassTreeBuilder.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `type[TreeBuilder]` — The class that builds the rule tree from the generated python file.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter.get_tree_builder_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.get_tree_builder_class`

#### `SingleClassRDR._fit_case`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1316-L1340`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1316-L1340) (25 LOC)

```python
def _fit_case(self, *, case_query: CaseQuery, expert: Expert | None=None, **kwargs) -> CaseAttribute | CallableExpression | None
```

**Explanation:** Fits a mutually-exclusive `SingleClassRDR` to `case_query`. Updates `self.default_conclusion` if `case_query.default_value` differs, evaluates the current tree via `self.evaluate(case=case_query.case)`, and if the terminal rule failed to fire (with no default) or produced a conclusion differing from `case_query.target_value`, requests differentiating conditions from `expert.ask_for_conditions` and attaches a refinement or alternative child via `pred.fit_rule(case_query=case_query)` before returning `self.classify`.

**Contract (Docstring):** Classify a case, and ask the user for refinements or alternatives if the classification is incorrect by
comparing the case with the target category if provided.

**Parameters:**
- `case_query`: `CaseQuery` — The case to classify and the target category to compare the case with.
- `expert`: `Expert | None` = `None` — The expert to ask for differentiating features as new rule conditions.
- `**kwargs`

**Returns:** `CaseAttribute | CallableExpression | None` — The category that the case belongs to.

**Implementation Details:**
- Mutates state: `self.default_conclusion`
- Key calls: `self.classify`, `pred.conclusion`, `expert.ask_for_conditions`, `pred.fit_rule`, `self.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._fit_case) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._fit_case`

#### `SingleClassRDR.update_start_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1342-L1351`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1342-L1351) (10 LOC)

```python
def update_start_rule(self, *, case_query: CaseQuery, expert: Expert)
```

**Explanation:** Update the starting rule of the classifier.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to update the starting rule with.
- `expert`: `Expert` — The expert to ask for differentiating features as new rule conditions.

**Implementation Details:**
- Mutates state: `self.start_rule`
- Key calls: `expert.ask_for_conditions`, `SingleClassRule.from_case_query`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules.update_start_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.update_start_rule`

#### `SingleClassRDR._classify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1353-L1378`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1353-L1378) (26 LOC)

```python
def _classify(self, *, case: Case, modify_case: bool=False, case_query: CaseQuery | None=None) -> Any | None
```

**Explanation:** Classifies `case` in a `SingleClassRDR` by evaluating the decision tree via `self.evaluate(case=case)` to locate the last fired rule `pred`. Computes `pred.conclusion(case)` if `pred` fired (marking `pred.contributed`, `pred.last_conclusion`, and `pred.contributed_to_case_query` for visualization) or falls back to `self.default_conclusion` otherwise.

**Contract (Docstring):** Classify a case by recursively evaluating the rules until a rule fires or the last rule is reached.

**Parameters:**
- `case`: `Case` — The case to classify.
- `modify_case`: `bool` = `False` — Whether to modify the original case attributes with the conclusion or not.
- `case_query`: `CaseQuery | None` = `None` — The case query containing the case and the target category to compare the case with.

**Returns:** `Any | None` — The category that the case belongs to.

**Implementation Details:**
- Key calls: `pred.conclusion`, `self.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._classify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._classify`

#### `SingleClassRDR.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1380-L1385`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1380-L1385) (6 LOC)

```python
def evaluate(self, *, case: Case) -> SingleClassRule
```

**Explanation:** Evaluate the starting rule on a case.

**Parameters:**
- `case`: `Case`

**Returns:** `SingleClassRule` — Returns `matched_rule if matched_rule is not None else self.start_rule`.

**Implementation Details:**
- Key calls: `self.start_rule`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1333 (SingleClassRDR._fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1367 (SingleClassRDR._classify)`

#### `SingleClassRDR._write_to_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1387-L1390`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1387-L1390) (4 LOC)

```python
def _write_to_python(self, *, model_dir: str, package_name: str | None=None)
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.RDRWithCodeWriter._write_to_python`):** Write the tree of rules as source code to a file.

is required in case of relative imports in the generated python file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `model_dir`: `str` — The path to the directory to write the source code to.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `open`, `f.write`, `super()._write_to_python`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 11)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter._write_to_python`, `krrood.ripple_down_rules.rdr.RippleDownRules._write_to_python`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2048 (GeneralRDR._write_to_python)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:260 (test_write_two_molecules_model_to_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:292 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:332 (TestRDR.test_write_mcrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:389 (TestRDR.test_write_grdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:426 (TestRDR.test_write_multi_line_scrdr_to_python_file)` (+6 more)

#### `SingleClassRDR.write_rules_as_source_code_to_file`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1392-L1432`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1392-L1432) (41 LOC)

```python
def write_rules_as_source_code_to_file(self, *, rule: SingleClassRule, filename: str, parent_indent: str='', defs_file: str | None=None, package_name: str | None=None)
```

**Explanation:** Recursively emits an `SingleClassRDR` subtree as nested Python `if`/`elif` source code into `filename` while appending helper functions into `defs_file`. Writes `rule`'s condition header, indents and emits its `refinement` subtree inside the `if` body, appends the rule's `return conclusion_<uid>(case)` call, and then emits its `alternative` sibling at the same indentation level.

**Contract (Docstring):** Write the rules as source code to a file.

**Parameters:**
- `rule`: `SingleClassRule` — The rule to write as source code.
- `filename`: `str` — The file to write the source code to.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.
- `defs_file`: `str | None` = `None` — The file to write the definitions to.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Implementation Details:**
- Recursive implementation.
- Key calls: `rule.write_condition_as_source_code`, `open`, `file.write`, `self.write_rules_as_source_code_to_file`, `rule.write_conclusion_as_source_code`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter.write_rules_as_source_code_to_file) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.write_rules_as_source_code_to_file`

#### `SingleClassRDR.conclusion_type_hint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1435-L1445`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1435-L1445) (11 LOC)

```python
@property
def conclusion_type_hint(self) -> str
```

**Explanation:** Computes and returns the `conclusion_type_hint` value via `', '.join, stringify_type_hint, set, list`.

**Returns:** `str` — The type hint of the conclusion of the rdr as a string.

**Implementation Details:**
- Key calls: `', '.join`, `stringify_type_hint`, `set`, `list`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter.conclusion_type_hint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.conclusion_type_hint`

#### `SingleClassRDR._get_types_to_import`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1447-L1454`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1447-L1454) (8 LOC)

```python
def _get_types_to_import(self) -> tuple[set[type], set[type]]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[set[type], set[type]]` — The types of the main and defs files of the RDR classifier that will be imported.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `main_types.add`, `def_types.add`, `type`, `super()._get_types_to_import`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter._get_types_to_import) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter._get_types_to_import`

#### `SingleClassRDR.conclusion_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1457-L1460`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1457-L1460) (4 LOC)

```python
@property
def conclusion_type(self) -> tuple[type]
```

**Explanation:** Computes and returns the `conclusion_type` value via `super, type`.

**Returns:** `tuple[type]` — The type of the conclusion of the RDR classifier.

**Implementation Details:**
- Key calls: `super`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 15, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.conclusion_type`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1438 (SingleClassRDR.conclusion_type_hint)`

#### `SingleClassRDR.start_rule_type`

- **Kind:** `staticmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1463-L1467`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1463-L1467) (5 LOC)

```python
@staticmethod
def start_rule_type() -> type[Rule]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[Rule]` — The type of the starting rule of the RDR classifier.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.start_rule_type`

### Class `MultiClassRDR`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1470-L1811`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1470-L1811) | **Bases:** `RDRWithCodeWriter` | **Class references:** 8 prod, 21 test

A multi class ripple down rules classifier, which can draw multiple conclusions for a case.
This is done by going through all rules and checking if they fire or not, and adding stopping rules if needed,
when wrong conclusions are made to stop these rules from firing again for similar cases.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `evaluated_rules` | `list[Rule] \| None` | `None` | The evaluated rules in the classifier for one case. |
| `conclusions` | `list[CaseAttribute] \| None` | `None` | The conclusions that the case belongs to. |
| `stop_rule_conditions` | `CallableExpression \| None` | `None` | The conditions of the stopping rule if needed. |
| `mutually_exclusive` | `bool` | `False` | The output of the classification of this rdr allows for more than one true value as conclusion. |

#### `MultiClassRDR.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1494-L1505`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1494-L1505) (12 LOC)

```python
def __init__(self, start_rule: MultiClassTopRule | None=None, mode: MCRDRMode=MCRDRMode.StopOnly, **kwargs)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `start_rule`: `MultiClassTopRule | None` = `None` — The starting rules for the classifier.
- `mode`: `MCRDRMode` = `MCRDRMode.StopOnly` — The mode of the classifier, either StopOnly or StopPlusRule, or StopPlusRuleCombined.
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.mode`
- Key calls: `super(MultiClassRDR, self).__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.__init__`

#### `MultiClassRDR.get_tree_builder_class`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1508-L1509`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1508-L1509) (2 LOC)

```python
@classmethod
def get_tree_builder_class(cls) -> type[TreeBuilder]
```

**Explanation (Inherited from `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.get_tree_builder_class`):** This should be either SingleClassTreeBuilder or MultiClassTreeBuilder.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `type[TreeBuilder]` — The class that builds the rule tree from the generated python file.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter.get_tree_builder_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.get_tree_builder_class`

#### `MultiClassRDR._classify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1511-L1553`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1511-L1553) (43 LOC)

```python
def _classify(self, *, case: Case | SQLTable, modify_case: bool=False, case_query: CaseQuery | None=None) -> set[Any]
```

**Explanation:** Iteratively walks the `MultiClassRDR` chain starting at `self.start_rule` on a copy of `case` (unless `modify_case=True`), collecting all non-stopped conclusions into a `set`. Whenever a rule fires with a non-empty novel conclusion, marks `contributed`/`last_conclusion`/`contributed_to_case_query`, appends via `self.add_conclusion`, and feeds the newly deduced values back into `case_cp` (via `update_case_in_case_query` or `update_case_with_conclusion_output`) so downstream rules can inspect earlier conclusions.

**Inherited Contract (`krrood.ripple_down_rules.rdr.RippleDownRules._classify`):** Classify a case.

**Parameters:**
- `case`: `Case | SQLTable` — The case to classify.
- `modify_case`: `bool` = `False` — Whether to modify the original case attributes with the conclusion or not.
- `case_query`: `CaseQuery | None` = `None` — The case query containing the case to classify and the target category to compare the case with.

**Returns:** `set[Any]` — The category that the case belongs to.

**Implementation Details:**
- Mutates state: `self.conclusions`
- Key calls: `make_set`, `evaluated_rule`, `evaluated_rule.conclusion`, `any`, `make_list`, `set`, `map`, `are_results_subclass_of_types`, `self.add_conclusion`, `update_case_in_case_query` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._classify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._classify`

#### `MultiClassRDR._fit_case`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1555-L1592`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1555-L1592) (38 LOC)

```python
def _fit_case(self, *, case_query: CaseQuery, expert: Expert | None=None, **kwargs) -> set[CaseAttribute | CallableExpression | None]
```

**Explanation:** Fits a `MultiClassRDR` to `case_query` by walking the rule chain and checking every firing rule against `target_value = make_set(case_query.target_value)`. When a firing rule emits conclusions not contained in `target_value`, invokes `stop_wrong_conclusion_else_add_it` to attach a stopping or filter rule; when traversal finishes without covering all targets in `self.conclusions`, adds a new top-level rule via `self.add_rule_for_case` and restarts traversal from `self.start_rule` to verify consistency.

**Contract (Docstring):** Classify a case, and ask the user for stopping rules or classifying rules if the classification is incorrect
 or missing by comparing the case with the target category if provided.

**Parameters:**
- `case_query`: `CaseQuery` — The query containing the case to classify and the target category to compare the case with.
- `expert`: `Expert | None` = `None` — The expert to ask for differentiating features as new rule conditions or for extra conclusions.
- `**kwargs`

**Returns:** `set[CaseAttribute | CallableExpression | None]` — The conclusions that the case belongs to.

**Implementation Details:**
- Mutates state: `self.conclusions`, `self.stop_rule_conditions`
- Key calls: `evaluated_rule`, `evaluated_rule.conclusion`, `make_set(rule_conclusion).issubset`, `make_set`, `self.stop_wrong_conclusion_else_add_it`, `self.add_conclusion`, `make_set(target_value).issubset`, `self.add_rule_for_case`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._fit_case) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._fit_case`

#### `MultiClassRDR.write_rules_as_source_code_to_file`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1594-L1641`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1594-L1641) (48 LOC)

```python
def write_rules_as_source_code_to_file(self, *, rule: MultiClassTopRule | MultiClassStopRule, filename: str, parent_indent: str='', defs_file: str | None=None, package_name: str | None=None)
```

**Explanation:** Recursively emits a `MultiClassRDR` chain into executable Python code inside `filename`, initializing `conclusions = set()` at `self.start_rule`. For each rule with conditions, writes its `if` header, recursively indents any `refinement` stopping/filter rules followed by an `else:` guard before emitting `rule.write_conclusion_as_source_code`, continues into `rule.alternative` siblings, and appends `return conclusions` after the final `MultiClassTopRule`.

**Inherited Contract (`krrood.ripple_down_rules.rdr.RDRWithCodeWriter.write_rules_as_source_code_to_file`):** Write the rules as source code to a file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `rule`: `MultiClassTopRule | MultiClassStopRule` — The rule to write as source code.
- `filename`: `str` — The file to write the source code to.
- `parent_indent`: `str` = `''` — The indentation of the parent rule.
- `defs_file`: `str | None` = `None` — The file to write the definitions to.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Implementation Details:**
- Recursive implementation.
- Key calls: `rule.write_condition_as_source_code`, `open`, `file.write`, `hasattr`, `self.write_rules_as_source_code_to_file`, `rule.write_conclusion_as_source_code`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter.write_rules_as_source_code_to_file) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.write_rules_as_source_code_to_file`

#### `MultiClassRDR.conclusion_type_hint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1644-L1655`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1644-L1655) (12 LOC)

```python
@property
def conclusion_type_hint(self) -> str
```

**Explanation:** Computes and returns the `conclusion_type_hint` value via `len, ', '.join, stringify_type_hint`.

**Returns:** `str` — The type hint of the conclusion of the rdr as a string.

**Implementation Details:**
- Key calls: `len`, `', '.join`, `stringify_type_hint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter.conclusion_type_hint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.conclusion_type_hint`

#### `MultiClassRDR._get_types_to_import`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1657-L1666`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1657-L1666) (10 LOC)

```python
def _get_types_to_import(self) -> tuple[set[type | Callable], set[type]]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[set[type | Callable], set[type]]` — The types of the main and defs files of the RDR classifier that will be imported.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `defs_types.update`, `main_types.update`, `super()._get_types_to_import`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RDRWithCodeWriter._get_types_to_import) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter._get_types_to_import`

#### `MultiClassRDR.update_start_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1668-L1679`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1668-L1679) (12 LOC)

```python
def update_start_rule(self, *, case_query: CaseQuery, expert: Expert)
```

**Explanation:** Update the starting rule of the classifier.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to update the starting rule with.
- `expert`: `Expert` — The expert to ask for differentiating features as new rule conditions.

**Implementation Details:**
- Mutates state: `self.start_rule`
- Key calls: `expert.ask_for_conditions`, `MultiClassTopRule.from_case_query`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules.update_start_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.update_start_rule`

#### `MultiClassRDR.last_top_rule`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1682-L1689`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1682-L1689) (8 LOC)

```python
@property
def last_top_rule(self) -> MultiClassTopRule | None
```

**Explanation:** Get the last top rule in the tree.

**Returns:** `MultiClassTopRule | None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiClassRDR.stop_wrong_conclusion_else_add_it`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1691-L1724`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1691-L1724) (34 LOC)

```python
def stop_wrong_conclusion_else_add_it(self, *, case_query: CaseQuery, expert: Expert, evaluated_rule: MultiClassTopRule)
```

**Explanation:** Determines how to correct a `MultiClassTopRule` that fired with an unwanted conclusion during `_fit_case`. Checks whether `rule_conclusion` conflicts with `case_query.target_value` via `is_value_conflicting` or shares `core_attribute_type` with the rule's conclusion type: attaches a `MultiClassFilterRule` if `target_value` is a subset of `rule_conclusion`, otherwise attaches a `MultiClassStopRule` (suppressing `add_conclusion`), and delegates refinement construction to `stop_or_filter_conclusion`.

**Contract (Docstring):** Stop a wrong conclusion by adding a stopping rule.

**Parameters:**
- `case_query`: `CaseQuery`
- `expert`: `Expert`
- `evaluated_rule`: `MultiClassTopRule`

**Implementation Details:**
- Key calls: `self.stop_or_filter_conclusion`, `self.add_conclusion`, `is_value_conflicting`, `make_set(case_query.target_value).issubset`, `make_set`, `make_set(case_query.core_attribute_type).issubset`, `evaluated_rule.conclusion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1576 (MultiClassRDR._fit_case)`

#### `MultiClassRDR.stop_or_filter_conclusion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1726-L1754`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1726-L1754) (29 LOC)

```python
def stop_or_filter_conclusion(self, *, case_query: CaseQuery, expert: Expert, evaluated_rule: MultiClassTopRule, refinement_type: type[MultiClassRefinementRule]=MultiClassStopRule)
```

**Explanation:** Prompts `expert.ask_for_conditions` against `evaluated_rule` and attaches a `MultiClassStopRule` or `MultiClassFilterRule` via `evaluated_rule.fit_rule`. When adding a `MultiClassStopRule`, obeys `self.mode`: in `MCRDRMode.StopPlusRule` caches `self.stop_rule_conditions` for reuse, and in `MCRDRMode.StopPlusRuleCombined` conjoins the stop conditions with `evaluated_rule.conditions` via `combine_with` and immediately appends a new top rule via `add_top_rule`.

**Contract (Docstring):** Stop a conclusion by adding a stopping rule.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to stop the conclusion for.
- `expert`: `Expert` — The expert to ask for differentiating features as new rule conditions.
- `evaluated_rule`: `MultiClassTopRule` — The evaluated rule to ask the expert about.
- `refinement_type`: `type[MultiClassRefinementRule]` = `MultiClassStopRule` — The refinement type to use.

**Implementation Details:**
- Mutates state: `self.stop_rule_conditions`
- Key calls: `conditions.combine_with`, `self.add_top_rule`, `evaluated_rule.fit_rule`, `expert.ask_for_conditions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1719 (MultiClassRDR.stop_wrong_conclusion_else_add_it)`

#### `MultiClassRDR.add_rule_for_case`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1756-L1769`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1756-L1769) (14 LOC)

```python
def add_rule_for_case(self, *, case_query: CaseQuery, expert: Expert)
```

**Explanation:** Add a rule for a case that has not been classified with any conclusion.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to add the rule for.
- `expert`: `Expert` — The expert to ask for differentiating features as new rule conditions.

**Implementation Details:**
- Mutates state: `self.stop_rule_conditions`
- Key calls: `self.add_top_rule`, `expert.ask_for_conditions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1588 (MultiClassRDR._fit_case)`

#### `MultiClassRDR.add_conclusion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1771-L1794`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1771-L1794) (24 LOC)

```python
def add_conclusion(self, *, rule_conclusion: list[Any]) -> None
```

**Explanation:** Add the conclusion of the evaluated rule to the list of conclusions.

**Parameters:**
- `rule_conclusion`: `list[Any]` — The conclusion of the evaluated rule, which can be a single conclusion or a set of conclusions.

**Returns:** `None`

**Implementation Details:**
- Key calls: `type`, `self.conclusions.extend`, `make_list`, `isinstance`, `copy`, `combined_conclusion.update`, `make_set`, `self.conclusions.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1540 (MultiClassRDR._classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1583 (MultiClassRDR._fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1716 (MultiClassRDR.stop_wrong_conclusion_else_add_it)`

#### `MultiClassRDR.add_top_rule`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1796-L1804`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1796-L1804) (9 LOC)

```python
def add_top_rule(self, *, case_query: CaseQuery)
```

**Explanation:** Add a top rule to the classifier, which is a rule that is always checked and is part of the start_rules list.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to add the top rule for.

**Implementation Details:**
- Key calls: `MultiClassTopRule.from_case_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1754 (MultiClassRDR.stop_or_filter_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1769 (MultiClassRDR.add_rule_for_case)`

#### `MultiClassRDR.start_rule_type`

- **Kind:** `staticmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1807-L1811`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1807-L1811) (5 LOC)

```python
@staticmethod
def start_rule_type() -> type[Rule]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[Rule]` — The type of the starting rule of the RDR classifier.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RDRWithCodeWriter.start_rule_type`

### Class `GeneralRDR`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1814-L2123`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1814-L2123) | **Bases:** `RippleDownRules` | **Class references:** 8 prod, 40 test

A general ripple down rules classifier, which can draw multiple conclusions for a case, but each conclusion is part
of a set of mutually exclusive conclusions. Whenever a conclusion is made, the classification restarts from the
starting rule, and all the rules that belong to the class of the made conclusion are not checked again. This
continues until no more rules can be fired. In addition, previous conclusions can be used as conditions or input to
the next classification/cycle.
Another possible mode is to have rules that are considered final, when fired, inference will not be restarted,
 and only a refinement can be made to the final rule, those can also be used in another SCRDR of their own that
 gets called when the final rule fires.

#### `GeneralRDR.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1826-L1844`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1826-L1844) (19 LOC)

```python
def __init__(self, category_rdr_map: dict[str, SingleClassRDR | MultiClassRDR] | None=None, **kwargs)
```

**Explanation:** where each category is a parent category that has a set of mutually exclusive (in case of SCRDR) child
categories, e.g. {'species': SCRDR, 'habitats': MCRDR}, where 'species' and 'habitats' are attribute names
for a case of type Animal, while SCRDR and MCRDR are SingleClass and MultiClass ripple down rules classifiers.
Species can have values like Mammal, Bird, Fish, etc. which are mutually exclusive, while Habitat can have
values like Land, Water, Air, etc., which are not mutually exclusive due to some animals living more than one
habitat.

**Parameters:**
- `category_rdr_map`: `dict[str, SingleClassRDR | MultiClassRDR] | None` = `None` — A map of case attribute names to ripple down rules classifiers,
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.all_figs`, `self.start_rules_dict`
- Key calls: `self.start_rules_dict.values`, `super(GeneralRDR, self).__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.__init__`

#### `GeneralRDR.from_python`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1847-L1870`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1847-L1870) (24 LOC)

```python
@classmethod
def from_python(cls, *, model_path: str, python_file_path: str | None=None, parent_package_name: str | None=None) -> Self
```

**Explanation:** Create an instance of the class from a python file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_path`: `str` — The directory where the generated python file is located.
- `python_file_path`: `str | None` = `None` — The path to the python file, if not provided, it will be generated from the model_dir.
- `parent_package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Returns:** `Self` — An instance of the class.

**Implementation Details:**
- Key calls: `grdr.update_from_python`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.from_python`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2024 (GeneralRDR.update_from_python)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:190 (TestRDR.test_load_grdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr_world/test_rdr_model_loading.py:21 (test_load_chains_the_error_that_prevented_it)`

#### `GeneralRDR.get_rdr_type_from_acronym`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1873-L1888`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1873-L1888) (16 LOC)

```python
@classmethod
def get_rdr_type_from_acronym(cls, *, acronym: str) -> type[SingleClassRDR | MultiClassRDR]
```

**Explanation:** Get the type of the ripple down rules classifier from the acronym.

**Parameters:**
- `acronym`: `str` — The acronym of the ripple down rules classifier.

**Returns:** `type[SingleClassRDR | MultiClassRDR]` — The type of the ripple down rules classifier.

**Implementation Details:**
- Key calls: `ValueError`, `acronym.lower`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2020 (GeneralRDR.update_from_python)`

#### `GeneralRDR.add_rdr`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1890-L1903`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1890-L1903) (14 LOC)

```python
def add_rdr(self, *, rdr: SingleClassRDR | MultiClassRDR, case_query: CaseQuery | None=None)
```

**Explanation:** Add a ripple down rules classifier to the map of classifiers.

**Parameters:**
- `rdr`: `SingleClassRDR | MultiClassRDR` — The ripple down rules classifier to add.
- `case_query`: `CaseQuery | None` = `None` — The case query to add the classifier for.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1976 (GeneralRDR.update_start_rule)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:171 (get_fit_grdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr_alchemy.py:192 (TestAlchemyRDR.test_fit_grdr)`

#### `GeneralRDR.start_rule`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1906-L1907`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1906-L1907) (2 LOC)

```python
@property
def start_rule(self) -> SingleClassRule | MultiClassTopRule | None
```

**Explanation:** Property returning the first child classifier's `start_rule` (`self.start_rules[0]`) when `self.start_rules_dict` is non-empty, or `None` if no attribute classifiers have been registered yet.

**Returns:** `SingleClassRule | MultiClassTopRule | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 40, tests: 5)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2078 (GeneralRDR._default_generated_python_file_name)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:108 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:107 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:149 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:273 (TestRDR.test_fit_scrdr_with_no_targets)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:359 (TestRDR.test_fit_grdr_with_no_targets)`

#### `GeneralRDR.start_rule[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1910-L1912`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1910-L1912) (3 LOC)

```python
@start_rule.setter
def start_rule(self, value: SingleClassRDR | MultiClassRDR)
```

**Explanation:** Property setter that registers a non-null `SingleClassRDR` or `MultiClassRDR` sub-classifier into `self.start_rules_dict` keyed by `value.attribute_name`.

**Parameters:**
- `value`: `SingleClassRDR | MultiClassRDR`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 40, tests: 5)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2078 (GeneralRDR._default_generated_python_file_name)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:108 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:107 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:149 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:273 (TestRDR.test_fit_scrdr_with_no_targets)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:359 (TestRDR.test_fit_grdr_with_no_targets)`

#### `GeneralRDR.start_rules`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1915-L1916`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1915-L1916) (2 LOC)

```python
@property
def start_rules(self) -> list[SingleClassRule | MultiClassTopRule]
```

**Explanation:** Property collecting the root `SingleClassRule` or `MultiClassTopRule` from every attribute-specific sub-classifier stored in `self.start_rules_dict.values()`.

**Returns:** `list[SingleClassRule | MultiClassTopRule]`

**Implementation Details:**
- Key calls: `self.start_rules_dict.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1907 (GeneralRDR.start_rule)`

#### `GeneralRDR._classify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1918-L1939`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1918-L1939) (22 LOC)

```python
def _classify(self, *, case: Any, modify_case: bool=False, case_query: CaseQuery | None=None) -> dict[str, Any] | None
```

**Explanation:** Classify a case by going through all RDRs and adding the categories that are classified, and then restarting
the classification until no more categories can be added.

**Parameters:**
- `case`: `Any` — The case to classify.
- `modify_case`: `bool` = `False` — Whether to modify the original case or create a copy and modify it.
- `case_query`: `CaseQuery | None` = `None` — The case query containing the case and the target category to compare the case with.

**Returns:** `dict[str, Any] | None` — The categories that the case belongs to.

**Implementation Details:**
- Key calls: `general_rdr_classify`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._classify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._classify`

#### `GeneralRDR._fit_case`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1941-L1965`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1941-L1965) (25 LOC)

```python
def _fit_case(self, *, case_query: CaseQuery, expert: Expert | None=None, **kwargs) -> dict[str, Any]
```

**Explanation:** Fits the appropriate attribute-specific `SingleClassRDR` or `MultiClassRDR` inside `self.start_rules_dict` for `case_query`. First copies `case_query` and runs `self.classify(case=case_query_cp.case, modify_case=True)` so existing conclusions from other attributes are visible on the case, refreshes `case_query_cp.update_target_value()`, calls `fit_case` on `self.start_rules_dict[case_query_cp.attribute_name]`, and returns the updated `self.classify(case=case_query.case)`.

**Contract (Docstring):** Fit the GRDR on a case, if the target is a new type of category, a new RDR is created for it,
else the existing RDR of that type will be fitted on the case, and then classification is done and all
concluded categories are returned. If the category is mutually exclusive, an SCRDR is created, else an MCRDR.
In case of SCRDR, multiple conclusions of the same type replace each other, in case of MCRDR, they are added if
they are accepted by the expert, and the attribute of that category is represented in the case as a set of
values.

with.

**Parameters:**
- `case_query`: `CaseQuery` — The query containing the case to classify and the target category to compare the case
- `expert`: `Expert | None` = `None` — The expert to ask for differentiating features as new rule conditions.
- `**kwargs`

**Returns:** `dict[str, Any]` — The categories that the case belongs to.

**Implementation Details:**
- Key calls: `self.classify`, `self.start_rules_dict[case_query_cp.attribute_name].fit_case`, `case_query_cp.update_target_value`, `copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._fit_case) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._fit_case`

#### `GeneralRDR.update_start_rule`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1967-L1976`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1967-L1976) (10 LOC)

```python
def update_start_rule(self, *, case_query: CaseQuery, expert: Expert)
```

**Explanation:** Update the starting rule of the classifier.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to update the starting rule with.
- `expert`: `Expert` — The expert to ask for differentiating features as new rule conditions.

**Implementation Details:**
- Key calls: `self.initialize_new_rdr_for_attribute`, `self.add_rdr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules.update_start_rule) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.update_start_rule`

#### `GeneralRDR.initialize_new_rdr_for_attribute`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1979-L1987`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1979-L1987) (9 LOC)

```python
@staticmethod
def initialize_new_rdr_for_attribute(*, case_query: CaseQuery)
```

**Explanation:** Initialize the appropriate RDR type for the target.

**Parameters:**
- `case_query`: `CaseQuery`

**Returns:** Returns `SingleClassRDR(default_conclusion=case_query.default_value) if case_query.mutually_exclusive else MultiClassRDR()`.

**Implementation Details:**
- Key calls: `SingleClassRDR`, `MultiClassRDR`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1975 (GeneralRDR.update_start_rule)`

#### `GeneralRDR.update_from_python`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1989-L2036`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L1989-L2036) (48 LOC)

```python
def update_from_python(self, *, model_dir: str, parent_package_name: str | None=None, python_file_path: str | None=None, update_rule_tree: bool=False) -> None
```

**Explanation:** Reloads a `GeneralRDR` from its generated Python package in `model_dir`. When `update_rule_tree=True`, imports the umbrella `*_rdr.py` module, iterates over its `classifiers_dict`, infers each child's class (`SCRDR`/`MCRDR`) from the module suffix via `get_rdr_type_from_acronym`, reconstructs every child classifier via `rdr_type.from_python`, and updates metadata; otherwise delegates `update_from_python` to each existing child RDR in `self.start_rules_dict`.

**Contract (Docstring):** Update the rules from the generated python file, that might have been modified by the user.

is required in case of relative imports in the generated python file.

**Parameters:**
- `model_dir`: `str` — The directory where the model is stored.
- `parent_package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this
- `python_file_path`: `str | None` = `None` — The path to the python file, if not provided, it will be generated from the model_dir.
- `update_rule_tree`: `bool` = `False` — Whether to update the rule tree from the python file or not.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.start_rules_dict`
- Key calls: `self.get_generated_python_file_path`, `get_and_import_python_module`, `classifiers_dict.items`, `rdr_module.__name__.split`, `self.get_rdr_type_from_acronym`, `main_python_file_path.replace`, `rdr_type.from_python`, `self.update_rdr_metadata_from_python`, `self.start_rules_dict.values`, `rdr.update_from_python`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules.update_from_python`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:323 (RippleDownRules.from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1864 (GeneralRDR.from_python)`

#### `GeneralRDR._write_to_python`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L2038-L2071`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L2038-L2071) (34 LOC)

```python
def _write_to_python(self, *, model_dir: str, package_name: str | None=None) -> None
```

**Explanation:** Writes a `GeneralRDR` as a multi-file Python package under `model_dir`. First emits every sub-classifier's Python and `_defs.py` files via `rdr._write_to_python`, then writes the umbrella `{self.generated_python_file_name}.py` containing imports from `_get_imports`, metadata, a populated `classifiers_dict`, and a `classify(case, **kwargs)` function that wraps `case` via `create_case` and delegates to `general_rdr_classify`.

**Contract (Docstring):** Write the tree of rules as source code to a file.

**Parameters:**
- `model_dir`: `str` — The directory where the model is stored.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function.

**Returns:** `None`

**Implementation Details:**
- Key calls: `open`, `f.write`, `self._get_imports`, `self.write_rdr_metadata_to_pyton_file`, `self.start_rules_dict.items`, `self.rdr_key_to_function_name`, `self.start_rules_dict.values`, `rdr._write_to_python`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._write_to_python) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._write_to_python`
- Test references: `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:260 (test_write_two_molecules_model_to_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:292 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:332 (TestRDR.test_write_mcrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:389 (TestRDR.test_write_grdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:426 (TestRDR.test_write_multi_line_scrdr_to_python_file)` (+6 more)

#### `GeneralRDR._default_generated_python_file_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L2074-L2080`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L2074-L2080) (7 LOC)

```python
@property
def _default_generated_python_file_name(self) -> str | None
```

**Explanation:** Computes and returns the `_default_generated_python_file_name` value via `f'{str_to_snake_case(self.case_name)}_rdr'.lower, str_to_snake_case`.

**Returns:** `str | None` — The default generated python file name.

**Implementation Details:**
- Key calls: `f'{str_to_snake_case(self.case_name)}_rdr'.lower`, `str_to_snake_case`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ripple_down_rules.rdr.RippleDownRules._default_generated_python_file_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ripple_down_rules.rdr.RippleDownRules._default_generated_python_file_name`

#### `GeneralRDR.conclusion_type_hint`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L2083-L2084`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L2083-L2084) (2 LOC)

```python
@property
def conclusion_type_hint(self) -> str
```

**Explanation:** Property returning the fixed return type annotation string `'Dict[str, Any]'` emitted in the generated `GeneralRDR` `classify(...)` function signature.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2049 (GeneralRDR._write_to_python)`

#### `GeneralRDR._get_imports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L2086-L2113`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L2086-L2113) (28 LOC)

```python
def _get_imports(self, *, file_path: str | None=None, package_name: str | None=None) -> str
```

**Explanation:** Assembles the complete import header string for a generated `GeneralRDR` module. Collects standard imports (`Dict`, `Any`, `general_rdr_classify`, `Case`, `create_case`, `self.case_type`) through `get_imports_from_types` (honoring relative `package_name` paths) and appends `from . import <child_module> as <alias>` lines for every sub-classifier in `self.start_rules_dict`.

**Contract (Docstring):** Get the imports needed for the generated python file.

is required in case of relative imports in the generated python file.

**Parameters:**
- `file_path`: `str | None` = `None` — The path to the file where the imports will be written, if None, the imports will be absolute.
- `package_name`: `str | None` = `None` — The name of the package that contains the RDR classifier function, this

**Returns:** `str` — The imports needed for the generated python file.

**Implementation Details:**
- Key calls: `'\n'.join`, `self.start_rules_dict.items`, `imports.append`, `self.rdr_key_to_function_name`, `get_imports_from_types`, `all_types.update`, `all_types.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2053 (GeneralRDR._write_to_python)`

#### `GeneralRDR.rdr_key_to_function_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L2116-L2123`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py#L2116-L2123) (8 LOC)

```python
@staticmethod
def rdr_key_to_function_name(*, rdr_key: str) -> str
```

**Explanation:** Convert the RDR key to a function name.

**Parameters:**
- `rdr_key`: `str` — The RDR key to convert.

**Returns:** `str` — The function name.

**Implementation Details:**
- Key calls: `rdr_key.replace('.', '_').lower`, `rdr_key.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2060 (GeneralRDR._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2111 (GeneralRDR._get_imports)`
