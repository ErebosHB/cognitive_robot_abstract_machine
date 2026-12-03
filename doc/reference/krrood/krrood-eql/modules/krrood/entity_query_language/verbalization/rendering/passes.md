[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.passes`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py) (62 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the realization-pass contracts (`RealizationPass` for stateful tree-to-tree transforms and `RewritePass` for stateless leaf-rewriting passes mapped uniformly across the fragment tree).

> **Module docstring:** The realisation-pass framework — one shared contract for the ordered lowering passes
that `…rendering.realization.realize_tree` runs over the fragment tree.

A `RealizationPass` is *fragment in, fragment out*; the pipeline runs a list of them in
order. A `RewritePass` captures the common case — a stateless pass that is fully described by
a single *leaf* rewrite — so determiner lowering and morphology need not each re-walk the tree by
hand: `…fragments.base.map_fragment` rebuilds it bottom-up around the rewritten leaves.

Reference: :cite:t:`gatt2009simplenlg` — the ordered realisation stages.

## Contents

- **Classes:** [`RealizationPass`](#class-realizationpass) (1 methods), [`RewritePass`](#class-rewritepass) (2 methods)

## Classes

### Class `RealizationPass`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:L23-L33`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py#L23-L33) | **Bases:** `ABC` | **Class references:** 8 prod, 2 test

One ordered lowering pass over the realised fragment tree.

#### `RealizationPass.process`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:L29-L33`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py#L29-L33) (5 LOC)

```python
@abstractmethod
def process(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Abstract interface method implemented by each pure tree-to-tree realization stage (`CoreferenceProcessor`, `DeterminerProcessor`, `MorphologyProcessor`, `OrthographyProcessor`) transforming a `VerbalizationFragment` tree without mutating input nodes.

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the (partly realised) fragment tree.

**Returns:** `VerbalizationFragment` — The tree after this pass (a new tree; passes never mutate in place).

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.coreference_processor.CoreferenceProcessor.process`, `krrood.entity_query_language.verbalization.rendering.morphology_processor.MorphologyProcessor.process`, `krrood.entity_query_language.verbalization.rendering.orthography_processor.OrthographyProcessor.process`, `krrood.entity_query_language.verbalization.rendering.passes.RewritePass.process`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:84 (realize_tree)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1280 (Mesh.from_3d_points)`

### Class `RewritePass`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:L36-L62`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py#L36-L62) | **Bases:** `RealizationPass`, `ABC` | **Class references:** 4 prod, 3 test

A stateless pass expressed as a single *leaf* rewrite:

`…fragments.base.map_fragment` rebuilds the tree bottom-up, replacing each
leaf with `rewrite` and reconstructing the structural containers automatically
— so a leaf-local pass (determiner lowering, morphology) declares only what to do to
a leaf, never how to traverse.

#### `RewritePass.rewrite`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:L47-L48`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py#L47-L48) (2 LOC)

```python
@abstractmethod
def rewrite(self, *, leaf: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `VerbalizationFragment` — A leaf fragment. :return: Its replacement (or *leaf* unchanged).

**Returns:** `VerbalizationFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.determiner_processor.DeterminerProcessor.rewrite`, `krrood.entity_query_language.verbalization.rendering.morphology_processor.MorphologyProcessor.rewrite`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:62 (RewritePass.process)`

#### `RewritePass.process`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:L50-L62`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py#L50-L62) (13 LOC)

```python
def process(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.fragments.base import (
...     RoleFragment, PhraseFragment, flatten_fragment_to_plain_text)
>>> class Shout(RewritePass):
...     def rewrite(self, leaf):
...         return RoleFragment.for_operator(label=leaf.text.upper())
>>> phrase = PhraseFragment(parts=[RoleFragment.for_operator(label="is"), RoleFragment.for_literal(value=42)])
>>> flatten_fragment_to_plain_text(Shout().process(fragment=phrase))
'IS 42'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the (partly realised) fragment tree.

**Returns:** `VerbalizationFragment` — *fragment* rebuilt bottom-up with `rewrite` applied to every leaf.

**Implementation Details:**
- Key calls: `map_fragment`, `self.rewrite`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 6)
- Overrides: `krrood.entity_query_language.verbalization.rendering.passes.RealizationPass.process`
- Overridden by: `krrood.entity_query_language.verbalization.rendering.morphology_processor.MorphologyProcessor.process`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:93 (DeterminerProcessor._lower_noun_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:122 (DeterminerProcessor._lower_noun_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:149 (DeterminerProcessor._head_group)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:49 (MorphologyProcessor.process)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:109 (_realise)`, `test/krrood_test/test_eql/test_verbalization/test_determiner_phase.py:41 (_realised)`, `test/krrood_test/test_eql/test_verbalization/test_determiner_phase.py:126 (test_pass_is_a_noop_on_a_noun_phrase_free_tree)`, `test/krrood_test/test_eql/test_verbalization/test_determiner_phase.py:131 (test_pass_is_idempotent)`, `test/krrood_test/test_eql/test_verbalization/test_determiner_phase.py:132 (test_pass_is_idempotent)` (+1 more)
