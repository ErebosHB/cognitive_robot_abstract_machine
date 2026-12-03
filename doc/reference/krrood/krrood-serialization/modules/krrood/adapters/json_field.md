[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.json_field`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_field.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_field.py) (43 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `JSONField` `StrEnum` centralizing the structural envelope keys used by `krrood-serialization`: `TYPE` (`"__json_type__"`), `IS_CLASS` (`"__is_class__"`), `COLLECTION_TYPE` (`"__collection_type__"`), `ITEMS` (`"__items__"`), `KEYS` (`"keys"`), and `VALUES` (`"values"`).

## Contents

- **Classes:** [`JSONField`](#class-jsonfield) (0 methods)

## Classes

### Class `JSONField`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/json_field.py:L4-L43`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/json_field.py#L4-L43) | **Bases:** `StrEnum` | **Class references:** 49 prod, 25 test

The keys that give the JSON of a serialized object its structure, whatever class it
was serialized from.

What a class writes about itself beyond these is its own, and belongs to the
serializer that writes it.

*No methods defined directly on this class (pure data/enum/marker class).*
