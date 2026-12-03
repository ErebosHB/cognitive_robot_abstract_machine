[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.fragments.base`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py) (739 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 17 classes, 6 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Defines the intermediate representation fragment tree for natural-language generation (17 classes including `WordFragment`, `RoleFragment`, `IndefiniteArticle`, `VerbFormFragment`, `CollectionElementNoun`, `CardinalNumber`, `IndexOrdinal`, `PhraseFragment`, `Clause`, `NounPhrase`, `PossessiveChain`, `OwnedAttributes`, `BlockFragment`) plus the catamorphism `fold_fragment`, structural mappers (`map_structural_children`, `map_fragment`), `flatten_fragment_to_plain_text`, `oxford_comma`, and `apply_subject_verb_agreement`.

> **Module docstring:** The fragment tree a verbalization is built as: its leaves, its structural nodes, and
the folds and maps over it.

## Contents

- **Top-Level Functions:** [`fold_fragment`](#fold_fragment), [`map_structural_children`](#map_structural_children), [`map_fragment`](#map_fragment), [`flatten_fragment_to_plain_text`](#flatten_fragment_to_plain_text), [`oxford_comma`](#oxford_comma), [`apply_subject_verb_agreement`](#apply_subject_verb_agreement)
- **Classes:** [`VerbalizationFragment`](#class-verbalizationfragment) (1 methods), [`HasText`](#class-hastext) (0 methods), [`HasNumber`](#class-hasnumber) (0 methods), [`HasPolarity`](#class-haspolarity) (0 methods), [`WordFragment`](#class-wordfragment) (0 methods), [`RoleFragment`](#class-rolefragment) (7 methods), [`IndefiniteArticle`](#class-indefinitearticle) (0 methods), [`VerbFormFragment`](#class-verbformfragment) (0 methods), [`CollectionElementNoun`](#class-collectionelementnoun) (0 methods), [`CardinalNumber`](#class-cardinalnumber) (0 methods), [`IndexOrdinal`](#class-indexordinal) (0 methods), [`PhraseFragment`](#class-phrasefragment) (0 methods), [`Clause`](#class-clause) (0 methods), [`NounPhrase`](#class-nounphrase) (0 methods), [`PossessiveChain`](#class-possessivechain) (0 methods), [`OwnedAttributes`](#class-ownedattributes) (0 methods), [`BlockFragment`](#class-blockfragment) (0 methods)

## Top-Level Functions

### `fold_fragment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L508-L559`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L508-L559) (52 LOC)

```python
def fold_fragment(fragment: VerbalizationFragment, *, word: Callable[[str], _T], role: Callable[[str, SemanticRole, SourceReference | None], _T], phrase: Callable[[list[_T], str], _T], block: Callable[[BlockFragment], _T]) -> _T
```

**Explanation:** Single structural catamorphism over the lowered `VerbalizationFragment` tree, accepting four F-algebra handlers (`word`, `role`, `phrase`, `block`). Dispatches via structural `match` on `WordFragment`, `RoleFragment`, `PhraseFragment` (folding children recursively before passing `(folded, separator)` to `phrase`), and `BlockFragment` (passed raw so layout consumers control block indentation/conjunctions), raising `UnloweredFragmentError` if an unlowered high-level node reaches the fold.

**Contract (Docstring):** Fold a fragment tree into a value of type `_T` by supplying one handler per node kind —
the single, shared structural recursion over the fragment tree.

This is the catamorphism over the fragment tree: the recursion scheme lives here once, and
each caller provides an algebra (the four handlers) describing how to combine results.
`word`, `role` and `phrase` receive already-folded children; `block` receives the
raw `BlockFragment` because block layout is consumer-specific and controls its own
recursion.

A *catamorphism* is the unique fold that collapses a recursive structure to a single value by
replacing each node with a handler; an *F-algebra* is that bundle of per-node handlers — here the
four `word` / `role` / `phrase` / `block` functions. References: :cite:t:`meijer1991bananas`;
:cite:t:`bird1997algebra`; and :cite:t:`gatt2009simplenlg` for the phrase specification traversed
by realisation processors.

>>> phrase = PhraseFragment(parts=[RoleFragment.for_operator(label="is"), RoleFragment.for_literal(value=42)])
>>> fold_fragment(phrase, word=lambda text: [text], role=lambda text, role, ref: [text],
...               phrase=lambda parts, separator: [w for part in parts for w in part],
...               block=lambda block: [])
['is', '42']

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree.
- `word`: `Callable[[str], _T]` — Handler for `WordFragment` text.
- `role`: `Callable[[str, SemanticRole, SourceReference | None], _T]` — Handler for `RoleFragment` `(text, role, source_reference)`.
- `phrase`: `Callable[[list[_T], str], _T]` — Handler for `PhraseFragment` `(folded_parts, separator)`.
- `block`: `Callable[[BlockFragment], _T]` — Handler for a raw `BlockFragment` (controls its own recursion).

**Returns:** `_T` — The folded value.

**Implementation Details:**
- Recursive implementation.
- Key calls: `word`, `role`, `fold_fragment`, `phrase`, `block`, `UnloweredFragmentError`
- Raises: `UnloweredFragmentError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:644 (flatten_fragment_to_plain_text)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:120 (ParagraphRenderer.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:259 (HierarchicalRenderer._inline)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_fragment_fold.py:26 (_to_text)`, `test/krrood_test/test_eql/test_verbalization/test_fragment_fold.py:62 (test_fold_passes_already_folded_children_to_phrase_handler)`, `test/krrood_test/test_eql/test_verbalization/test_fragment_fold.py:83 (test_fold_gives_block_handler_the_raw_block)`, `test/krrood_test/test_eql/test_verbalization/test_fragment_fold.py:102 (test_fold_counts_leaves_via_a_numeric_algebra)`

### `map_structural_children`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L565-L591`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L565-L591) (27 LOC)

```python
def map_structural_children(fragment: VerbalizationFragment, recurse: Callable[[VerbalizationFragment], VerbalizationFragment]) -> VerbalizationFragment | None
```

**Explanation:** Pure tree-mapping helper that applies `recurse` to the children of structural container fragments (`PhraseFragment.parts` and `BlockFragment.header`/`items`) via `dataclasses.replace`, returning `None` for leaf fragments or domain-specific nodes that require specialized pass handling.

**Contract (Docstring):** Rebuild a structural container (`PhraseFragment`, `BlockFragment` — the nodes that merely
hold children) by applying *recurse* to each child, or return `None` for anything else (a
leaf, or a node the caller treats specially).

>>> map_structural_children(RoleFragment.for_operator(label="is"), lambda f: f) is None
True

**Parameters:**
- `fragment`: `VerbalizationFragment` — Node to rebuild.
- `recurse`: `Callable[[VerbalizationFragment], VerbalizationFragment]` — Transform applied to each child.

**Returns:** `VerbalizationFragment | None` — The rebuilt container, or `None` when *fragment* is not a structural container.

**Implementation Details:**
- Key calls: `replace`, `recurse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:614 (map_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:209 (CoreferenceProcessor._dispatch)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:235 (CoreferenceProcessor._predicate_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:277 (CoreferenceProcessor._subject_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/orthography_processor.py:45 (OrthographyProcessor.process)`

### `map_fragment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L594-L615`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L594-L615) (22 LOC)

```python
def map_fragment(fragment: VerbalizationFragment, leaf: Callable[[VerbalizationFragment], VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** Rebuild a fragment tree, replacing each leaf (`WordFragment` / `RoleFragment`) by
`leaf(node)` and reconstructing the structural containers around the transformed children.

The structural dual of `fold_fragment`: it maps a tree to a tree rather than to a value.
New nodes are returned and the input is left untouched, so shared sub-trees are safe.

>>> phrase = PhraseFragment(parts=[RoleFragment.for_operator(label="is"), RoleFragment.for_literal(value=42)])
>>> shouted = map_fragment(phrase, lambda leaf: RoleFragment.for_operator(label=leaf.text.upper()))
>>> flatten_fragment_to_plain_text(shouted)
'IS 42'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the tree to transform.
- `leaf`: `Callable[[VerbalizationFragment], VerbalizationFragment]` — Transform applied to each leaf fragment (identity for unaffected leaves).

**Returns:** `VerbalizationFragment` — The rebuilt tree.

**Implementation Details:**
- Recursive implementation.
- Key calls: `leaf`, `map_structural_children`, `map_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:51 (MorphologyProcessor.process)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:53 (MorphologyProcessor.process)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/passes.py:62 (RewritePass.process)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:288 (_operator_numbers)`

### `flatten_fragment_to_plain_text`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L621-L650`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L621-L650) (30 LOC)

