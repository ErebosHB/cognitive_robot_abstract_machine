[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.natural_language`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/natural_language.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/natural_language.py) (36 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `NaturalLanguageDescription` and `NaturalLanguageWithTypeDescription` (also mixing in `IsGraspable`) to attach free-form and typed natural-language descriptions (such as Sage10k object descriptions) to `HasRootBody` annotations.

> **Module docstring:** Annotations that describe a body in natural language.

## Contents

- **Classes:** [`NaturalLanguageDescription`](#class-naturallanguagedescription) (0 methods), [`NaturalLanguageWithTypeDescription`](#class-naturallanguagewithtypedescription) (0 methods)

## Classes

### Class `NaturalLanguageDescription`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/natural_language.py:L14-L22`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/natural_language.py#L14-L22) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 2 test

Annotation for descriptions of the root in natural language.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `str` | `field(kw_only=True)` | The natural language description of root entity. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NaturalLanguageWithTypeDescription`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/natural_language.py:L26-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/natural_language.py#L26-L36) | **Bases:** `NaturalLanguageDescription`, `IsGraspable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 30 prod, 10 test

A natural language description of a Sage10k object including the type information of the object.

Graspable, since a typed description stands for an object a robot may pick up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_description` | `str \| None` | `field(default=None)` | The cleaned description of the type of the object. |

*No methods defined directly on this class (pure data/enum/marker class).*
