[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.vocabulary.words`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py) (257 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 10 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines the foundational typed vocabulary word dataclasses (`PlainWord`, `PunctuationWord`, `RoleWord`, `KeyWord`, `LogicalWord`, `AggregationWord`, `OperatorWord`, `PronounWord`, `OperatorPhrase`, and `VocabEnum`) that project lexicon entries into `WordFragment`/`RoleFragment` nodes with consistent `SemanticRole` and `Spacing` metadata.

## Contents

- **Classes:** [`PlainWord`](#class-plainword) (1 methods), [`PunctuationWord`](#class-punctuationword) (1 methods), [`RoleWord`](#class-roleword) (1 methods), [`KeyWord`](#class-keyword) (0 methods), [`LogicalWord`](#class-logicalword) (0 methods), [`AggregationWord`](#class-aggregationword) (0 methods), [`OperatorWord`](#class-operatorword) (0 methods), [`PronounWord`](#class-pronounword) (0 methods), [`OperatorPhrase`](#class-operatorphrase) (1 methods), [`VocabEnum`](#class-vocabenum) (2 methods)

## Classes

### Class `PlainWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L23-L39`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L23-L39) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 50 prod, 0 test

A neutral word/phrase with no semantic role.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `text` | `str` | *(required)* | The raw English text (e.g. `"of"`, `"and"`, `"the"`, `"ascending"`). |

#### `PlainWord.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L33-L39`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L33-L39) (7 LOC)

```python
def as_fragment(self) -> WordFragment
```

**Explanation:** >>> PlainWord(text="and").as_fragment().text
'and'

**Returns:** `WordFragment` — A neutral word fragment.

**Implementation Details:**
- Key calls: `WordFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 5, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.vocabulary.words.PunctuationWord.as_fragment`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:119 (PluralExistential.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:167 (CommonGroupKeyWord.build_phrase)`

### Class `PunctuationWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L43-L60`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L43-L60) | **Bases:** `PlainWord` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 0 test

A punctuation token carrying an orthographic spacing feature, so the orthography
pass drops the space adjacent to it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spacing` | `Spacing` | `Spacing.NONE` | Which side hugs its neighbour (`LEFT` for *","* / *")"*; `RIGHT` for *"("*). |

#### `PunctuationWord.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L54-L60`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L54-L60) (7 LOC)

```python
def as_fragment(self) -> WordFragment
```

**Explanation:** >>> PunctuationWord(text=",", spacing=Spacing.LEFT).as_fragment().spacing
<Spacing.LEFT: 'left'>

**Returns:** `WordFragment` — A role-less word fragment carrying this token's spacing.

**Implementation Details:**
- Key calls: `WordFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.words.PlainWord.as_fragment`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:170 (CommonGroupKeyWord.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:169 (CommonGroupKeyWord.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:303 (Aggregations.complement)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:322 (Aggregations.compact_complement)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:246 (VocabEnum.as_fragment)`

### Class `RoleWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L64-L87`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L64-L87) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 5 prod, 0 test

A word/phrase carrying a fixed semantic role.

Subclasses set `_role_` as a `ClassVar` so it never appears in `__init__`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `text` | `str` | *(required)* | The raw English text. |
| `_role_` | `ClassVar[SemanticRole]` | *(required)* | The semantic role for this word type (set by each subclass). |

#### `RoleWord.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L81-L87`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L81-L87) (7 LOC)

```python
def as_fragment(self) -> RoleFragment
```

**Explanation:** >>> KeyWord(text="Find").as_fragment().role
<SemanticRole.KEYWORD: 'keyword'>

**Returns:** `RoleFragment` — A role-tagged fragment, carrying the `_role_` its subclass declares.

**Implementation Details:**
- Key calls: `RoleFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:462 (_operator_fragment)`

### Class `KeyWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L90-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L90-L95) | **Bases:** `RoleWord` | **Class references:** 26 prod, 0 test

EQL structure keyword with the `KEYWORD` role.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LogicalWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L98-L103`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L98-L103) | **Bases:** `RoleWord` | **Class references:** 5 prod, 0 test

Logical connective with the `LOGICAL` role.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AggregationWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L107-L118`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L107-L118) | **Bases:** `RoleWord` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 9 prod, 0 test

Aggregation phrase with the `AGGREGATION` role.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_form` | `GrammaticalNumber \| None` | `GrammaticalNumber.PLURAL` | The grammatical number the child expression is rendered in (*"sum of amounts"* → plural, *"maximum of the amount"* → singular), or `None` for a childless aggregate (*"count of all"*). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OperatorWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L121-L126`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L121-L126) | **Bases:** `RoleWord` | **Class references:** 17 prod, 0 test

