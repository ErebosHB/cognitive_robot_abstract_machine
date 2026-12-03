[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.pipeline`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py) (308 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 3 top-level functions, 11 total functions/methods (8 active, 3 test-only, 0 unreferenced)

## Overview

Provides the primary user-facing verbalization facade (`VerbalizationPipeline` with `.plain()`, `.ansi()`, `.html()` presets, `verbalize`, `verbalize_fragment`, `display`, `display_fragment`), `directive_for_backend`, and the top-level convenience function `verbalize_expression`.

## Contents

- **Top-Level Functions:** [`directive_for_backend`](#directive_for_backend), [`_is_ipython`](#_is_ipython), [`verbalize_expression`](#verbalize_expression)
- **Classes:** [`VerbalizationPipeline`](#class-verbalizationpipeline) (8 methods)

## Top-Level Functions

### `directive_for_backend`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L41-L52`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L41-L52) (12 LOC)

```python
def directive_for_backend(backend: QueryBackend | None) -> Directive | None
```

**Explanation:** Resolve the opening directive implied by an evaluating backend.

Each backend declares its own `…backends.QueryBackend.opening_directive`, so this stays
decoupled from the concrete backend types (no import of the backends module, no `isinstance`).

**Parameters:**
- `backend`: `QueryBackend | None` — The backend the expression would be evaluated with, or `None`.

**Returns:** `Directive | None` — `GENERATE` for a generative backend, `FIND` for a selective one, or `None` when no backend is given (keep the query-type default).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:151 (VerbalizationPipeline.verbalize)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_backend_performative.py:89 (test_directive_for_backend_maps_backend_kind_to_verb)`, `test/krrood_test/test_eql/test_verbalization/test_backend_performative.py:90 (test_directive_for_backend_maps_backend_kind_to_verb)`, `test/krrood_test/test_eql/test_verbalization/test_backend_performative.py:91 (test_directive_for_backend_maps_backend_kind_to_verb)`

### `_is_ipython`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L89-L96`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L89-L96) (8 LOC)

```python
def _is_ipython() -> bool
```

**Explanation:** Return `True` when running inside an IPython / Jupyter session.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `get_ipython`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:197 (VerbalizationPipeline.display_fragment)`

### `verbalize_expression`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L288-L308`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L288-L308) (21 LOC)

```python
def verbalize_expression(expression: SymbolicExpression, backend: QueryBackend | None=None) -> str
```

**Explanation:** Verbalize any EQL expression into a plain-text English phrase.

