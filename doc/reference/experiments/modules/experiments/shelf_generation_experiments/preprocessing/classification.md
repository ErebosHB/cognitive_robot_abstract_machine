[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.shelf_generation_experiments.preprocessing.classification`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py) (418 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 3 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides ordered keyword-matching classifiers (`ClassificationRule`, `ObjectTypeClassifier`, `ShelfMembershipClassifier`) that map tens of thousands of raw, instance-specific Sage10k `object_type` strings into generalized `ObjectType` categories (prioritizing furniture/surface categories before small items) and gate which furniture pieces qualify as shelf-like storage containers.

## Contents

- **Classes:** [`ClassificationRule`](#class-classificationrule) (0 methods), [`ObjectTypeClassifier`](#class-objecttypeclassifier) (1 methods), [`ShelfMembershipClassifier`](#class-shelfmembershipclassifier) (1 methods)

## Classes

### Class `ClassificationRule`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py:L10-L25`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py#L10-L25) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 50 prod, 2 test

Maps one `ObjectType` category onto the keywords that identify it in a raw
sage10k `object_type` string.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_type` | `ObjectType` | *(required)* | The category this rule's keywords identify. |
| `keywords` | `tuple[str, ...]` | *(required)* | Substrings that, when found in a normalized raw type string, identify `object_type`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectTypeClassifier`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py:L29-L372`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py#L29-L372) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 10 test

Maps the free-form, near-instance-specific `object_type` strings found in the raw
sage10k dataset (e.g. `"book2"`, `"bookchair8eba7fdc"`) onto the generalized
`ObjectType` categories.

Matching is a case-insensitive, ordered keyword lookup: the raw string is tested
against each rule's keywords in turn, and the first rule with a matching keyword
wins. Furniture/surface categories (shelf, table, desk, ...) are checked before
small-item categories, since the dataset frequently names an item together with the
furniture it sits on (e.g. `"bookshelf"`, `"candletable"`) and the furniture is
usually the more useful category for scene- layout purposes. This is a best-effort
heuristic, not a guaranteed- correct classification -- raw strings that combine two
plausible categories in an unusual order may be mapped to the "wrong" one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rules` | `tuple[ClassificationRule, ...]` | `(ClassificationRule(ObjectType.WORKBENCH, ('workbench',)), ClassificationRule(ObjectType.DISPLAYCASE, ('displaycase', 'showcase')), ClassificationRule(ObjectType.WARDROBE, ('wardrobe', 'closet')), ClassificationRule(ObjectType.DRESSER, ('dresser',)), ClassificationRule(ObjectType.LOCKER, ('locker',)), ClassificationRule(ObjectType.PANTRY, ('pantry',)), ClassificationRule(ObjectType.VANITY, ('vanity',)), ClassificationRule(ObjectType.NIGHTSTAND, ('nightstand',)), ClassificationRule(ObjectType.SIDEBOARD, ('sideboard', 'console', 'credenza')), ClassificationRule(ObjectType.SHELF, ('shelf', 'shelv', 'rack', 'bookcase')), ClassificationRule(ObjectType.CABINET, ('cabinet',)), ClassificationRule(ObjectType.DESK, ('desk',)), ClassificationRule(ObjectType.COUNTER, ('counter', 'countertop')), ClassificationRule(ObjectType.SOFA, ('sofa', 'couch')), ClassificationRule(ObjectType.BENCH, ('bench',)), ClassificationRule(ObjectType.BED, ('bed', 'crib')), ClassificationRule(ObjectType.CHAIR, ('chair', 'stool', 'armchair', 'ottoman', 'pouf', 'barstool')), ClassificationRule(ObjectType.TABLE, ('table', 'island')), ClassificationRule(ObjectType.CART, ('cart', 'trolley')), ClassificationRule(ObjectType.CRATE, ('crate', 'pallet')), ClassificationRule(ObjectType.TOOLBOX, ('toolbox',)), ClassificationRule(ObjectType.PEDESTAL, ('pedestal', 'podium', 'plinth')), ClassificationRule(ObjectType.STAND, ('stand', 'holder', 'hanger', 'easel', 'coatrack', 'clothingrack')), ClassificationRule(ObjectType.PLANT, ('plant', 'succulent', 'fern', 'cactus', 'ficus', 'orchid', 'palm', 'bamboo', 'flower', 'tree')), ClassificationRule(ObjectType.CUTTING_BOARD, ('cuttingboard', 'cutting_board')), ClassificationRule(ObjectType.DISHWASHER, ('dishwasher',)), ClassificationRule(ObjectType.REFRIGERATOR, ('fridge', 'refrigerator', 'freezer')), ClassificationRule(ObjectType.SINK, ('sink',)), ClassificationRule(ObjectType.OVEN, ('oven', 'stove')), ClassificationRule(ObjectType.MICROWAVE, ('microwave',)), ClassificationRule(ObjectType.SMALL_APPLIANCE, ('toaster', 'coffeemaker', 'kettle', 'blender')), ClassificationRule(ObjectType.DISPENSER, ('dispenser',)), ClassificationRule(ObjectType.CUTLERY, ('cutlery', 'fork', 'spoon', 'spatula', 'rollingpin')), ClassificationRule(ObjectType.KNIFE, ('knife',)), ClassificationRule(ObjectType.CUP, ('cup', 'mug', 'tumbler', 'teacup')), ClassificationRule(ObjectType.GLASS, ('glass', 'wineglass')), ClassificationRule(ObjectType.PLATE, ('plate',)), ClassificationRule(ObjectType.BOWL, ('bowl',)), ClassificationRule(ObjectType.BOTTLE, ('bottle',)), ClassificationRule(ObjectType.JAR, ('jar', 'shaker', 'spicejar')), ClassificationRule(ObjectType.UTENSIL, ('utensil',)), ClassificationRule(ObjectType.POT, ('pot', 'peppergrinder')), ClassificationRule(ObjectType.TRAY, ('tray',)), ClassificationRule(ObjectType.CHANDELIER, ('chandelier',)), ClassificationRule(ObjectType.NEON_SIGN, ('neon',)), ClassificationRule(ObjectType.CANDLE, ('candle', 'candelabra', 'candlestick', 'lantern')), ClassificationRule(ObjectType.LAMP, ('lamp',)), ClassificationRule(ObjectType.LIGHT_FIXTURE, ('light', 'sconce', 'fixture', 'pendant', 'ledstrip', 'lightstrip')), ClassificationRule(ObjectType.TELEVISION, ('tv', 'television')), ClassificationRule(ObjectType.PROJECTOR, ('projector',)), ClassificationRule(ObjectType.COMPUTER, ('computer', 'laptop')), ClassificationRule(ObjectType.KEYBOARD, ('keyboard',)), ClassificationRule(ObjectType.MOUSE, ('mouse',)), ClassificationRule(ObjectType.MONITOR, ('monitor', 'screen')), ClassificationRule(ObjectType.CAMERA, ('camera',)), ClassificationRule(ObjectType.SPEAKER, ('speaker',)), ClassificationRule(ObjectType.PHONE, ('phone', 'smartphone')), ClassificationRule(ObjectType.PRINTER, ('printer',)), ClassificationRule(ObjectType.REMOTE_CONTROL, ('remote', 'controller')), ClassificationRule(ObjectType.MIRROR, ('mirror',)), ClassificationRule(ObjectType.CLOCK, ('clock',)), ClassificationRule(ObjectType.SCULPTURE, ('sculpture', 'figurine', 'statue', 'bust', 'mannequin')), ClassificationRule(ObjectType.VASE, ('vase', 'urn', 'planter')), ClassificationRule(ObjectType.TAPESTRY, ('tapestry', 'wallhanging', 'banner', 'flag')), ClassificationRule(ObjectType.FRAME, ('frame', 'pictureframe')), ClassificationRule(ObjectType.PEGBOARD, ('pegboard',)), ClassificationRule(ObjectType.SIGN, ('sign', 'menuboard', 'whiteboard', 'blackboard', 'chart', 'map')), ClassificationRule(ObjectType.ART, ('art', 'painting', 'poster', 'print', 'picture', 'canvas', 'mural', 'decor', 'ornament', 'brassdecor', 'stainedglass', 'globe', 'seashell')), ClassificationRule(ObjectType.FOOD, ('apple', 'fig', 'pastry', 'cannedgood', 'canned', 'condiment', 'croissant', 'bakingpowder', 'flourbag', 'bread', 'herb', 'spice')), ClassificationRule(ObjectType.BOOK, ('book', 'notebook', 'magazine', 'notepad', 'tome', 'volume', 'folio', 'textbook', 'cookbook', 'hardcover', 'novel', 'codex')), ClassificationRule(ObjectType.PEN, ('pen', 'pencil', 'crayon', 'quill')), ClassificationRule(ObjectType.OFFICE_SUPPLY, ('stapler', 'paperclip', 'ruler', 'folder', 'eraser', 'tape', 'scissors', 'businesscard')), ClassificationRule(ObjectType.TOILET, ('toilet',)), ClassificationRule(ObjectType.BATHTUB, ('bathtub', 'shower')), ClassificationRule(ObjectType.TOWEL, ('towel', 'napkin')), ClassificationRule(ObjectType.PERSONAL_CARE_PRODUCT, ('soap', 'shampoo', 'lotion', 'conditioner', 'toothbrush', 'toothpaste', 'cosmetic', 'perfume', 'sanitizer', 'bodywash', 'hairproduct', 'comb', 'brush', 'diaper', 'syringe', 'medicalsupply', 'stethoscope')), ClassificationRule(ObjectType.TOOL, ('tool', 'wrench', 'hammer', 'screwdriver', 'drill', 'pliers', 'sander', 'scale', 'gauge')), ClassificationRule(ObjectType.HARDWARE, ('gear', 'wire', 'pipe', 'hook', 'outlet', 'cable', 'circuit', 'socket', 'cog', 'chip', 'sensor', 'router', 'key', 'button')), ClassificationRule(ObjectType.LADDER, ('ladder',)), ClassificationRule(ObjectType.SAFETY_EQUIPMENT, ('extinguisher', 'smokedetector', 'firealarm')), ClassificationRule(ObjectType.TRASH, ('trash', 'waste')), ClassificationRule(ObjectType.BASKET, ('basket',)), ClassificationRule(ObjectType.BIN, ('bin',)), ClassificationRule(ObjectType.BOX, ('box',)), ClassificationRule(ObjectType.BUCKET, ('bucket',)), ClassificationRule(ObjectType.CONTAINER, ('container', 'case', 'can', 'barrel', 'tub', 'trunk', 'caddy')), ClassificationRule(ObjectType.WINDOW, ('window',)), ClassificationRule(ObjectType.DOOR, ('door',)), ClassificationRule(ObjectType.FIREPLACE, ('fireplace',)), ClassificationRule(ObjectType.VENT, ('vent', 'radiator')), ClassificationRule(ObjectType.PANEL, ('panel', 'tile', 'wallpaper', 'molding', 'column', 'beam', 'arch', 'grille', 'trim')), ClassificationRule(ObjectType.PILLOW, ('pillow', 'cushion')), ClassificationRule(ObjectType.TEXTILE, ('textile', 'fabric', 'rug', 'carpet', 'blanket')), ClassificationRule(ObjectType.APPAREL, ('shoe', 'watch', 'glasses')), ClassificationRule(ObjectType.SPORTS_EQUIPMENT, ('dumbbell', 'treadmill', 'elliptical', 'kettlebell')), ClassificationRule(ObjectType.VEHICLE, ('car', 'bike', 'tire')), ClassificationRule(ObjectType.RETAIL_FIXTURE, ('cashregister', 'register', 'checkout', 'pricetag', 'coin', 'display', 'kiosk', 'station', 'booth')), ClassificationRule(ObjectType.TOY, ('toy',)), ClassificationRule(ObjectType.WASHING_MACHINE, ('washingmachine', 'washer')), ClassificationRule(ObjectType.DRYER, ('dryer',)))` | The rules tested in order against a raw type string; the first rule with a matching keyword decides the category. |

#### `ObjectTypeClassifier.classify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py:L359-L372`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py#L359-L372) (14 LOC)

```python
def classify(self, raw_type: str) -> ObjectType
```

**Explanation:** Return the `ObjectType` category whose keywords best match *raw_type*.

**Parameters:**
- `raw_type`: `str` — A raw, near-instance-specific `object_type` string from the sage10k dataset (e.g. `"book2"`).

**Returns:** `ObjectType` — The best-matching generalized category, or `ObjectType.OTHER` if no keyword matches.

**Implementation Details:**
- Key calls: `any`, `raw_type.strip().lower`, `raw_type.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:149 (PreprocessedObject.from_sage10k_object)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:205 (test_classify_maps_raw_type_to_expected_object_type)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:212 (test_classify_falls_back_to_other_for_unrecognized_type)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:220 (test_an_object_type_classifier_classifies_by_the_rules_it_is_given)`

### Class `ShelfMembershipClassifier`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py:L377-L418`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py#L377-L418) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 9 test

Decides whether a free-form furniture name from the raw sage10k dataset (e.g.
`"bookshelf2"`, `"storagecabinet"`) describes shelf-like storage furniture at
all.

Matching is a case-insensitive substring lookup against `keywords`. This
is the gate deciding which furniture enters training as a shelf -- a name outside
the keyword set answers `False` rather than being admitted as some catch-all
kind of shelf, which would let every table and chair in the dataset in.

A shelf's kind is no longer classified from its furniture name; see
`experiments.shelf_generation_experiments.shelf_schema.RelationalCircuitExperimentShelf.theme_dominant_type`,
which is derived from what is actually placed on the shelf instead.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keywords` | `tuple[str, ...]` | `('bookshelf', 'bookcase', 'book_shelf', 'book_case', 'cabinet', 'sideboard', 'console', 'credenza', 'shelf', 'shelv', 'rack')` | Keywords identifying shelf-like furniture, matched as substrings of the raw name. |

#### `ShelfMembershipClassifier.is_shelf_like`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py:L410-L418`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py#L410-L418) (9 LOC)

```python
def is_shelf_like(self, raw_type: str) -> bool
```

**Explanation:** Decide whether a raw furniture name describes shelf-like storage furniture.

**Parameters:**
- `raw_type`: `str` — The dataset's free-form name for the furniture.

**Returns:** `bool` — `True` when the name matches a modelled shelf-like keyword.

**Implementation Details:**
- Key calls: `any`, `raw_type.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:238 (ShelfContents.from_raw_objects)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:255 (test_shelf_like_furniture_is_recognized)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:273 (test_furniture_outside_the_modelled_types_is_not_classified)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:277 (test_a_shelf_membership_classifier_matches_the_keywords_it_is_given)`
