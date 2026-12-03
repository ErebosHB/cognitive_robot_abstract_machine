[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.morphology_processor`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py) (94 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MorphologyProcessor(RewritePass)`, applying `LeafRealization.most_applicable` across all leaves and then executing a linear pass (`_agree_indefinite_articles`) to inflect `IndefiniteArticle('a')` to `'an'` according to the realized word immediately following it.

> **Module docstring:** The realisation pass that turns the grammatical features of leaves into surface words.

## Contents

- **Classes:** [`MorphologyProcessor`](#class-morphologyprocessor) (3 methods)

## Classes

### Class `MorphologyProcessor`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:L30-L94`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py#L30-L94) | **Bases:** `RewritePass` | **Class references:** 2 prod, 28 test

Realise the features a clause was built with as surface words: number, polarity and
verb agreement, the singular of a collection-element noun, count and position words,
and the *"a"* or *"an"* form of an indefinite article.

Reference: :cite:t:`gatt2009simplenlg` — the MorphologyProcessor realisation stage.

#### `MorphologyProcessor.process`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:L39-L53`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py#L39-L53) (15 LOC)

```python
def process(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Executes the morphology realization pass in two stages: first runs `super().process(fragment=fragment)` to inflect every leaf via `rewrite`, then collects all realized leaves in document order via `map_fragment`, resolves `'a'`/`'an'` phonological agreement across adjacent leaves with `_agree_indefinite_articles`, and writes the agreed leaves back into the tree.

**Contract (Docstring):** >>> from krrood.entity_query_language.verbalization.fragments.base import PhraseFragment, flatten_fragment_to_plain_text
>>> phrase = PhraseFragment(parts=[IndefiniteArticle(text="a"), IndexOrdinal(index=7), WordFragment(text="Robot")])
>>> flatten_fragment_to_plain_text(MorphologyProcessor().process(fragment=phrase))
'an eighth Robot'

**Parameters:**
- `fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — *fragment* with every leaf realised by `rewrite`, then every indefinite article agreeing with the realised word that follows it.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `map_fragment`, `next`, `iter`, `self._agree_indefinite_articles`, `leaves.append`, `super().process`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 11)
- Overrides: `krrood.entity_query_language.verbalization.rendering.passes.RewritePass.process`, `krrood.entity_query_language.verbalization.rendering.passes.RealizationPass.process`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:84 (realize_tree)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1280 (Mesh.from_3d_points)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_determiner_phase.py:43 (_realised)`, `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:50 (test_pass_pluralises_only_plural_tagged_leaves)`, `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:55 (test_pass_leaves_singular_untouched)`, `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:62 (test_pass_is_idempotent)`, `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:63 (test_pass_is_idempotent)` (+6 more)

#### `MorphologyProcessor._agree_indefinite_articles`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:L56-L78`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py#L56-L78) (23 LOC)

```python
@staticmethod
def _agree_indefinite_articles(*, leaves: list[VerbalizationFragment]) -> list[VerbalizationFragment]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaves`: `list[VerbalizationFragment]` — The realised leaves, in reading order.

**Returns:** `list[VerbalizationFragment]` — *leaves* with each indefinite article realised as *"a"* or *"an"* for the next leaf that spells a word; an article with no such leaf after it is left as it is.

**Implementation Details:**
- Key calls: `zip`, `isinstance`, `replace`, `morphology.indefinite_article`, `enumerate`, `any`, `character.isalnum`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:52 (MorphologyProcessor.process)`

#### `MorphologyProcessor.rewrite`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:L80-L94`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py#L80-L94) (15 LOC)

```python
def rewrite(self, *, leaf: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Leaf rewrite hook of `MorphologyProcessor` that dispatches `leaf` to `LeafRealization.most_applicable(leaf=leaf)` and calls `realization.realize(leaf=leaf)` (handling pluralization, verb conjugation, copula suppletion, cardinal/ordinal numbers, and negated verbs), returning `leaf` unchanged when no realization rule applies.

**Contract (Docstring):** it; a leaf none applies to is returned unchanged.

>>> MorphologyProcessor().rewrite(leaf=WordFragment(text="Robot", number=GrammaticalNumber.PLURAL)).text
'Robots'
>>> MorphologyProcessor().rewrite(leaf=WordFragment(text="Robot")).text
'Robot'
>>> MorphologyProcessor().rewrite(leaf=CardinalNumber(count=7)).text
'seven'

**Parameters:**
- `leaf`: `VerbalizationFragment` — A leaf fragment. :return: Its replacement (or *leaf* unchanged).

**Returns:** `VerbalizationFragment` — *leaf* realized by the most specific `LeafRealization` that applies to

**Implementation Details:**
- Key calls: `realization.realize`, `LeafRealization.most_applicable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Overrides: `krrood.entity_query_language.verbalization.rendering.passes.RewritePass.rewrite`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:260 (PlanExecutor.prepare)`, `coraplex/src/coraplex/plans/plan_transformation.py:357 (RecoveryByInsertion.recover)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_leaf_realization.py:73 (test_a_leaf_no_realization_applies_to_stays_as_it_is)`, `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:121 (test_verb_form_is_reduced_to_its_lemma_before_negation)`, `test/krrood_test/test_eql/test_verbalization/test_morphology_pass.py:129 (test_collection_element_noun_is_singularised)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:83 (test_morphology_realizes_verb_present_tense)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:85 (test_morphology_realizes_verb_present_tense)` (+4 more)
