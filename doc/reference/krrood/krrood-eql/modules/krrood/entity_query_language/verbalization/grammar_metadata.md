[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar_metadata`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar_metadata.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar_metadata.py) (49 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GrammarMetadata(FieldMetadata)`, the dataclass field-metadata annotation allowing domain authors to declare per-field verbalization hints such as `display_name`, `is_identifying_field`, and explicit `BooleanPredicate` readings.

> **Module docstring:** Per-field grammar / verbalization hints.

`GrammarMetadata` is the verbalization layer's field metadata: a domain class attaches it to a
field to steer how that field is verbalized — its surface word, whether it identifies its instance,
how a boolean field reads as a predicate. It subclasses
`krrood.patterns.field_metadata.FieldMetadata` but lives here in `verbalization`, not in
`patterns`, because every hint it carries is a verbalization concern.

## Contents

- **Classes:** [`GrammarMetadata`](#class-grammarmetadata) (0 methods)

## Classes

### Class `GrammarMetadata`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar_metadata.py:L26-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar_metadata.py#L26-L49) | **Bases:** `FieldMetadata` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 12 test

Grammar / verbalization hints for a field.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `is_identifying_field` | `bool` | `False` | `True` when this field identifies its instance for verbalization (*"a specific <Type> with <field> '<value>'"*). |
| `display_name` | `str \| None` | `None` | Surface word to use for this field when verbalized, in place of its attribute name (*"beginning"* for a field named `begin`); `None` keeps the attribute name. |
| `boolean_predicate` | `BooleanPredicate \| None` | `None` | How a boolean field reads as a predicate — *"has milk"* / *"produces milk"* / *"is operational"* — overriding the default heuristic.  `None` lets the verbalizer infer the form from the attribute name's shape. |

*No methods defined directly on this class (pure data/enum/marker class).*
