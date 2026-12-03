[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.robocasa_dataset.semantics`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py) (240 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 1 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines RoboCasa semantic annotations (`PlacementArea`, `GripperExclusionZone`), category enums, and resolvers (`RoboCasaCategoryResolver`, `RoboCasaKitchenApplianceResolver`) mapping RoboCasa fixture and object categories to `SemanticAnnotation` classes.

## Contents

- **Top-Level Functions:** [`_tokenize_category`](#_tokenize_category)
- **Classes:** [`PlacementArea`](#class-placementarea) (0 methods), [`GripperExclusionZone`](#class-gripperexclusionzone) (0 methods), [`RoboCasaKitchenApplianceCategory`](#class-robocasakitchenappliancecategory) (0 methods), [`RoboCasaObjectCategory`](#class-robocasaobjectcategory) (0 methods), [`RoboCasaCategoryResolver`](#class-robocasacategoryresolver) (1 methods), [`RoboCasaKitchenApplianceResolver`](#class-robocasakitchenapplianceresolver) (0 methods), [`RoboCasaObjectResolver`](#class-robocasaobjectresolver) (0 methods)

## Top-Level Functions

### `_tokenize_category`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L117-L137`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L117-L137) (21 LOC)

```python
def _tokenize_category(category: str) -> set[str]
```

**Explanation:** Split a RoboCasa category into lower-case word tokens, handling snake_case object
categories (for example `"coffee_machine"`), upper camel case fixture class names
(for example `"HingeCabinet"`), and plain single-case words (for example
`"MICROWAVE"` or `"sink"`).

**Parameters:**
- `category`: `str` — The category string or class name to tokenize.

**Returns:** `set[str]` — The set of lower-case word tokens.

**Implementation Details:**
- Key calls: `category.split`, `part.isupper`, `part.islower`, `tokens.add`, `part.lower`, `tokens.update`, `token.lower`, `camel_case_split`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:170 (RoboCasaCategoryResolver.resolve)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:178 (RoboCasaCategoryResolver.resolve)`

## Classes

### Class `PlacementArea`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L44-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L44-L53) | **Bases:** `HasRootRegion` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 2 test

A region a specific object may be placed within or on, as resolved by a RoboCasa
placement sampler rather than reconstructed from a task's source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `placed_object` | `Body` | `field(kw_only=True)` | The body this area was resolved for. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GripperExclusionZone`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L57-L70`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L57-L70) | **Bases:** `HasRootRegion` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 2 test

A region a RoboCasa task's success condition requires the gripper to stay outside
of.

The admissible region a task actually describes is this zone's complement, not the
zone itself: what a success condition states directly is the excluded volume, and
the space the gripper may occupy is everything else in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `excluded_object` | `Body` | `field(kw_only=True)` | The body this exclusion zone keeps the gripper away from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoboCasaKitchenApplianceCategory`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L73-L90`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L73-L90) | **Bases:** `StrEnum` | **Class references:** 18 prod, 5 test

RoboCasa fixture categories that this adapter knows how to map to a
SemanticAnnotation subclass.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoboCasaObjectCategory`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L93-L114`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L93-L114) | **Bases:** `StrEnum` | **Class references:** 26 prod, 5 test

RoboCasa object categories that this adapter knows how to map to a
SemanticAnnotation subclass.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoboCasaCategoryResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L141-L184`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L141-L184) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Maps a RoboCasa category (a fixture Python class name or an object category string) to the
matching SemanticAnnotation subclass already defined in the digital twin, by token-subset
matching: a registered category matches if all of its word tokens appear in the given
category's tokens. This lets a compound RoboCasa fixture class name such as `"HingeCabinet"`
still match a shorter registered category such as `"cabinet"`. When more than one registered
category matches, the one with the most tokens (the most specific match) wins.

