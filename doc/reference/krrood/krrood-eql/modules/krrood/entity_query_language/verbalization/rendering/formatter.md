[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.formatter`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py) (246 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 6 classes, 1 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Implements output-target text formatters (`Formatter`, `PlainFormatter`, `ANSIFormatter` with 24-bit RGB and OSC 8 hyperlinks, `HTMLFormatter` with styled spans, hyperlinks, and docstring tooltips), `BulletStyle`, `IndentSize`, and `detect_osc8_support`.

## Contents

- **Top-Level Functions:** [`detect_osc8_support`](#detect_osc8_support)
- **Classes:** [`BulletStyle`](#class-bulletstyle) (0 methods), [`IndentSize`](#class-indentsize) (0 methods), [`Formatter`](#class-formatter) (4 methods), [`PlainFormatter`](#class-plainformatter) (3 methods), [`ANSIFormatter`](#class-ansiformatter) (5 methods), [`HTMLFormatter`](#class-htmlformatter) (4 methods)

## Top-Level Functions

### `detect_osc8_support`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L75-L84`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L75-L84) (10 LOC)

```python
def detect_osc8_support() -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — `True` when the current terminal is known to support OSC 8 hyperlinks.

**Implementation Details:**
- Key calls: `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:248 (VerbalizationPipeline.ansi)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:184 (ANSIFormatter)`

## Classes

### Class `BulletStyle`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L33-L51`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L33-L51) | **Bases:** `StrEnum` | **Class references:** 2 prod, 9 test

Bullet character used for hierarchical list items.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IndentSize`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L54-L72`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L54-L72) | **Bases:** `StrEnum` | **Class references:** 2 prod, 7 test

Indentation string used per nesting level in hierarchical rendering.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Formatter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L88-L141`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L88-L141) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Single source of truth for all format-specific characters and colour markup.

Concrete subclasses determine how colours, spaces, newlines, and hyperlinks are encoded in
the output string:

* `PlainFormatter` — no colour, ASCII space/newline.
* `ANSIFormatter` — 24-bit ANSI escape sequences with optional OSC 8 links.
* `HTMLFormatter` — `<span style="color:...">` tags and `<a href="...">` links.

#### `Formatter.colorize`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L101-L110`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L101-L110) (10 LOC)

```python
@abstractmethod
def colorize(self, *, text: str, role: SemanticRole) -> str
```

**Explanation:** Wrap *text* in format-specific colour markup for *role*.

**Parameters:**
- `text`: `str` — Plain display text to colourize.
- `role`: `SemanticRole` — Semantic role determining the colour.

**Returns:** `str` — Coloured string (or *text* unchanged when no colour is defined for *role*).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.formatter.PlainFormatter.colorize`, `krrood.entity_query_language.verbalization.rendering.formatter.ANSIFormatter.colorize`, `krrood.entity_query_language.verbalization.rendering.formatter.HTMLFormatter.colorize`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:71 (FragmentRenderer._render_role)`

#### `Formatter.space`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L114-L118`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L114-L118) (5 LOC)

```python
@property
@abstractmethod
def space(self) -> str
```

**Explanation:** Inline word separator character(s) (e.g. `" "` or `"&nbsp;"`).

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.formatter.PlainFormatter.space`, `krrood.entity_query_language.verbalization.rendering.formatter.ANSIFormatter.space`, `krrood.entity_query_language.verbalization.rendering.formatter.HTMLFormatter.space`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:113 (ParagraphRenderer.render._block)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:118 (ParagraphRenderer.render._block)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:179 (HierarchicalRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:202 (HierarchicalRenderer.formatted_indent)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:226 (HierarchicalRenderer._render_item)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:252 (HierarchicalRenderer._inline._flatten)` (+1 more)

#### `Formatter.newline`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L122-L126`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L122-L126) (5 LOC)

```python
@property
@abstractmethod
def newline(self) -> str
```

**Explanation:** Line break character(s) (e.g. `"\n"` or `"<br>"`).

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.formatter.PlainFormatter.newline`, `krrood.entity_query_language.verbalization.rendering.formatter.ANSIFormatter.newline`, `krrood.entity_query_language.verbalization.rendering.formatter.HTMLFormatter.newline`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:191 (HierarchicalRenderer.render)`

#### `Formatter.wrap_link`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L128-L141`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L128-L141) (14 LOC)

```python
def wrap_link(self, *, text: str, url: str, tooltip: str | None=None) -> str
```