```python
def flatten_fragment_to_plain_text(fragment: VerbalizationFragment) -> str
```

**Explanation:** Flattens a lowered `VerbalizationFragment` tree into an unstyled plain-text English string by invoking `fold_fragment` with identity handlers for `word`/`role`, `separator.join(parts)` for `phrase`, and an inline `_block` formatter for `BlockFragment`. Used throughout realization tests, rendering pipelines, and clause heuristics.

**Contract (Docstring):** Flatten a fragment tree to a plain string (no colour markup).

>>> flatten_fragment_to_plain_text(
...     PhraseFragment(parts=[RoleFragment.for_operator(label="is"), RoleFragment.for_literal(value=42)]))
'is 42'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree to flatten.

**Returns:** `str` — Plain-text representation with spaces between tokens.

**Implementation Details:**
- Key calls: `fold_fragment`, `separator.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 26)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:260 (ConditionAndBindings.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:323 (SharedSubjectComparisonsRule._tail)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:384 (SharedSubjectConjunctionRule._tail)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:400 (SharedSubjectConjunctionRule._negated_tail)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:250 (operand_head_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:106 (realize_subtree)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:65 (_text)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:80 (test_non_referring_noun_phrase_is_preserved)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:87 (test_query_sourced_fragment_is_processed_transparently)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:108 (_realise)`, `test/krrood_test/test_eql/test_verbalization/test_determiner_phase.py:42 (_realised)` (+21 more)

