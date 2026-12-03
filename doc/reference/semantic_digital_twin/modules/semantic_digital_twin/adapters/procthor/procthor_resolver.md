[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.procthor.procthor_resolver`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py) (53 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ProcthorResolver` to match ProcTHOR object name tokens against `SemanticAnnotation` class name tokens and synonyms.

## Contents

- **Classes:** [`ProcthorResolver`](#class-procthorresolver) (1 methods)

## Classes

### Class `ProcthorResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py:L15-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py#L15-L53) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Central resolver that deterministically maps a ProcTHOR name to exactly one class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `classes` | `list[type[HasRootBody]]` | `field(default_factory=list)` |  |

#### `ProcthorResolver.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py:L22-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py#L22-L53) (32 LOC)

```python
def resolve(self, name: str) -> type[SemanticAnnotation] | None
```

**Explanation:** Maps a ProcTHOR object name string to the best-matching `SemanticAnnotation` subclass in `self.classes`. It strips digits, tokenizes on underscores, intersects tokens with each class's `class_name_tokens()` or `_synonyms`, and returns the subclass with the highest match count (or `None` if zero tokens match).

**Contract (Docstring):** Resolve a given name to a class based on the number of matching tokens with the
class name tokens or synonyms. The method preprocesses the name by removing
numbers and splitting it into tokens, and then compares these tokens with the
corresponding data in the available classes to find the best match.

**Parameters:**
- `name`: `str` — The name to resolve, represented as a string.

**Returns:** `type[SemanticAnnotation] | None` — The class with the best match to the given name, or None if no matches are found.

**Implementation Details:**
- Key calls: `len`, `sorted`, `cls.class_name_tokens().intersection`, `cls.class_name_tokens`, `cls._synonyms.intersection`, `possible_results.append`, `set`, `n.lower`, `re.sub('\\d+', '', name).split`, `re.sub`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:127 (parse_fbx_file_to_world_mapping_daos)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:386 (ProcTHORTestCase.test_procthor_views)`