**Explanation:** Wrap already-rendered *text* with a hyperlink to *url*.

The base implementation is a no-op (hyperlinks are not supported for this
format).

**Parameters:**
- `text`: `str` — Already-colourized display text.
- `url`: `str` — Destination URL.
- `tooltip`: `str | None` = `None` — Optional single-line docstring summary shown on hover (HTML- escaped).

**Returns:** `str` — *text* unchanged (base); linked string (subclasses).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.formatter.ANSIFormatter.wrap_link`, `krrood.entity_query_language.verbalization.rendering.formatter.HTMLFormatter.wrap_link`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:76 (FragmentRenderer._render_role)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:400 (test_plain_formatter_wrap_link_is_noop)`

### Class `PlainFormatter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L145-L162`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L145-L162) | **Bases:** `Formatter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 26 test

No colour markup; standard ASCII space (`" "`) and newline (`"\n"`).

#### `PlainFormatter.colorize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L150-L154`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L150-L154) (5 LOC)

```python
def colorize(self, *, text: str, role: SemanticRole) -> str
```

**Explanation:** Return *text* unchanged (no colour markup in plain mode).

**Parameters:**
- `text`: `str` — Plain display text to colourize.
- `role`: `SemanticRole` — Semantic role determining the colour.

**Returns:** `str` — Coloured string (or *text* unchanged when no colour is defined for *role*).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:254 (test_plain_formatter_returns_text_unchanged)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:255 (test_plain_formatter_returns_text_unchanged)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:256 (test_plain_formatter_returns_text_unchanged)`

#### `PlainFormatter.space`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L157-L158`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L157-L158) (2 LOC)

```python
@property
def space(self) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space`):** Inline word separator character(s) (e.g. `" "` or `"&nbsp;"`).

Read-only property returning `' '`.

**Returns:** `str` — Returns `' '`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:260 (test_plain_formatter_space_is_space)`

#### `PlainFormatter.newline`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L161-L162`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L161-L162) (2 LOC)

```python
@property
def newline(self) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline`):** Line break character(s) (e.g. `"\n"` or `"<br>"`).

Read-only property returning `'\n'`.

**Returns:** `str` — Returns `'\n'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:264 (test_plain_formatter_newline_is_unix_newline)`

### Class `ANSIFormatter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L166-L215`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L166-L215) | **Bases:** `Formatter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 22 test

True-color ANSI escape sequences (24-bit, `\033[38;2;R;G;Bm`).

Compatible with VS Code terminal, GNOME Terminal, iTerm2, Windows Terminal, and any
terminal supporting the ISO-8613-3 direct-color extension.

OSC 8 hyperlinks are enabled automatically when the terminal is detected as capable
(`VTE_VERSION`, `TERM_PROGRAM` in `{vscode, WezTerm, iTerm.app}`, or
`TERM=xterm-kitty`).  On unsupported terminals links fall back to plain coloured
text with no link markup.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_RESET` | `ClassVar[str]` | `'\x1b[0m'` |  |
| `_NAMED` | `ClassVar[dict[str, tuple[int, int, int]]]` | `{'cornflowerblue': (100, 149, 237)}` |  |
| `_hyperlinks_enabled` | `bool` | `field(default_factory=detect_osc8_support, init=False)` |  |

#### `ANSIFormatter.colorize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L186-L191`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L186-L191) (6 LOC)

```python
def colorize(self, *, text: str, role: SemanticRole) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize`):** Wrap *text* in format-specific colour markup for *role*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `text`: `str` — Plain display text to colourize.
- `role`: `SemanticRole` — Semantic role determining the colour.

**Returns:** `str` — Coloured string (or *text* unchanged when no colour is defined for *role*).

**Implementation Details:**
- Key calls: `self._hex_to_rgb`, `ROLE_COLORS.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:272 (test_ansi_formatter_wraps_keyword)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:280 (test_ansi_formatter_plain_role_no_escape)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:286 (test_ansi_formatter_aggregation_uses_red_orange)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:293 (test_ansi_formatter_variable_uses_cornflowerblue)`

#### `ANSIFormatter.wrap_link`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L193-L197`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L193-L197) (5 LOC)

```python
def wrap_link(self, *, text: str, url: str, tooltip: str | None=None) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.wrap_link`):** Wrap already-rendered *text* with a hyperlink to *url*.

The base implementation is a no-op (hyperlinks are not supported for this
format).

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `text`: `str` — Already-colourized display text.
- `url`: `str` — Destination URL.
- `tooltip`: `str | None` = `None` — Optional single-line docstring summary shown on hover (HTML- escaped).