Comparison operator phrase with the `OPERATOR` role.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PronounWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L129-L137`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L129-L137) | **Bases:** `RoleWord` | **Class references:** 5 prod, 0 test

A coreference pronoun (e.g. *"its"*) standing in for a previously introduced
variable.

Carries the `VARIABLE` role so it is coloured like the variable it refers to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OperatorPhrase`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L141-L227`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L141-L227) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 10 prod, 0 test

All eight text variants for one comparison operator, co-located.

The three boolean flags `negated`, `compact`, and `temporal` select among the
eight fields.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `standard` | `str` | *(required)* | Default form (e.g. `"is greater than"`). |
| `compact` | `str` | *(required)* | Copula-less form used in HAVING clauses (e.g. `"greater than"`). |
| `negated` | `str` | *(required)* | Negated form (e.g. `"is not greater than"`). |
| `negated_compact` | `str` | *(required)* | Negated copula-less form (e.g. `"not greater than"`). |
| `temporal` | `str` | `''` | Temporal standard form (e.g. `"is after"`). |
| `temporal_compact` | `str` | `''` | Temporal compact form (e.g. `"after"`). |
| `temporal_negated` | `str` | `''` | Temporal negated form (e.g. `"is no later than"`). |
| `temporal_negated_compact` | `str` | `''` | Temporal negated compact form (e.g. `"no later than"`). |

#### `OperatorPhrase.select`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L189-L227`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L189-L227) (39 LOC)

```python
def select(self, *, negated: bool=False, compact: bool=False, temporal: bool=False) -> OperatorWord
```

**Explanation:** Selects the concrete `OperatorWord` surface from an `OperatorPhrase` across the 8 combinations of `(temporal, negated, compact)` via structural tuple `match`, falling back to `self.standard` whenever a specialized (e.g., temporal) string field is empty.

**Contract (Docstring):** Select the appropriate operator word for the given flag combination.

Falls back to the standard form when the corresponding temporal field is empty (e.g. for
operators without temporal variants).

>>> phrase = OperatorPhrase(standard="is greater than", compact="greater than",
...                         negated="is not greater than", negated_compact="not greater than")
>>> phrase.select().text
'is greater than'
>>> phrase.select(compact=True).text
'greater than'

**Parameters:**
- `negated`: `bool` = `False` — Use the negated variant.
- `compact`: `bool` = `False` — Use the copula-less variant (for HAVING clauses).
- `temporal`: `bool` = `False` — Use the temporal variant (for datetime comparisons).

**Returns:** `OperatorWord` — The appropriate operator word.

**Implementation Details:**
- Key calls: `OperatorWord`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:441 (comparator_operator)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:939 (Operators.select)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:64 (_bulk_load_target_table_if_enabled)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:179 (StoredObjectRow.object_daos)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:421 (StoredObjectRowHolder.part)`, `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:289 (ResultLoading._build_loading_statements)` (+1 more)
- Test references: `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:133 (wait_until_ready)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:108 (test_select_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:67 (test_concatenate_joins_the_nodes_in_order)`

### Class `VocabEnum`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L230-L257`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L230-L257) | **Bases:** `Enum` | **Class references:** 25 prod, 0 test

Enum mixin for enums whose member values are word instances.

Delegates `as_fragment()` and `text` to the dataclass stored in `.value` so
callers never write `.value` explicitly.

#### `VocabEnum.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L238-L246`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L238-L246) (9 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** >>> class Connective(VocabEnum):
...     AND = PlainWord(text="and")
>>> Connective.AND.as_fragment().text
'and'

**Returns:** `VerbalizationFragment` — The fragment representing this vocabulary item.

**Implementation Details:**
- Key calls: `self.value.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (14 sites) (cross-pkg: 0, intra-pkg: 14, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:71 (AggregationValueAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:38 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:45 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:54 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:216 (ConditionAssembler.superlative_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:582 (render_absence)` (+8 more)

#### `VocabEnum.text`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py:L249-L257`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/words.py#L249-L257) (9 LOC)

```python
@property
def text(self) -> str
```

**Explanation:** >>> class Connective(VocabEnum):
...     AND = PlainWord(text="and")
>>> Connective.AND.text
'and'

**Returns:** `str` — The raw English text of this vocabulary item.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 14, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:810 (FallbackNouns.name_of)`