#### `flatten_fragment_to_plain_text.<locals>._block`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L633-L642`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L633-L642) (10 LOC)

```python
def _block(b: BlockFragment) -> str
```

**Explanation:** Nested block handler inside `flatten_fragment_to_plain_text` that recursively flattens each item of a `BlockFragment`, prefixes the last item with `b.conjunction` when more than one item exists, joins items with `', '`, and prepends the flattened `b.header` when present.

**Parameters:**
- `b`: `BlockFragment`

**Returns:** `str`

**Implementation Details:**
- Key calls: `flatten_fragment_to_plain_text`, `', '.join`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `flatten_fragment_to_plain_text` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `oxford_comma`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L656-L691`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L656-L691) (36 LOC)

```python
def oxford_comma(parts: list[VerbalizationFragment], conjunction: VerbalizationFragment, *, pair_comma: bool=False) -> VerbalizationFragment
```

**Explanation:** Joins a sequence of `VerbalizationFragment` `parts` with a `conjunction` fragment using Oxford-comma rules: returns an empty `WordFragment` for 0 items, `parts[0]` for 1, `[parts[0], conjunction, parts[1]]` for 2 unless `pair_comma=True`, and comma-separated head elements followed by `conjunction` + `parts[-1]` with `Separator.NONE` for 3+ items (or paired independent clauses).

**Contract (Docstring):** Join *parts* with Oxford-comma style: `f1, f2, conj f3`.

>>> words = [RoleFragment.for_operator(label=w) for w in ("a", "b", "c")]
>>> flatten_fragment_to_plain_text(oxford_comma(words, RoleFragment.for_operator(label="and")))
'a, b, and c'
>>> flatten_fragment_to_plain_text(oxford_comma(words[:2], RoleFragment.for_operator(label="and")))
'a and b'

**Parameters:**
- `parts`: `list[VerbalizationFragment]` — Fragments to join.
- `conjunction`: `VerbalizationFragment` — Conjunction fragment (e.g. *"and"*, *"or"*).
- `pair_comma`: `bool` = `False` — Whether a two-element list keeps a comma before the conjunction. Defaults to `False` — *"a and b"*, standard English (the serial comma is defined only for a series of three or more, so a pair takes none); pass `True` only to join two independent clauses.

**Returns:** `VerbalizationFragment` — A single fragment representing the joined sequence.

**Implementation Details:**
- Key calls: `PhraseFragment`, `result.append`, `WordFragment`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (26 sites) (cross-pkg: 0, intra-pkg: 26, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:76 (GroupedByAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:611 (_join_residual)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:151 (AndRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:219 (CoindexedFoldRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:225 (CoindexedFoldRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:310 (SharedSubjectComparisonsRule.build)` (+20 more)

### `apply_subject_verb_agreement`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L697-L739`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L697-L739) (43 LOC)