>>> verbalize_expression(a(entity(variable(Robot, []))))
'Find a Robot'
>>> robot = variable(Robot, [])
>>> verbalize_expression(a(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `expression`: `SymbolicExpression` — Any EQL expression or query.
- `backend`: `QueryBackend | None` = `None` — The backend the expression would be evaluated with. When given it decides the opening verb (generative → *"Generate"*, selective → *"Find"*); when omitted the verb is derived from the query type as before.

**Returns:** `str` — Plain-text natural-language string.

**Implementation Details:**
- Key calls: `VerbalizationPipeline.plain().verbalize`, `VerbalizationPipeline.plain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 343)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:61 (first_order_form)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:152 (VerbalizationResultsOfPackage.rendered_result)`
- Test references: `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:526 (test_a_causal_query_verbalizes_the_causes_effect_clause_in_context)`, `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:537 (test_causes_effect_verbalizes_correctly_alongside_an_unrelated_where_condition)`, `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:551 (test_causes_effect_verbalizes_a_boolean_effect_naturally)`, `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:561 (test_causes_effect_verbalization_names_every_cause_candidate)`, `test/krrood_test/test_eql/test_probabilistic_queries/test_bug_fixes.py:104 (test_probability_of_bool_condition_verbalizes_but_does_not_evaluate)` (+338 more)

## Classes

### Class `VerbalizationPipeline`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L100-L285`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L100-L285) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 41 test

Pairs a fragment builder with a renderer to produce a finished string in one output mode:

* plain — prose, no colour;
* ANSI — true-colour terminal output;
* HTML — coloured `<span>` markup for Jupyter.

Each mode accepts an optional source-link resolver for hyperlinks, and an optional shared
context so repeated mentions corefer across calls.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `renderer` | `FragmentRenderer` | `field(default_factory=ParagraphRenderer)` | Renderer that converts the fragment tree to a string. |
| `_verbalizer` | `EQLVerbalizer` | `field(default_factory=EQLVerbalizer, init=False)` | The verbalizer that builds fragment trees from EQL expressions. |

#### `VerbalizationPipeline.verbalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L118-L153`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L118-L153) (36 LOC)

```python
def verbalize(self, *, expression: SymbolicExpression, services: MicroplanningServices | None=None, backend: QueryBackend | None=None) -> str
```

**Explanation:** End-to-end entry point turning any EQL `expression` into a formatted string (plain text, ANSI, or HTML depending on `self.renderer`). Resolves the underlying expression via `expression._get_expression_()` and builds it if it is a `Query`, constructs the fragment tree via `self._verbalizer.build(...)` (deriving the opening directive `'Generate'`/`'Find'` from `backend` when supplied), and renders it with `self.verbalize_fragment`.

**Contract (Docstring):** Verbalize *expression* to a string using this pipeline's renderer.

It runs the full path — build the fragment tree, then render it — whereas
`verbalize_fragment` renders an already-built fragment.

>>> VerbalizationPipeline.plain().verbalize(expression=a(entity(variable(Robot, []))))
'Find a Robot'

**Parameters:**
- `expression`: `SymbolicExpression` — Any EQL expression or query.
- `services`: `MicroplanningServices | None` = `None` — Shared verbalization state; created automatically when omitted.  Pass the same services across calls so repeated mentions corefer (a Robot … the Robot).
- `backend`: `QueryBackend | None` = `None` — The backend the expression would be evaluated with. When given it decides the opening verb (generative → *"Generate"*, selective → *"Find"*); when omitted the verb is derived from the query type as before.

**Returns:** `str` — Formatted natural-language string (plain, ANSI, or HTML, per the renderer).

**Implementation Details:**
- Key calls: `self.verbalize_fragment`, `self._verbalizer.build`, `directive_for_backend`, `isinstance`, `target.build`, `expression._get_expression_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 29)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:306 (verbalize_expression)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_limit_verbalization.py:191 (test_ranking_hierarchical_rendering)`, `test/krrood_test/test_eql/test_verbalization/test_match_verbalization.py:61 (_hierarchical)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:306 (test_in_site_docs_links_resolve_within_built_site)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:538 (test_pipeline_html_with_resolver_links_variable_name)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:547 (test_pipeline_html_without_resolver_no_anchor_tags)` (+24 more)

#### `VerbalizationPipeline._is_html_renderer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L155-L157`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L155-L157) (3 LOC)

```python
def _is_html_renderer(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — `True` when this pipeline's renderer emits HTML.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:177 (VerbalizationPipeline.verbalize_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:202 (VerbalizationPipeline.display_fragment)`

#### `VerbalizationPipeline.verbalize_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L159-L179`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L159-L179) (21 LOC)

```python
def verbalize_fragment(self, *, fragment: VerbalizationFragment) -> str
```

**Explanation:** Render a pre-built fragment using this pipeline's renderer.

HTML output is wrapped in a dark container suitable for inline display.

Its contribution is the render half only: given a tree already built by
`EQLVerbalizer`, it applies this pipeline's renderer (and HTML wrapping) without
re-building — the step `verbalize` calls after building.

>>> tree = EQLVerbalizer().build(expression=a(entity(variable(Robot, []))))
>>> VerbalizationPipeline.plain().verbalize_fragment(fragment=tree)
'Find a Robot'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree to render.

**Returns:** `str` — Formatted string.

**Implementation Details:**
- Key calls: `self._is_html_renderer`, `_HTML_CELL_WRAPPER.render`, `self.renderer.render`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:153 (VerbalizationPipeline.verbalize)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:750 (test_pipeline_html_hierarchical_has_br_between_items_on_rule)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:758 (test_pipeline_ansi_hierarchical_has_newlines_on_rule)`

#### `VerbalizationPipeline.display`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L181-L188`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L181-L188) (8 LOC)

```python
def display(self, *, expression: SymbolicExpression) -> None
```

**Explanation:** Render *expression* and display it in the current environment — inline in
Jupyter / IPython, or in the default browser elsewhere.

**Parameters:**
- `expression`: `SymbolicExpression` — Any EQL expression or query.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.display_fragment`, `self._verbalizer.build`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:676 (test_display_opens_browser_outside_jupyter)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:700 (test_display_writes_full_html_page_to_temp_file)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:731 (test_display_in_jupyter_calls_ipython_display)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:773 (test_display_html_page_has_dark_background_style)`

#### `VerbalizationPipeline.display_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L190-L216`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L190-L216) (27 LOC)

```python
def display_fragment(self, *, fragment: VerbalizationFragment) -> None
```

**Explanation:** Renders a pre-built `VerbalizationFragment` and displays it interactively in the current environment. Inside IPython/Jupyter (`_is_ipython()`), wraps HTML renderer output with `_HTML_CELL_WRAPPER` and calls `IPython.display.display(HTML(...))`; outside notebooks, writes a standalone HTML page rendered with `_HTML_PAGE_TEMPLATE` to a temporary `.html` file and opens it via `webbrowser.open`.

**Contract (Docstring):** Display a pre-built fragment, with the same environment routing as `display`.

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree to display.

**Returns:** `None`

**Implementation Details:**
- Key calls: `webbrowser.open`, `html_path.as_uri`, `tempfile.NamedTemporaryFile`, `html_file.write`, `Path`, `_HTML_PAGE_TEMPLATE.render`, `_is_ipython`, `self._is_html_renderer`, `_HTML_CELL_WRAPPER.render`, `_ipython_display` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:188 (VerbalizationPipeline.display)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:752 (test_display_fragment_works_like_display)`

#### `VerbalizationPipeline.plain`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L221-L227`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L221-L227) (7 LOC)

