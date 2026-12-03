[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.renderer`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py) (267 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements final string renderers (`FragmentRenderer`, `ParagraphRenderer`, `HierarchicalRenderer`) folding realized fragment trees into either single-line Oxford-coordinated prose or indented multi-line bullet hierarchies formatted through any `Formatter` and optional `SourceLinkResolver`.

## Contents

- **Classes:** [`FragmentRenderer`](#class-fragmentrenderer) (2 methods), [`ParagraphRenderer`](#class-paragraphrenderer) (1 methods), [`HierarchicalRenderer`](#class-hierarchicalrenderer) (4 methods)

## Classes

### Class `FragmentRenderer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L29-L77`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L29-L77) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Abstract base that converts a fragment tree into a string.

Subclasses differ in how they handle block nesting: paragraph rendering flattens into one
prose string; hierarchical rendering renders blocks as indented bullet lists.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `formatter` | `Formatter` | `field(default_factory=PlainFormatter)` | Format-specific markup logic (plain, ANSI, HTML). |
| `link_resolver` | `SourceLinkResolver \| None` | `field(default=None)` | Optional resolver that maps source references to URL strings. |

#### `FragmentRenderer.render`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L48-L55`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L48-L55) (8 LOC)

```python
@abstractmethod
def render(self, *, fragment: VerbalizationFragment) -> str
```

**Explanation:** Render a fragment tree into a string.

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree to render.

**Returns:** `str` — Formatted string representation.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.renderer.ParagraphRenderer.render`, `krrood.entity_query_language.verbalization.rendering.renderer.HierarchicalRenderer.render`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:176 (VerbalizationPipeline.verbalize_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:196 (VerbalizationPipeline.display_fragment)`

#### `FragmentRenderer._render_role`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L57-L77`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L57-L77) (21 LOC)

```python
def _render_role(self, *, text: str, role, source_reference) -> str
```

**Explanation:** Colorise *text* for *role* and, when a resolver and source reference are
present, wrap the result with a hyperlink.

>>> from krrood.entity_query_language.verbalization.fragments.roles import SemanticRole
>>> ParagraphRenderer()._render_role(text="Robot", role=SemanticRole.VARIABLE, source_reference=None)
'Robot'

**Parameters:**
- `text`: `str` — Plain display text.
- `role` — Semantic role for colour lookup.
- `source_reference` — Source reference for link resolution; may be `None`.

**Returns:** `str` — Coloured (and optionally linked) string.

**Implementation Details:**
- Key calls: `self.link_resolver.resolve`, `docstring_for_source_ref`, `self.formatter.wrap_link`, `self.formatter.colorize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:123 (ParagraphRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:262 (HierarchicalRenderer._inline)`

### Class `ParagraphRenderer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L81-L128`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L81-L128) | **Bases:** `FragmentRenderer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 21 test

Flattens the entire fragment tree into a single prose string.

Block headers and items are joined with the formatter's space character; nesting
adds no visual structure — only content is preserved.

#### `ParagraphRenderer.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L89-L128`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L89-L128) (40 LOC)

```python
def render(self, *, fragment: VerbalizationFragment) -> str
```

**Explanation:** Renders a realized `VerbalizationFragment` tree into a single flat prose string (plain, ANSI, or HTML via `self.formatter`). Invokes `fold_fragment` using `self._render_role` for styled/linked `RoleFragment`s and a nested `_block` closure that coordinates `BlockFragment` items inline with Oxford commas and optional conjunctions.

**Contract (Docstring):** Render *fragment* and all descendants into a flat prose string.

Its contribution is flattening the *whole* tree — block headers and items included — into one
prose line; the same tree given to `HierarchicalRenderer.render` would instead become an
indented bullet list.

>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> robot = variable(Robot, [])
>>> tree = EQLVerbalizer().build(expression=a(entity(robot).where(and_(robot.battery > 50, robot.battery < 90))))
>>> ParagraphRenderer().render(fragment=tree)
'Find a Robot whose battery is between 50 and 90'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree.