```python
def apply_subject_verb_agreement(part: VerbalizationFragment, number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** Re-tags the inflected predicate word of a clause constituent `part` with `GrammaticalNumber` `number` so the morphology pass produces agreeing copulas (`'is'` -> `'are'`) and verbs (`'works'` -> `'work'`). Targets `RoleFragment` leaves with role `OPERATOR` or `VERB`, or the leading element of a `PhraseFragment` beginning with such a leaf, leaving non-predicate parts unchanged.

**Contract (Docstring):** an `OPERATOR` (copula / comparison) or `VERB` leaf, or a phrase led by one (the factored
*"is greater than"*) — else *part* unchanged. The copula inflects (*"is"* → *"are"*) and a
lexical verb agrees (*"works"* → *"work"*); a non-copula operator (*"contains"*) is tagged too
but the morphology pass leaves it be, so a caller never has to single the predicate word out
by text.

Shared by the coreference pass (a pronominalised subject re-agrees the clause it heads) and
`…vocabulary.parts_of_speech.clause` (a coordinated subject is plural from the moment
the clause is built).

>>> from krrood.entity_query_language.verbalization.fragments.roles import SemanticRole
>>> from krrood.entity_query_language.verbalization.fragments.features import (
...     GrammaticalNumber,
... )
>>> from krrood.entity_query_language.verbalization.rendering.morphology_processor import (
...     MorphologyProcessor,
... )
>>> leaf = RoleFragment(text="is", role=SemanticRole.OPERATOR)
>>> plural_leaf = apply_subject_verb_agreement(leaf, GrammaticalNumber.PLURAL)
>>> MorphologyProcessor().rewrite(leaf=plural_leaf).text
'are'

**Parameters:**
- `part`: `VerbalizationFragment` — A clause constituent, checked for the predicate-word shape.
- `number`: `GrammaticalNumber` — The grammatical number to agree it to.

**Returns:** `VerbalizationFragment` — *part* re-tagged with *number* when it is the clause's inflected predicate word —

**Implementation Details:**
- Key calls: `replace`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:283 (CoreferenceProcessor._subject_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:315 (CoreferenceProcessor._with_agreed_copula)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:421 (clause)`

## Classes

### Class `VerbalizationFragment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L43-L62`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L43-L62) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 30 test

Abstract base for all verbalized output fragments.

The hierarchy forms a tree: leaf nodes (`WordFragment`, `RoleFragment`), inline
composition (`PhraseFragment`), and block structure (`BlockFragment`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `FoldNode \| None` | `field(default=None, kw_only=True, compare=False, repr=False)` | The EQL node (or synthetic coordination artifact) this fragment was built from, recorded so a later pass can trace the fragment back to the query it came from (for example, coreference looks up the focus of a query-sourced fragment). It is never used for equality or rendering. |

#### `VerbalizationFragment.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L58-L62`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L58-L62) (5 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** clause constituent on equal footing with the typed part-of-speech elements (see
`vocabulary.parts_of_speech.ClauseConstituent`).