**Returns:** `str` — *text* unchanged (base); linked string (subclasses).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.wrap_link) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.wrap_link`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:425 (test_ansi_formatter_wrap_link_osc8_enabled)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:434 (test_ansi_formatter_wrap_link_osc8_disabled_returns_text)`

#### `ANSIFormatter.space`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L200-L201`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L200-L201) (2 LOC)

```python
@property
def space(self) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space`):** Inline word separator character(s) (e.g. `" "` or `"&nbsp;"`).

Read-only property returning `' '`.

**Returns:** `str` — Returns `' '`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:299 (test_ansi_formatter_space_is_space)`

#### `ANSIFormatter.newline`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L204-L205`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L204-L205) (2 LOC)

```python
@property
def newline(self) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline`):** Line break character(s) (e.g. `"\n"` or `"<br>"`).

Read-only property returning `'\n'`.

**Returns:** `str` — Returns `'\n'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:303 (test_ansi_formatter_newline_is_unix_newline)`

#### `ANSIFormatter._hex_to_rgb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L207-L215`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L207-L215) (9 LOC)

```python
def _hex_to_rgb(self, *, color: str) -> tuple[int, int, int]
```

**Explanation:** Convert a hex colour string (e.g. `"#ff7f0e"`) or named colour to an ``(R,
G, B)`` tuple.

**Parameters:**
- `color`: `str`

**Returns:** `tuple[int, int, int]`

**Implementation Details:**
- Key calls: `self._NAMED.get`, `color.lower`, `color.startswith`, `color.lstrip`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:190 (ANSIFormatter.colorize)`

### Class `HTMLFormatter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L219-L246`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L219-L246) | **Bases:** `Formatter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 25 test

HTML output with `<span style="color: …">` colour tags, `&nbsp;` spaces, and
`<br>` newlines.

Suitable for Jupyter notebooks, GitLab Markdown, and any renderer that passes
through inline HTML.  Hyperlinks use standard `<a href="…">` anchors.

#### `HTMLFormatter.colorize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L228-L232`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L228-L232) (5 LOC)

```python
def colorize(self, *, text: str, role: SemanticRole) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize`):** Wrap *text* in format-specific colour markup for *role*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `text`: `str` — Plain display text to colourize.
- `role`: `SemanticRole` — Semantic role determining the colour.

**Returns:** `str` — Coloured string (or *text* unchanged when no colour is defined for *role*).

**Implementation Details:**
- Key calls: `ROLE_COLORS.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.colorize`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:311 (test_html_formatter_wraps_keyword_in_span)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:317 (test_html_formatter_plain_role_no_span)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:323 (test_html_formatter_aggregation)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:330 (test_html_formatter_variable)`

#### `HTMLFormatter.wrap_link`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L234-L238`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L234-L238) (5 LOC)

```python
def wrap_link(self, *, text: str, url: str, tooltip: str | None=None) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.wrap_link`):** Wrap already-rendered *text* with a hyperlink to *url*.

The base implementation is a no-op (hyperlinks are not supported for this
format).

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `text`: `str` — Already-colourized display text.
- `url`: `str` — Destination URL.
- `tooltip`: `str | None` = `None` — Optional single-line docstring summary shown on hover (HTML- escaped).

**Returns:** `str` — *text* unchanged (base); linked string (subclasses).

**Implementation Details:**
- Key calls: `html.escape`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.wrap_link) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.wrap_link`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:405 (test_html_formatter_wrap_link_produces_anchor)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:415 (test_html_formatter_wrap_link_preserves_inner_markup)`

#### `HTMLFormatter.space`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L241-L242`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L241-L242) (2 LOC)

```python
@property
def space(self) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space`):** Inline word separator character(s) (e.g. `" "` or `"&nbsp;"`).

Read-only property returning `'&nbsp;'`.

**Returns:** `str` — Returns `'&nbsp;'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.space`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:336 (test_html_formatter_space_is_nbsp)`

#### `HTMLFormatter.newline`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py:L245-L246`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/formatter.py#L245-L246) (2 LOC)

```python
@property
def newline(self) -> str
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline`):** Line break character(s) (e.g. `"\n"` or `"<br>"`).

Read-only property returning `'<br>'`.

**Returns:** `str` — Returns `'<br>'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.rendering.formatter.Formatter.newline`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:340 (test_html_formatter_newline_is_br)`
