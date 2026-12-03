[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.orthography_processor`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py) (102 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `OrthographyProcessor(RealizationPass)`, regrouping `PhraseFragment.parts` (`_apply_glue`, `_merge`) so punctuation tokens tagged `Spacing.LEFT` (commas, closing parens) or `Spacing.RIGHT` (opening parens) attach tightly without extraneous spaces.

## Contents

- **Classes:** [`OrthographyProcessor`](#class-orthographyprocessor) (3 methods)

## Classes

### Class `OrthographyProcessor`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:L17-L102`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py#L17-L102) | **Bases:** `RealizationPass` | **Class references:** 2 prod, 5 test

Remove the space adjacent to glued punctuation in every `PhraseFragment`
(idempotent).

Rules emit punctuation as ordinary, normally-separated tokens carrying a spacing feature (`,`
/ `)` hug the preceding token; `(` hugs the following one). This pass walks each phrase
and regroups its parts so a glued token has no adjacent separator, yielding *"(x)"* from
`[OPEN_PAREN, x, CLOSE_PAREN]`.

Reference: :cite:t:`reiter2000building` — linguistic realisation (orthography); :cite:t:`gatt2009simplenlg`,
SimpleNLG — the realisation passes.

#### `OrthographyProcessor.process`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:L31-L53`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py#L31-L53) (23 LOC)

```python
def process(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Bottom-up realization pass fixing punctuation spacing across the fragment tree. Recursively processes container children via `map_structural_children`, and for every `PhraseFragment` applies `self._apply_glue(parts=node.parts)` so punctuation tokens marked `Spacing.LEFT` or `Spacing.RIGHT` attach tightly without extraneous spaces.

**Contract (Docstring):** >>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> parens = PhraseFragment(parts=[WordFragment(text="(", spacing=Spacing.RIGHT),
...                                WordFragment(text="x"),
...                                WordFragment(text=")", spacing=Spacing.LEFT)])
>>> flatten_fragment_to_plain_text(parens)
'( x )'
>>> flatten_fragment_to_plain_text(OrthographyProcessor().process(fragment=parens))
'(x)'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree.

**Returns:** `VerbalizationFragment` — A new tree with punctuation spacing fixed.

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `PhraseFragment`, `self._apply_glue`, `map_structural_children`, `self.process`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `krrood.entity_query_language.verbalization.rendering.passes.RealizationPass.process`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:84 (realize_tree)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1280 (Mesh.from_3d_points)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_orthography_pass.py:22 (_text)`, `test/krrood_test/test_eql/test_verbalization/test_realization_pipeline.py:83 (test_realize_tree_is_the_ordered_pass_pipeline)`

#### `OrthographyProcessor._apply_glue`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:L55-L86`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py#L55-L86) (32 LOC)

```python
def _apply_glue(self, *, parts: list[VerbalizationFragment]) -> list[VerbalizationFragment]
```

**Explanation:** Regroups a `PhraseFragment`'s `parts` into zero-separator subgroups based on each `WordFragment.spacing` flag. Holds `Spacing.RIGHT` tokens (such as `'('`) in `pending_right` to merge onto the next arriving fragment, merges `Spacing.LEFT` tokens (such as `','` or `')'`) onto `out[-1]`, and preserves any degenerate trailing `pending_right` tokens intact.

**Contract (Docstring):** Each merge is a zero-separator subgroup, so the surrounding separator is dropped.

>>> glued = OrthographyProcessor()._apply_glue(
...     parts=[WordFragment(text="x"), WordFragment(text=",", spacing=Spacing.LEFT), WordFragment(text="y")])
>>> len(glued)
2

**Parameters:**
- `parts`: `list[VerbalizationFragment]` — The phrase's parts.

**Returns:** `list[VerbalizationFragment]` — *parts* regrouped so a `LEFT` token hugs the previous part and a `RIGHT` token the next.

**Implementation Details:**
- Key calls: `out.extend`, `isinstance`, `self._merge`, `out.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:51 (OrthographyProcessor.process)`

#### `OrthographyProcessor._merge`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:L89-L102`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py#L89-L102) (14 LOC)

```python
@staticmethod
def _merge(*, items: list[VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** >>> only = WordFragment(text="x")
>>> OrthographyProcessor._merge(items=[only]) is only
True
>>> OrthographyProcessor._merge(items=[only, WordFragment(text="y")]).separator
<Separator.NONE: ''>

**Parameters:**
- `items`: `list[VerbalizationFragment]`

**Returns:** `VerbalizationFragment` — A zero-separator group of *items* (the single item itself when there is only one).

**Implementation Details:**
- Key calls: `len`, `PhraseFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:81 (OrthographyProcessor._apply_glue)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:75 (OrthographyProcessor._apply_glue)`