**Returns:** `str` — Plain or coloured prose string (no newlines or bullets).

**Implementation Details:**
- Key calls: `fold_fragment`, `self._render_role`, `separator.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 10)
- Overrides: `krrood.entity_query_language.verbalization.rendering.renderer.FragmentRenderer.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:178 (VerbalizationPipeline.verbalize_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:201 (VerbalizationPipeline.display_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:207 (VerbalizationPipeline.display_fragment)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:488 (test_paragraph_renderer_injects_link_when_resolver_and_ref_present)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:497 (test_paragraph_renderer_no_link_when_no_resolver)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:506 (test_paragraph_renderer_no_link_when_resolver_returns_none)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:514 (test_paragraph_renderer_no_link_when_no_source_ref)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:375 (test_paragraph_renderer_word)` (+5 more)

##### `ParagraphRenderer.render.<locals>._block`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L107-L118`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L107-L118) (12 LOC)

```python
def _block(block: BlockFragment) -> str
```

**Explanation:** Nested block handler inside `ParagraphRenderer.render` that renders all `block.items`, prepends `block.conjunction` before the final item when multiple items exist, joins items with `', '`, and prefixes `block.header` separated by `self.formatter.space` when present.

**Parameters:**
- `block`: `BlockFragment`

**Returns:** `str`

**Implementation Details:**
- Key calls: `self.render`, `', '.join`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `render` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `HierarchicalRenderer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L132-L267`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L132-L267) | **Bases:** `FragmentRenderer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 31 test

Renders block trees as indented bullet lists.

Each level of block nesting adds one indent step; non-block fragments are rendered inline.

Example output (plain)::

    If
      there's a Handle
      there's a PrismaticConnection
        - whose child is …
    then
      there's a Drawer
        - whose container is …

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `indent_size` | `IndentSize` | `field(default=IndentSize.TWO_SPACES)` | Indentation width per nesting level. |
| `bullet` | `BulletStyle` | `field(default=BulletStyle.DASH)` | Bullet character prepended to each list item. |

#### `HierarchicalRenderer.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L159-L193`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L159-L193) (35 LOC)

```python
def render(self, *, fragment: VerbalizationFragment, depth: int=0) -> str
```

**Explanation:** Renders a realized `VerbalizationFragment` tree as an indented multi-line bullet outline controlled by `depth`. For `BlockFragment` nodes, renders an optional header (prefixed with a bullet only when `fragment.bulleted_header` is `True`), increments `depth`, renders each child via `_render_item`, and joins lines with `self.formatter.newline`; non-block fragments render inline at the current indent.

**Contract (Docstring):** Render *fragment* with indented bullet structure.

>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> robot = variable(Robot, [])
>>> tree = EQLVerbalizer().build(expression=a(entity(robot).where(and_(robot.battery > 50, robot.battery < 90))))
>>> print(HierarchicalRenderer().render(fragment=tree))
Find a Robot
  - whose battery is between 50 and 90

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree.
- `depth`: `int` = `0` — Current indentation depth (incremented for each block level).

**Returns:** `str` — Multi-line string with bullets and indentation.

**Implementation Details:**
- Key calls: `lines.append`, `self._inline`, `self._render_item`, `self.formatter.newline.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 11)
- Overrides: `krrood.entity_query_language.verbalization.rendering.renderer.FragmentRenderer.render`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:221 (HierarchicalRenderer._render_item)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:528 (test_hierarchical_renderer_injects_link)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:442 (test_hierarchical_renderer_block_has_header_line)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:458 (test_hierarchical_renderer_items_are_indented)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:479 (test_hierarchical_renderer_nested_block_deepens_indent)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization_rendering.py:492 (test_hierarchical_renderer_custom_bullet)` (+6 more)

#### `HierarchicalRenderer.formatted_indent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L196-L202`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L196-L202) (7 LOC)

```python
@property
def formatted_indent(self) -> str
```

**Explanation:** >>> HierarchicalRenderer().formatted_indent
'  '

**Returns:** `str` — The indentation string, with spaces replaced by the formatter's space character.

**Implementation Details:**
- Key calls: `self.indent_size.value.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:193 (HierarchicalRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:184 (HierarchicalRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:224 (HierarchicalRenderer._render_item)`

#### `HierarchicalRenderer._render_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L204-L228`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L204-L228) (25 LOC)

```python
def _render_item(self, *, fragment: VerbalizationFragment, depth: int) -> str
```

**Explanation:** Renders a single child item inside a `HierarchicalRenderer` block: nested `BlockFragment` items recurse into `self.render(fragment=fragment, depth=depth)` without adding an extra bullet, while non-block leaf items are prefixed with `self.formatted_indent * depth + self.bullet.value + self.formatter.space` followed by `self._inline(fragment=fragment)`.

**Contract (Docstring):** Render one item, prepending the bullet at its indentation level.

Its contribution is the per-item dispatch: a *block* item recurses into `render` (no
bullet of its own), a *leaf* item gets the `- ` prefix. The output matches `render`
because the top item here is the whole block (recursed), while the bullet it adds is visible
on the leaf line *"- whose battery is between 50 and 90"*:

>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> robot = variable(Robot, [])
>>> tree = EQLVerbalizer().build(expression=a(entity(robot).where(and_(robot.battery > 50, robot.battery < 90))))
>>> print(HierarchicalRenderer()._render_item(fragment=tree, depth=0))
Find a Robot
  - whose battery is between 50 and 90

**Parameters:**
- `fragment`: `VerbalizationFragment`
- `depth`: `int`

**Returns:** `str`

**Implementation Details:**
- Key calls: `self.render`, `self._inline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:190 (HierarchicalRenderer.render)`

#### `HierarchicalRenderer._inline`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L230-L267`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L230-L267) (38 LOC)

```python
def _inline(self, *, fragment: VerbalizationFragment) -> str
```

**Explanation:** Flattens a fragment (including any `BlockFragment` embedded inside a phrase, such as a `'whose ...'` modifier on an inline noun phrase) into a single inline formatted string using `fold_fragment`, `self._render_role`, and a nested `_flatten` closure matching paragraph coordination.

**Contract (Docstring):** Render a fragment as a flat inline string. A nested block is flattened to prose (its
items coordinated as in paragraph rendering) rather than expanded into bullets — bullets are
for a block that sits at the item level, not one embedded in a phrase (e.g. a *"whose …"*
modifier inside an inline noun phrase).

It is the hierarchical renderer's *flatten-to-prose* helper: it collapses a (possibly
multi-block) fragment to a single inline line — here the whole tree to *Find a Robot whose
battery is between 50 and 90* — the form a *whose …* modifier takes when it sits inside a noun
phrase rather than at the bullet level.

>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> robot = variable(Robot, [])
>>> tree = EQLVerbalizer().build(expression=a(entity(robot).where(and_(robot.battery > 50, robot.battery < 90))))
>>> HierarchicalRenderer()._inline(fragment=tree)
'Find a Robot whose battery is between 50 and 90'

**Parameters:**
- `fragment`: `VerbalizationFragment`

**Returns:** `str`

**Implementation Details:**
- Key calls: `fold_fragment`, `self._render_role`, `separator.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:193 (HierarchicalRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:186 (HierarchicalRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:228 (HierarchicalRenderer._render_item)`

##### `HierarchicalRenderer._inline.<locals>._flatten`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:L248-L257`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py#L248-L257) (10 LOC)

```python
def _flatten(block: BlockFragment) -> str
```

**Explanation:** Nested block-flattening helper inside `HierarchicalRenderer._inline` that recursively renders `block.items` inline, inserts `block.conjunction` before the last item when more than one exists, joins with `', '`, and prepends the inline header if present.

**Parameters:**
- `block`: `BlockFragment`

**Returns:** `str`

**Implementation Details:**
- Key calls: `self._inline`, `', '.join`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_inline` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