```python
@classmethod
def plain(cls) -> VerbalizationPipeline
```

**Explanation:** Create a plain-text, paragraph-prose pipeline with no colour markup.

**Returns:** `VerbalizationPipeline` — A plain-text pipeline.

**Implementation Details:**
- Key calls: `cls`, `ParagraphRenderer`, `PlainFormatter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:306 (verbalize_expression)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:190 (test_verbalize_variable_coreference)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2787 (test_verbalize_expression_no_renderer_backward_compatible)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2797 (test_verbalize_expression_explicit_plain_paragraph)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:721 (test_pipeline_plain_matches_verbalize_expression)`

#### `VerbalizationPipeline.ansi`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L230-L260`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L230-L260) (31 LOC)

```python
@classmethod
def ansi(cls, *, hierarchical: bool=False, link_resolver: SourceLinkResolver | None=None) -> VerbalizationPipeline
```

**Explanation:** Classmethod factory building an ANSI 24-bit color `VerbalizationPipeline` backed by `ANSIFormatter` and either `HierarchicalRenderer` or `ParagraphRenderer`. If `link_resolver` is supplied on a terminal failing `detect_osc8_support()`, logs a warning and disables OSC 8 hyperlinks cleanly.

**Contract (Docstring):** Create an ANSI true-colour (24-bit) pipeline for terminal display.

When *link_resolver* is given and the terminal supports OSC 8 hyperlinks, class and
attribute names become clickable; on unsupported terminals the resolver is disabled
with a warning.

**Parameters:**
- `hierarchical`: `bool` = `False` — When `True`, render indented bullets instead of paragraph prose.
- `link_resolver`: `SourceLinkResolver | None` = `None` — Optional resolver mapping source references to URLs.

**Returns:** `VerbalizationPipeline` — An ANSI-coloured pipeline.

**Implementation Details:**
- Key calls: `cls`, `HierarchicalRenderer`, `ParagraphRenderer`, `detect_osc8_support`, `logger.warning`, `ANSIFormatter`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:589 (test_pipeline_ansi_with_resolver_and_osc8_emits_escape)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:604 (test_pipeline_ansi_with_resolver_no_osc8_logs_warning_and_no_osc8)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:728 (test_pipeline_ansi_contains_escape_codes)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:758 (test_pipeline_ansi_hierarchical_has_newlines_on_rule)`

#### `VerbalizationPipeline.html`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L263-L285`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py#L263-L285) (23 LOC)

```python
@classmethod
def html(cls, *, hierarchical: bool=False, link_resolver: SourceLinkResolver | None=None) -> VerbalizationPipeline
```

**Explanation:** Create an HTML `<span>` colour pipeline for Jupyter / inline-HTML rendering.

When *link_resolver* is given, class and attribute names are wrapped in anchors
pointing to documentation pages.

**Parameters:**
- `hierarchical`: `bool` = `False` — When `True`, render indented bullets instead of paragraph prose.
- `link_resolver`: `SourceLinkResolver | None` = `None` — Optional resolver mapping source references to URLs.

**Returns:** `VerbalizationPipeline` — An HTML-coloured pipeline.

**Implementation Details:**
- Key calls: `cls`, `HierarchicalRenderer`, `ParagraphRenderer`, `HTMLFormatter`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (15 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 15)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:306 (test_in_site_docs_links_resolve_within_built_site)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:538 (test_pipeline_html_with_resolver_links_variable_name)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:547 (test_pipeline_html_without_resolver_no_anchor_tags)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:559 (test_type_valued_literal_is_hyperlinked)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:577 (test_each_type_in_a_tuple_literal_is_hyperlinked)` (+10 more)
