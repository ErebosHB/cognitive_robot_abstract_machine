[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.realization`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py) (106 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (1 active, 1 test-only, 0 unreferenced)

## Overview

Orchestrates the canonical ordered realization pipeline (`realize_tree`, `realize_subtree`): `CoreferenceProcessor` -> `DeterminerProcessor` -> `MorphologyProcessor` -> `OrthographyProcessor`, mirroring SimpleNLG's staged lowering architecture.

## Contents

- **Top-Level Functions:** [`realize_tree`](#realize_tree), [`realize_subtree`](#realize_subtree)

## Top-Level Functions

### `realize_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:L41-L85`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py#L41-L85) (45 LOC)

```python
def realize_tree(fragment: VerbalizationFragment, previously_introduced_referents: Iterable[uuid.UUID] | None=None, discourse: DiscourseView=EMPTY_DISCOURSE, distinguisher_index: DistinguisherIndex | None=None) -> VerbalizationFragment
```

**Explanation:** Single canonical orchestration point defining the ordered SimpleNLG-inspired realization pipeline over a `VerbalizationFragment` tree: `CoreferenceProcessor` (initialized with `discourse`, `distinguisher_index`, and `previously_introduced_referents`) followed by `_LOWERING_PASSES` (`DeterminerProcessor` -> `MorphologyProcessor` -> `OrthographyProcessor`). Shared by full expression verbalization and local template realization.

**Contract (Docstring):** Run the ordered realisation passes over *fragment* — the one place the lowering passes and
their order are defined: coreference resolution → determiner lowering → morphology →
orthography (punctuation spacing). Both the whole-expression build and the local realisation
of an opaque template need this same ordered sequence.

Reference: :cite:t:`gatt2009simplenlg` — the ordered realisation stages.

This is the pass-running step: it returns a lowered fragment *tree*, so the example wraps it in
`flatten_fragment_to_plain_text` to read the text out; `realize_subtree` runs the
same passes and returns that plain string directly.

>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> tree = EQLVerbalizer().build(expression=a(entity(variable(Robot, []))))
>>> flatten_fragment_to_plain_text(realize_tree(tree))
'Find a Robot'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree.
- `previously_introduced_referents`: `Iterable[uuid.UUID] | None` = `None` — Referents introduced by prior builds on a shared context.
- `discourse`: `DiscourseView` = `EMPTY_DISCOURSE` — The focus-per-scope view the coreference pass consults (empty for a local sub-tree, which has no query scope of its own).
- `distinguisher_index`: `DistinguisherIndex | None` = `None` — Same-noun-group disambiguation for this pass, pre-computed by the referring service — assigned lazily, in discourse order, by the coreference pass.

**Returns:** `VerbalizationFragment` — The fully realised fragment tree.

**Implementation Details:**
- Key calls: `realisation_pass.process`, `CoreferenceProcessor`, `DistinguisherIndex`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:106 (realize_subtree)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:92 (EQLVerbalizer.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:134 (test_clause_joins_constituents_in_order)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:143 (_render)`, `test/krrood_test/test_eql/test_verbalization/test_realization_pipeline.py:91 (test_realize_tree_is_the_ordered_pass_pipeline)`, `test/krrood_test/test_eql/test_verbalization/test_realization_pipeline.py:94 (test_realize_tree_is_the_ordered_pass_pipeline)`

### `realize_subtree`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:L88-L106`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py#L88-L106) (19 LOC)

```python
def realize_subtree(fragment: VerbalizationFragment) -> str
```

**Explanation:** Fully realise a sub-tree to plain text — the realisation passes, then flatten.

For an opaque leaf (a user template that string-formats its children), the children must be
realised here, locally, rather than deferred to the global passes.

Its contribution over `realize_tree` is the final flatten: it returns the plain *string*
*Find a Robot*, not a fragment tree — the form an opaque template needs for its locally realised
children.

>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> realize_subtree(EQLVerbalizer().build(expression=a(entity(variable(Robot, [])))))
'Find a Robot'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the sub-tree.

**Returns:** `str` — The realised plain-text string.

**Implementation Details:**
- Key calls: `flatten_fragment_to_plain_text`, `realize_tree`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:86 (test_realize_subtree_runs_pass_then_flattens)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:794 (test_pronominal_relative_clause_agrees_with_subject_number)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:798 (test_pronominal_relative_clause_agrees_with_subject_number)`
