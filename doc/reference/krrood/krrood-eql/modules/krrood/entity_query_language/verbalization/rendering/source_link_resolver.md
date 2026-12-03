[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.source_link_resolver`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py) (163 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (1 active, 3 test-only, 0 unreferenced)

## Overview

Defines the `SourceLinkResolver` protocol and `AutoAPIResolver` (`resolve`, `for_in_site_docs`, `for_package`) turning `SourceReference` links into clickable Sphinx AutoAPI HTML URLs for both published documentation sites and local JetBrains IDE HTTP previews.

## Contents

- **Classes:** [`SourceLinkResolver`](#class-sourcelinkresolver) (1 methods), [`AutoAPIResolver`](#class-autoapiresolver) (3 methods)

## Classes

### Class `SourceLinkResolver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L17-L30`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py#L17-L30) | **Bases:** `Protocol` | **Class references:** 5 prod, 0 test

Protocol: maps a source reference to a URL string, or `None` when the class or
attribute cannot be located.

#### `SourceLinkResolver.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L23-L30`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py#L23-L30) (8 LOC)

```python
def resolve(self, *, reference: SourceReference) -> str | None
```

**Explanation:** Resolve *reference* to a URL string.

**Parameters:**
- `reference`: `SourceReference` — Source reference to resolve.

**Returns:** `str | None` — URL string, or `None` when the reference cannot be resolved.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:73 (FragmentRenderer._render_role)`

### Class `AutoAPIResolver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L34-L163`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py#L34-L163) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 22 test

Resolves source references to Sphinx AutoAPI documentation pages.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_url` | `str` | *(required)* | Root URL of the generated docs site, e.g. `"https://myproject.readthedocs.io/en/latest"` or `"http://localhost:63342/project/doc/_build/html"`. |
| `html_root` | `Path \| None` | `None` | Optional local path to the Sphinx HTML output directory.  When set, resolution verifies that the AutoAPI page exists on disk and logs a warning if it does not. |

#### `AutoAPIResolver.resolve`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L51-L86`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py#L51-L86) (36 LOC)

```python
def resolve(self, *, reference: SourceReference) -> str | None
```

**Explanation:** Resolves a `SourceReference` to its Sphinx AutoAPI documentation URL (`{base_url}/autoapi/{module/path}/index.html#{module.QualName[.attribute]}`). Returns `None` if `reference.owner_type` is not a `type`, and when `self.html_root` is configured, verifies that the target HTML page exists on disk and logs a rebuild warning if missing.

**Contract (Docstring):** Resolve *reference* to a Sphinx AutoAPI page URL.

Constructs the URL as::

    {base_url}/autoapi/{module/path}/index.html#{module.QualName[.attribute]}

When `html_root` is set and the page does not exist on disk, logs a warning suggesting
the docs be rebuilt.

**Parameters:**
- `reference`: `SourceReference` — Source reference to resolve.

**Returns:** `str | None` — AutoAPI page URL, or `None` when *reference.owner_type* has no `__module__`.

**Implementation Details:**
- Key calls: `page.exists`, `_log.warning`, `self.base_url.rstrip`, `module.replace`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (12 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_example_domain.py:101 (test_resolver_builds_real_autoapi_url_for_class)`, `test/krrood_test/test_eql/test_verbalization/test_example_domain.py:119 (test_resolver_builds_real_autoapi_url_for_fields)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:130 (test_autoapi_resolver_class_url_structure)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:138 (test_autoapi_resolver_class_anchor_contains_qualname)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:146 (test_autoapi_resolver_attribute_anchor_contains_attr)` (+7 more)

#### `AutoAPIResolver.for_in_site_docs`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L89-L107`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py#L89-L107) (19 LOC)

```python
@classmethod
def for_in_site_docs(cls, *, levels_up: int=2) -> AutoAPIResolver
```

**Explanation:** Build a resolver for links rendered *inside* the documentation site itself.

The verbalization output is embedded in a docs page (e.g. `eql/user/verbalization.html`),
and the AutoAPI tree is a sibling at the site root (`autoapi/…`). Emitting links relative
to the current page therefore resolves them correctly in *any* build or host — a standalone
`_build/html`, a Pages preview, or the published aggregate — without baking in an absolute
URL. Prefer this over `for_package` (which targets a specific local IDE server) for
links that ship in the built docs.

>>> AutoAPIResolver.for_in_site_docs().base_url
'../..'

**Parameters:**
- `levels_up`: `int` = `2` — The current page's directory depth below the site root, i.e. how many `..` segments reach the root. The verbalization pages live at `eql/<section>/` → 2.

**Returns:** `AutoAPIResolver` — A resolver whose links are relative to a page *levels_up* directories deep.

**Implementation Details:**
- Key calls: `cls`, `'/'.join`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:305 (test_in_site_docs_links_resolve_within_built_site)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:324 (test_for_in_site_docs_base_url)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:325 (test_for_in_site_docs_base_url)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:326 (test_for_in_site_docs_base_url)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:330 (test_for_in_site_docs_emits_relative_url)`

#### `AutoAPIResolver.for_package`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L110-L163`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py#L110-L163) (54 LOC)

```python
@classmethod
def for_package(cls, *, package_name: str, port: int=63342) -> AutoAPIResolver
```

**Explanation:** Convenience classmethod building an `AutoAPIResolver` targeting a local JetBrains IDE HTTP preview server (`http://localhost:{port}/{git_root.name}/{rel_html}`) for an installed `package_name`. Imports the package, locates its enclosing `pyproject.toml`, validates that `doc/_build/html` exists (raising `FileNotFoundError` with `sphinx-build` instructions otherwise), and finds the enclosing `.git` root to construct the relative path.

**Contract (Docstring):** Build a resolver for *package_name*'s locally built Sphinx docs, with the base
URL targeting the JetBrains IDE built-in HTTP server.

> **Note:**
    This targets a live `localhost` IDE server, so it is for the local
    preview-while-editing workflow only. For links that ship inside the built docs, use
    `for_in_site_docs` instead (relative links that resolve on any host).

**Parameters:**
- `package_name`: `str` — The installed package whose docs to resolve against.
- `port`: `int` = `63342` — Port of the JetBrains IDE built-in HTTP server.

**Returns:** `AutoAPIResolver` — A resolver pointing at the package's local Sphinx HTML output.

**Implementation Details:**
- Key calls: `cls`, `html_root.relative_to`, `(parent / '.git').exists`, `html_root.exists`, `FileNotFoundError`, `(parent / 'pyproject.toml').exists`, `Path(inspect.getfile(pkg)).resolve`, `Path`, `inspect.getfile`, `importlib.import_module` (+1 more)
- Raises: `FileNotFoundError` (if `doc/_build/html` does not exist — build the docs first with `sphinx-build doc doc/_build/html`.); `ImportError` (if *package_name* cannot be imported.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:361 (test_for_package_builds_localhost_resolver)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:370 (test_autoapi_resolver_for_package_unknown_package_raises)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:392 (test_autoapi_resolver_for_package_missing_docs_raises)`