Categories with no matching registered category resolve to `None`; callers should fall back to
a generic annotation (for example `semantic_digital_twin.semantic_annotations.natural_language.NaturalLanguageWithTypeDescription`)
for those.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category_to_annotation_class` | `ClassVar[dict[str, type[HasRootBody]]]` | *(required)* | Lookup table from registered RoboCasa category to the matching SemanticAnnotation subclass. |

#### `RoboCasaCategoryResolver.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L161-L184`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L161-L184) (24 LOC)

```python
def resolve(self, category: str) -> type[HasRootBody] | None
```

**Explanation:** Resolve a RoboCasa category to the matching SemanticAnnotation subclass.

**Parameters:**
- `category`: `str` — The RoboCasa category, for example `"cabinet"`, `"HingeCabinet"`, or `"coffee_machine"`.

**Returns:** `type[HasRootBody] | None` — The most specific matching SemanticAnnotation subclass, or None if no registered category matches.

**Implementation Details:**
- Key calls: `self.category_to_annotation_class.items`, `_tokenize_category`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 9)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:592 (RoboCasaDatasetLoader._find_configured_appliance)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:703 (RoboCasaDatasetLoader._attach_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:701 (RoboCasaDatasetLoader._attach_semantic_annotation)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:38 (test_kitchen_appliance_resolver_resolves_known_category)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:39 (test_kitchen_appliance_resolver_resolves_known_category)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:44 (test_kitchen_appliance_resolver_returns_none_for_unknown_category)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:49 (test_kitchen_appliance_resolver_resolves_compound_class_name)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:50 (test_kitchen_appliance_resolver_resolves_compound_class_name)` (+4 more)

### Class `RoboCasaKitchenApplianceResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L188-L210`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L188-L210) | **Bases:** `RoboCasaCategoryResolver` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 5 test

Resolves RoboCasa fixture categories (the module names under
`robocasa.models.fixtures`, or the fixture's Python class name) to the matching
SemanticAnnotation subclass.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category_to_annotation_class` | `ClassVar[dict[RoboCasaKitchenApplianceCategory, type[HasRootBody]]]` | `{RoboCasaKitchenApplianceCategory.CABINET: Cabinet, RoboCasaKitchenApplianceCategory.DRAWER: Drawer, RoboCasaKitchenApplianceCategory.FRIDGE: Fridge, RoboCasaKitchenApplianceCategory.MICROWAVE: Microwave, RoboCasaKitchenApplianceCategory.OVEN: Oven, RoboCasaKitchenApplianceCategory.DISHWASHER: Dishwasher, RoboCasaKitchenApplianceCategory.HOOD: Hood, RoboCasaKitchenApplianceCategory.COUNTER: CounterTop, RoboCasaKitchenApplianceCategory.SINK: Sink, RoboCasaKitchenApplianceCategory.STOVE: Cooktop, RoboCasaKitchenApplianceCategory.TOASTER: Toaster, RoboCasaKitchenApplianceCategory.COFFEE_MACHINE: CoffeeMachine}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoboCasaObjectResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:L214-L240`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py#L214-L240) | **Bases:** `RoboCasaCategoryResolver` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

Resolves RoboCasa object categories (the keys of
`robocasa.models.objects.kitchen_objects.OBJ_CATEGORIES`) to the matching
SemanticAnnotation subclass.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `category_to_annotation_class` | `ClassVar[dict[RoboCasaObjectCategory, type[HasRootBody]]]` | `{RoboCasaObjectCategory.APPLE: Apple, RoboCasaObjectCategory.BANANA: Banana, RoboCasaObjectCategory.ORANGE: Orange, RoboCasaObjectCategory.TOMATO: Tomato, RoboCasaObjectCategory.LETTUCE: Lettuce, RoboCasaObjectCategory.CARROT: Carrot, RoboCasaObjectCategory.POTATO: Potato, RoboCasaObjectCategory.BOTTLE: Bottle, RoboCasaObjectCategory.CUP: Cup, RoboCasaObjectCategory.MUG: Mug, RoboCasaObjectCategory.BOWL: Bowl, RoboCasaObjectCategory.PLATE: Plate, RoboCasaObjectCategory.PAN: Pan, RoboCasaObjectCategory.POT: Pot, RoboCasaObjectCategory.KETTLE: Kettle, RoboCasaObjectCategory.BREAD: Bread}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