**Returns:** `VerbalizationFragment` — this fragment itself — the identity that lets an already-rendered fragment be a

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (156 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 156, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:110 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:122 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:116 (ChainAssembler.plural_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:89 (GroupedByAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:88 (GroupedByAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:86 (GroupedByAssembler.realize)` (+150 more)

### Class `HasText`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L66-L70`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L66-L70) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Mixin contributing the display `text` field shared by text-bearing fragments.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `text` | `str` | *(required)* | The display text as a string (e.g. `"the"`, `"Robot"`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasNumber`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L74-L79`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L74-L79) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Mixin contributing the grammatical `number` field shared by fragments whose own
surface text is inflected for number.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `GrammaticalNumber` | `field(default=GrammaticalNumber.SINGULAR, kw_only=True)` | Grammatical number of this fragment's surface text. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPolarity`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L83-L90`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L83-L90) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Mixin contributing the grammatical `negated` field shared by fragments whose surface is
realised in the negative (a verb with do-support, a copula with its negative suppletion).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `negated` | `bool` | `field(default=False, kw_only=True)` | Whether this leaf is realised negative — the morphology pass turns a `VERB` lemma into *"does not <lemma>"* and a copula into *"is not"*. Affirmative by default. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WordFragment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L94-L103`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L94-L103) | **Bases:** `HasText`, `HasNumber`, `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

Plain neutral text with no semantic role: articles, connectives, punctuation.

May also carry a role-less noun (e.g. a group-key root), which can be tagged with a
grammatical `number` for inflection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spacing` | `Spacing` | `Spacing.NONE` | Orthographic spacing of this token relative to its neighbours. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoleFragment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L107-L285`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L107-L285) | **Bases:** `HasText`, `HasNumber`, `HasPolarity`, `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

Text carrying a semantic role — drives colour markup and optional source hyperlinking.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `role` | `SemanticRole` | *(required)* | Semantic role that determines this token's colour markup. |
| `source_reference` | `SourceReference \| None` | `None` | Optional reference to the Python class or attribute this fragment represents. |

#### `RoleFragment.for_variable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L119-L144`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L119-L144) (26 LOC)

```python
@classmethod
def for_variable(cls, *, label: str, expression: SymbolicExpression, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> RoleFragment
```

**Explanation:** Factory classmethod creating a `RoleFragment` with `SemanticRole.VARIABLE` and display text `label`, carrying grammatical `number` and a `SourceReference.for_type(...)` derived from `expression._type_` whenever `expression` is a `Selectable`.

**Contract (Docstring):** Build a fragment for a variable, instantiated variable, or entity, linked to its type.

>>> RoleFragment.for_variable(label="Robot", expression=variable(Robot, [])).text
'Robot'

**Parameters:**
- `label`: `str` — Display text (type name or disambiguated label).
- `expression`: `SymbolicExpression` — Expression whose `_type_` attribute supplies the source reference.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — Grammatical-number feature.

**Returns:** `RoleFragment` — A fragment with the `VARIABLE` role.

**Implementation Details:**
- Key calls: `cls`, `SourceReference.for_type`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:232 (InstantiatedAssembler._phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:216 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:372 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:756 (QueryAssembler._build_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:779 (QueryAssembler._build_ranking_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:952 (QueryAssembler.inline_noun)` (+5 more)

#### `RoleFragment.for_attribute`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L147-L188`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L147-L188) (42 LOC)

```python
@classmethod
def for_attribute(cls, *, owner: type | None, attribute_name: str, number: GrammaticalNumber=GrammaticalNumber.SINGULAR, text: str | None=None) -> RoleFragment
```

**Explanation:** Factory classmethod creating a `RoleFragment` with `SemanticRole.ATTRIBUTE` for `attribute_name` on `owner`. Resolves surface text from explicit `text` or `cls._display_name(owner=owner, attribute_name=attribute_name)` (leaving pluralization to the downstream morphology pass) while always anchoring `SourceReference.for_attribute` to the canonical `attribute_name` when `owner` is known.

**Contract (Docstring):** Build a fragment for an attribute access, linked to its owner class.

Inflection is not applied here; a plural *number* is a feature realised later, and the
source link always uses the canonical name.

>>> RoleFragment.for_attribute(owner=Robot, attribute_name="battery").text
'battery'

**Parameters:**
- `owner`: `type | None` — Owner class of the attribute (for source linking), or `None` for no link (when the access is referred to by name only, without a navigable owner in scope).
- `attribute_name`: `str` — Canonical attribute name on *owner* (always used for the link).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — Grammatical-number feature.
- `text`: `str | None` = `None` — Surface word override — a display name or a relational verb phrase (*"assigned to"*); defaults to the field's registered display name, else *attribute_name*.

**Returns:** `RoleFragment` — A fragment with the `ATTRIBUTE` role.

**Implementation Details:**
- Key calls: `cls`, `SourceReference.for_attribute`, `cls._display_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (23 sites) (cross-pkg: 0, intra-pkg: 23, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:99 (AdjectivalPredicate.predicate_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:132 (PossessivePredicate.predicate_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:64 (AggregationValueAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:111 (ChainAssembler.plural_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:149 (ConditionAssembler.attribute_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:183 (ConditionAssembler.with_attribute_modifier)` (+17 more)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_field_display_name.py:43 (test_display_name_overrides_attribute_name)`, `test/krrood_test/test_eql/test_verbalization/test_field_display_name.py:52 (test_absent_display_name_keeps_attribute_name)`, `test/krrood_test/test_eql/test_verbalization/test_field_display_name.py:60 (test_explicit_text_override_wins_over_display_name)`

#### `RoleFragment._display_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L191-L201`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L191-L201) (11 LOC)

```python
@staticmethod
def _display_name(*, owner: type | None, attribute_name: str) -> str
```

**Explanation:** *attribute_name*, else *attribute_name* unchanged.

**Parameters:**
- `owner`: `type | None`
- `attribute_name`: `str`

**Returns:** `str` — the field's registered display name when *owner* declares one for

**Implementation Details:**
- Key calls: `GrammarMetadata.of_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:175 (RoleFragment.for_attribute)`

#### `RoleFragment.for_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L204-L235`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L204-L235) (32 LOC)

```python
@classmethod
def for_type(cls, *, type_: Any, number: GrammaticalNumber=GrammaticalNumber.SINGULAR, text: str | None=None) -> RoleFragment
```

**Explanation:** Factory classmethod building a `SemanticRole.VARIABLE` `RoleFragment` representing a Python type `type_` as a noun (e.g., `'Robot'`). Uses explicit `text`, `type_noun(type_)` for real classes, or `str(type_)` for non-class typing generics, attaching `SourceReference.for_type(type_=type_)` only when `isinstance(type_, type)`.

**Contract (Docstring):** Build a fragment for a type rendered as a noun (*"Robot"*), with the `VARIABLE` role.

>>> RoleFragment.for_type(type_=Robot).text
'Robot'

**Parameters:**
- `type_`: `Any` — The class to name; linked to its source when it is a class (a non-class — a typing generic or unknown — yields no link).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — Grammatical-number feature.
- `text`: `str | None` = `None` — Surface word override; defaults to the class `__name__`.

**Returns:** `RoleFragment` — A fragment with the `VARIABLE` role.

**Implementation Details:**
- Key calls: `cls`, `type_noun`, `str`, `SourceReference.for_type`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:269 (RoleFragment.for_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:626 (_relation_target)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:145 (InstantiatedAssembler._field_reference)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:629 (QueryAssembler._group_label)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:99 (VariableRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:97 (VariableRule.build)` (+5 more)

#### `RoleFragment.for_literal`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L238-L249`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L238-L249) (12 LOC)

```python
@classmethod
def for_literal(cls, *, value: Any) -> RoleFragment
```

**Explanation:** Build a fragment for a literal value (*42*, *"hello"*, an enum member), with the `LITERAL`
role; the surface text is the shared value lexicalisation.

>>> RoleFragment.for_literal(value=42).text
'42'

**Parameters:**
- `value`: `Any` — The Python value to render.

**Returns:** `RoleFragment` — A fragment with the `LITERAL` role.

**Implementation Details:**
- Key calls: `cls`, `value_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:271 (RoleFragment.for_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:136 (VariableRule._domain_choice)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:189 (LiteralRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:211 (LiteralRule._concrete_object)`

#### `RoleFragment.for_value`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L252-L272`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L252-L272) (21 LOC)

```python
@classmethod
def for_value(cls, *, value: Any) -> RoleFragment
```

**Explanation:** Render an arbitrary Python value to a fragment, picking the right kind automatically: a
class becomes a source-linked type reference (`for_type`, *"Robot"* linked to its
definition), anything else a plain literal (`for_literal`, *"42"*).

Use this — rather than choosing `for_type` or `for_literal` yourself — when the
value's kind is not known statically, i.e. when rendering the elements of a listing that may
hold either types or literals (`…vocabulary.parts_of_speech.DisjunctivePhrase` /
`…vocabulary.parts_of_speech.OneOf`). Prefer `for_literal` directly when the
value is always a literal.

>>> RoleFragment.for_value(value=int).text
'Integer'
>>> RoleFragment.for_value(value=42).text
'42'

**Parameters:**
- `value`: `Any`

**Returns:** `RoleFragment` — Returns `cls.for_type(type_=value) if isinstance(value, type) else cls.for_literal(value=value)`.

**Implementation Details:**
- Key calls: `isinstance`, `cls.for_type`, `cls.for_literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:264 (OneOf.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:320 (DisjunctivePhrase.as_fragment)`

#### `RoleFragment.for_operator`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L275-L285`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L275-L285) (11 LOC)

```python
@classmethod
def for_operator(cls, *, label: str) -> RoleFragment
```

**Explanation:** Build a fragment for an operator or copula (no source link).

>>> RoleFragment.for_operator(label="greater than").text
'greater than'

**Parameters:**
- `label`: `str` — Display text (e.g. `"is"`, `"not"`, `"greater than"`).

**Returns:** `RoleFragment` — A fragment with the `OPERATOR` role.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:448 (comparator_operator)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:464 (_operator_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:1040 (copula_with)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:1072 (predicative_operator)`

### Class `IndefiniteArticle`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L292-L296`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L292-L296) | **Bases:** `WordFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 5 test

The indefinite article, whose surface the morphology pass makes agree with the sound
of the word after it (*"a Robot"*, *"an hour"*).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VerbFormFragment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L300-L309`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L300-L309) | **Bases:** `RoleFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 4 test

A `VERB` leaf whose text is any form of the verb (*"connects"*), as read off a name;
the morphology pass reduces it to its lemma before inflecting it like any verb leaf.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `role` | `SemanticRole` | `SemanticRole.VERB` | Always the verb role. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CollectionElementNoun`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L313-L317`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L313-L317) | **Bases:** `RoleFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 4 test

A noun naming one element of a collection, whose text is the collection's name
(*"tasks"*); the morphology pass singularizes it (*"task"*) before realizing its number.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CardinalNumber`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L321-L329`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L321-L329) | **Bases:** `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 4 test

A count, realized by the morphology pass as its English cardinal word (*"seven"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `count` | `int` | *(required)* | The number counted. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IndexOrdinal`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L333-L343`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L333-L343) | **Bases:** `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 5 test

A position in a sequence, realized by the morphology pass as its English ordinal
phrase (*"first"*, *"last"*, *"second to last"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `index` | `int` | *(required)* | The position as a sequence index: counted from the start when non-negative, from the end when negative. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PhraseFragment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L350-L357`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L350-L357) | **Bases:** `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

An inline sequence of fragments joined by a separator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parts` | `list[VerbalizationFragment]` | *(required)* | Ordered list of child fragments. |
| `separator` | `Separator` | `Separator.SPACE` | Separator inserted between adjacent parts. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Clause`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L361-L370`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L361-L370) | **Bases:** `PhraseFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 0 test

A subject-led predicate clause — *"<subject> <verb/copula> …"* — built from typed
part-of-speech constituents.

Marking the clause (rather than inferring it from its parts) lets coreference recognise the
leading constituent as the clause's grammatical subject: when that subject is the current
discourse subject it pronominalises (*"it"* / *"they"*) and the finite verb or copula agrees
with it (*"is"* → *"are"*, *"works"* → *"work"*). A plain `PhraseFragment` carries no
such promise about its first part.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NounPhrase`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L374-L436`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L374-L436) | **Bases:** `HasNumber`, `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 48 prod, 50 test

A noun-phrase specification (a determiner phrase) — the grammatical features of a noun
phrase, *not* its surface determiner.

The determiner is chosen later from its definiteness and number, so that decision lives in
exactly one place.

Reference: :cite:t:`gatt2009simplenlg` — `NPPhraseSpec`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `head` | `VerbalizationFragment` | *(required)* | The noun leaf or sub-phrase the determiner attaches to. |
| `additional_heads` | `list[VerbalizationFragment]` | `field(default_factory=list)` | Further disjunctive alternatives to `head`, each joined with *"or"* and given its own indefinite article from its own phonology (*"a Body or a Region"*). Empty for an ordinary single-headed noun phrase. |
| `definiteness` | `Definiteness` | `Definiteness.INDEFINITE` | Determiner-system feature — selects *"a/an"* / *"the"* / no determiner. |
| `modifiers` | `list[VerbalizationFragment]` | `field(default_factory=list)` | Post-modifiers following the head (e.g. *"of the Root"*, *"where … such that …"*). |
| `modifier_separator` | `Separator` | `Separator.SPACE` | Separator between the determiner-and-head group and the modifiers.  Default `Separator.SPACE` (*"drawers of Cabinets"*); `Separator.NONE` lets an appositive clause attach without a spurious space (*"a Robot, where …"*). |
| `referent_id` | `uuid.UUID \| None` | `None` | When set, this noun phrase is a referring expression for that entity, and its definiteness holds the first-mention form. |
| `subject_of_modifiers` | `bool` | `True` | Whether this referring noun phrase is the discourse subject *of its own modifiers* — true for an entity with restrictive modifiers (*"a Robot whose battery exceeds its threshold"*), false for a quantity whose modifiers are a complement rooted elsewhere (*"the sum of the amount of its revenue"* — the complement keeps the outer subject, so it must not be re-scoped to the sum). |
| `pre_head` | `VerbalizationFragment \| None` | `None` | A qualifier placed between the determiner and the head (*"the [first two] Robots"*), e.g. a `limit` ranking phrase. Pre-nominal, so distinct from the post-nominal `modifiers`. |
| `relative_clause` | `bool` | `False` | `True` when the `modifiers` form a relative clause (*"to which its primary is assigned"*). Read by the coreference pass to decide whether the clause needs comma-framing on repeat mention — see `…rendering.coreference_processor.CoreferenceProcessor._distinguished`. |
| `alternative` | `bool` | `False` | `True` when this noun phrase is the second of a same-noun *pair* of distinct referents — the determiner realises the fused indefinite *"another"* on first mention and *"the other"* on repeat mention. Mutually exclusive with `ordinal`. Unlike `pre_head`, this survives coreference reduction (`…rendering.coreference_processor.CoreferenceProcessor._reduced`) — it is part of the referent's identity, not a descriptive qualifier. |
| `ordinal` | `int \| None` | `None` | When set, this noun phrase is one of ≥ 3 same-noun distinct referents, and the value is its position in the group, counting the first member as 1 — realised as an ordinal word in the pre-head slot (*"a second Robot"*, later *"the second Robot"*). Mutually exclusive with `alternative`; `None` for the first member of any group. Like `alternative`, this survives coreference reduction. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PossessiveChain`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L440-L460`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L440-L460) | **Bases:** `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 5 test

A navigation chain whose pronominal-vs-possessive surface form is decided by coreference
(e.g. *"the amount of its amount_details"* vs. *"the amount of the amount_details of the
BankTransaction"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parts` | `list[PathStep]` | *(required)* | The chain's navigation path (`PathStep` hops), innermost-last. |
| `root_fragment` | `VerbalizationFragment` | *(required)* | The referring noun phrase for the chain root. |
| `root_referent_id` | `uuid.UUID \| None` | `None` | The root variable's referent id — the chain pronominalises only when this is the current subject (and the root is not a numbered label). |
| `node_id` | `uuid.UUID \| None` | `None` | The chain's own terminal node id. When the chain is a query's selected / measured quantity, a later mention of that same quantity (a WHERE on the very attribute being aggregated) reduces to a bare *"the <attribute>"* instead of repeating the whole possessive. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OwnedAttributes`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L464-L479`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L464-L479) | **Bases:** `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

One or more attributes bound to an owner, whose possessive-vs-genitive surface coreference
decides — *"its x, y, and z"* when the owner is the current discourse subject, else the genitive
*"the x, y, and z of <owner>"*. Lets a caller name an owner's attributes without itself choosing
the pronoun (which is the coreference pass's concern).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attributes` | `VerbalizationFragment` | *(required)* | The possessed attribute(s), pre-joined (*"x, y, and z"*). |
| `owner_fragment` | `VerbalizationFragment` | *(required)* | The referring phrase for the owner, rendered by the normal recursion; used in the genitive (non-subject) branch (*"… of the position"* / *"… of its position"*). |
| `owner_referent_id` | `uuid.UUID \| None` | `None` | The owner's referent id — the surface pronominalises only when this is the current subject (and the owner is not a numbered label). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BlockFragment`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:L483-L502`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py#L483-L502) | **Bases:** `VerbalizationFragment` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 23 prod, 32 test

A named structural block with an optional header and a list of sub-items.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `header` | `VerbalizationFragment \| None` | *(required)* | Optional lead fragment (e.g. `"Find Robot"` or `"If"`). |
| `items` | `list[VerbalizationFragment]` | `field(default_factory=list)` | Ordered list of sub-item fragments. |
| `conjunction` | `VerbalizationFragment \| None` | `None` | When set, the items are coordinated by this conjunction: paragraph rendering joins them Oxford-style (*"a, b, and c"*) and hierarchical rendering prefixes the last bullet with it (*"… and c"*). `None` ⇒ the items are an uncoordinated list (comma-joined / plain bullets). |
| `bulleted_header` | `bool` | `False` | When this block is itself a list item, `True` renders its header *as a bullet* (a list entry that owns a nested sub-list — e.g. an inference antecedent), while `False` renders the header as a plain label above its items (e.g. a *"whose"* / *"given that"* section). |

*No methods defined directly on this class (pure data/enum/marker class).*
