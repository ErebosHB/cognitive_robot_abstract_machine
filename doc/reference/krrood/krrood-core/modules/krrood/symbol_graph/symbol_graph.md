[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.symbol_graph.symbol_graph`

- **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py) (586 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 6 classes, 0 top-level functions, 41 total functions/methods (37 active, 0 test-only, 4 unreferenced)

## Overview

Implements CRAM's process-wide symbolic object and relation registry (`Symbol`, `WrappedInstance`, `PredicateClassRelation`, `SymbolGraph(metaclass=SingletonMeta)`, `GraphType`, and `GarbageCollectionPause`). Every `Symbol` subclass with `_cache_instances_=True` automatically registers new instances as weak-referenced `WrappedInstance` nodes in `SymbolGraph._instance_graph` (`rustworkx.PyDiGraph`), indexed by `id(instance)` and concrete class for fast type-hierarchy queries (`get_instances_of_type`), directed relation tracking (`add_relation`, incoming/outgoing traversals), `ClassDiagram` introspection, and Graphviz `.dot` export.

> **Module docstring:** The symbol graph: every live instance of a `Symbol` subclass and the relations
between them.

## Contents

- **Classes:** [`GraphType`](#class-graphtype) (0 methods), [`Symbol`](#class-symbol) (2 methods), [`PredicateClassRelation`](#class-predicateclassrelation) (6 methods), [`WrappedInstance`](#class-wrappedinstance) (6 methods), [`SymbolGraph`](#class-symbolgraph) (25 methods), [`GarbageCollectionPause`](#class-garbagecollectionpause) (2 methods)

## Classes

### Class `GraphType`

**Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L42-L54`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L42-L54) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

Graph type for symbol graphs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Symbol`

**Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L58-L92`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L58-L92) | **Bases:** `DataclassFieldDescriptorOwner` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 34 prod, 50 test

Base class for things that can be cached in the symbol graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_cache_instances_` | `ClassVar[bool]` | `True` | Whether instances of this class should be cached or not in the symbol graph. |
| `_inference_explanation_` | `InferenceExplanation \| None` | `field(default=None, init=False, repr=False, compare=False)` | If this symbol was inferred, this field can contain an explanation of how it was inferred. |
| `_persist_instance_` | `bool` | `field(default=True, repr=False, compare=False)` | Whether the symbol graph holds this instance, where its class caches instances. `False` builds an object that exists only where it is used, such as in a state. |

#### `Symbol.__new__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L77-L85`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L77-L85) (9 LOC)

```python
def __new__(cls, *args, **kwargs)
```

**Explanation:** Updates the cache with the given instance of a symbolic type, unless it is built
with `_persist_instance_=False`.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** Returns `instance`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `kwargs.get`, `SymbolGraph().add_node`, `SymbolGraph`, `WrappedInstance`, `super().__new__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 18, tests: 12)
- Overridden by: `krrood.entity_query_language.predicate.SymbolicCallable.__new__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:250 (SymbolicCallable.__new__)`
- Test references: `test/living_worlds.py:208 (LivingWorlds.create_and_record)`, `test/robokudo_test/test_camera_interface_observation.py:516 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:547 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:588 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:628 (test_rgbd_reader_stores_camera_observation)` (+7 more)

#### `Symbol.__getnewargs_ex__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L87-L92`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L87-L92) (6 LOC)

```python
def __getnewargs_ex__(self) -> tuple[tuple[Any, ...], dict[str, Any]]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[tuple[Any, ...], dict[str, Any]]` — The arguments a copy or an unpickled instance is created with, which keep it out of the symbol graph where this instance is kept out of it.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `PredicateClassRelation`

**Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L99-L149`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L99-L149) | **Bases:** `Generic[TSymbol]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 19 prod, 0 test

Edge data representing a predicate-based relation between two wrapped instances.

The relation carries a flag indicating whether it was inferred or added directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `WrappedInstance[TSymbol]` | *(required)* | The source of the predicate |
| `target` | `WrappedInstance` | *(required)* | The target of the predicate |
| `wrapped_field` | `WrappedField` | *(required)* | The dataclass field in the source class that represents this relation with the target. |
| `inferred` | `bool` | `False` | Whether it was inferred or not. |

#### `PredicateClassRelation.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L123-L125`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L123-L125) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Normalizes `self.source` and `self.target` during dataclass initialization by passing both through `SymbolGraph().ensure_wrapped_instance(...)`. This allows callers to construct a `PredicateClassRelation` with raw `Symbol` instances or already-wrapped `WrappedInstance` nodes interchangeably while guaranteeing both endpoints exist as nodes in the singleton `SymbolGraph`.

**Implementation Details:**
- Mutates state: `self.source`, `self.target`
- Key calls: `SymbolGraph().ensure_wrapped_instance`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PredicateClassRelation.add_to_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L127-L133`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L127-L133) (7 LOC)

```python
def add_to_graph(self) -> bool
```

**Explanation:** Add the relation to the graph.

**Returns:** `bool` — True if the relation was newly added, False if it already existed.

**Implementation Details:**
- Key calls: `SymbolGraph().add_relation`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:213 (PropertyDescriptorRelation.add_to_graph_and_apply_implications)`

#### `PredicateClassRelation.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L135-L137`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L135-L137) (3 LOC)

```python
def __str__(self)
```

**Explanation:** Return the predicate type name for labeling the edge.

**Returns:** Returns `self.__class__.__name__`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PredicateClassRelation.color`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L140-L141`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L140-L141) (2 LOC)

```python
@property
def color(self) -> str
```

**Explanation:** Property returning the Graphviz edge color string (`"red"` when `self.inferred` is `True`, otherwise `"black"`) to visually distinguish inferred relations from directly constructed ones during DOT graph rendering; currently `UNREFERENCED` by static call analysis because DOT formatting reads it dynamically via node/edge attribute callbacks.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PredicateClassRelation.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L143-L146`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L143-L146) (4 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a relation edge by the tuple `(self.__class__, self.source.index, self.wrapped_field, self.target.index)` so duplicate predicate edges between the same source/target graph indices over the same `WrappedField` hash identically in sets and dictionaries.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PredicateClassRelation.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L148-L149`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L148-L149) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `PredicateClassRelation` instances for equality by comparing `hash(self) == hash(other)`, equating relations that share the same concrete relation class, source node index, `WrappedField`, and target node index.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `WrappedInstance`

**Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L153-L219`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L153-L219) | **Bases:** `Generic[TSymbol]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 35 prod, 0 test

A node wrapper around a concrete Symbol instance used in the instance graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `InitVar[TSymbol]` | *(required)* | The instance to wrap. Only passed as initialization variable. |
| `instance_reference` | `weakref.ReferenceType[TSymbol]` | `field(init=False, default=None)` | A weak reference to the symbol instance this wraps. |
| `index` | `int \| None` | `field(init=False, default=None)` | Index in the instance graph of the symbol graph that manages this object. |
| `symbol_graph` | `SymbolGraph \| None` | `field(init=False, hash=False, default=None, repr=False)` | The symbol graph that manages this object. |
| `inferred` | `bool` | `False` | Rather is instance was inferred or constructed. |
| `instance_type` | `type[Symbol]` | `field(init=False, default=None)` | The type of the instance. This is needed to clean it up from the cache after the instance reference died. |

#### `WrappedInstance.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L191-L193`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L191-L193) (3 LOC)

```python
def __post_init__(self, instance: TSymbol)
```

**Explanation:** Captures the `InitVar` `instance` as a weak reference (`self.instance_reference = weakref.ref(instance)`) and caches its concrete runtime class in `self.instance_type = type(instance)`. Storing `instance_type` separately ensures `SymbolGraph.remove_node` can still clean up `_class_to_wrapped_instances[instance_type]` after the weakly held `Symbol` has been garbage-collected.

**Parameters:**
- `instance`: `TSymbol`

**Implementation Details:**
- Mutates state: `self.instance_reference`, `self.instance_type`
- Key calls: `type`, `weakref.ref`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedInstance.instance`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L196-L200`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L196-L200) (5 LOC)

```python
@property
def instance(self) -> TSymbol | None
```

**Explanation:** Read-only property returning `self.instance_reference()`.

**Returns:** `TSymbol | None` — The symbol that is referenced to. Can return None if this symbol is garbage collected already.

**Implementation Details:**
- Key calls: `self.instance_reference`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (17 sites) (cross-pkg: 0, intra-pkg: 17, dynamic: 19, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:205 (WrappedInstance.name)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:213 (WrappedInstance.__eq__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:214 (WrappedInstance.__eq__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:219 (WrappedInstance.__hash__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:318 (SymbolGraph.add_node)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:329 (SymbolGraph.remove_node)` (+11 more)
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:76 (test_unfamiliar_instance_raises_unfamiliar_instance_error)`, `test/krrood_test/test_eql/test_meta_queries.py:179 (test_cabinet_drawer_values_are_in_cabinet)`

#### `WrappedInstance.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L203-L205`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L203-L205) (3 LOC)

```python
@property
def name(self)
```

**Explanation:** Return a unique display name composed of class name and node index.

**Returns:** Returns `self.instance.__class__.__name__ + str(self.index)`.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:533 (PropertyDescriptorRelation.statement)`
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:165 (test_an_explanation_shows_a_fact_above_the_facts_it_was_inferred_from)`

#### `WrappedInstance.color`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L208-L209`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L208-L209) (2 LOC)

```python
@property
def color(self) -> str
```

**Explanation:** Property returning `"red"` if `self.inferred` is `True` or `"black"` otherwise for Graphviz node styling in `SymbolGraph.to_dot()`; marked `UNREFERENCED` statically because it is accessed dynamically by Graphviz attribute formatters.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedInstance.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L211-L216`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L211-L216) (6 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `WrappedInstance` wrappers by delegating equality to `self.instance == other.instance` when both weak references are still alive, returning `False` if either underlying `Symbol` has already been garbage-collected.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedInstance.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L218-L219`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L218-L219) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Returns `id(self.instance)` so live `WrappedInstance` nodes hash by the identity of their wrapped `Symbol` object rather than mutable field values.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SymbolGraph`

**Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L223-L559`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L223-L559) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 41 prod, 44 test

A singleton combination of a class and instance diagram.
This class tracks the life cycles `Symbol` instance created in the python process.
Furthermore, relations between instances are also tracked.

Relations are represented as edges where each edge has a relation object attached to it. The relation object
contains also the Predicate object that represents the relation.

The construction of this object will do nothing if a singleton instance of this already exists.
Make sure to call `clear()` before constructing this object if you want a new one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_class_diagram` | `ClassDiagram` | `field(default=None)` | The class diagram of all registered classes. |
| `_instance_graph` | `PyDiGraph[WrappedInstance, PredicateClassRelation]` | `field(default_factory=PyDiGraph, init=False)` | A directed graph that stores all instances of included classes and how they relate to each other. |
| `_instance_index` | `dict[int, WrappedInstance]` | `field(default_factory=dict, init=False, repr=False)` | Dictionary that maps the ids of objects to wrapped instances. Used for faster access when only the WrappedInstance.instance is available. |
| `_class_to_wrapped_instances` | `defaultdict[type, dict[int, WrappedInstance]]` | `field(init=False, default_factory=lambda: defaultdict(dict))` | The wrapped instances of each type, by their node index, in the order they were added.  This enables quick behavior similar to selecting everything from an entire table in SQL. |
| `_relation_index` | `dict[WrappedField, set[tuple[int, int]]]` | `field(default_factory=dict, init=False, repr=False)` |  |
| `packages` | `list[str]` | `field(default_factory=list, kw_only=True)` | List of packages to include in the symbol graph. |

#### `SymbolGraph.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L274-L276`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L274-L276) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Lazily populates `self._class_diagram` by calling `self._build_class_diagram()` whenever no explicit `ClassDiagram` was supplied at singleton construction time, introspecting all loaded `Symbol` subclasses filtered by `self.packages` with `DescriptorAwareIntrospector`.

**Implementation Details:**
- Mutates state: `self._class_diagram`
- Key calls: `self._build_class_diagram`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolGraph._collect_symbol_classes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L278-L295`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L278-L295) (18 LOC)

```python
def _collect_symbol_classes(self) -> list[type]
```

**Explanation:** Collect the `Symbol` subclasses that belong in the class diagram, honouring the
configured package filter.

**Returns:** `list[type]` — Returns `[cls for cls in recursive_subclasses(Symbol) if hasattr(cls, '__module__') and cls.__module__ in sys.modules and (not self.packages or any((cls.__module__.startswith(pkg_name) for `.

**Implementation Details:**
- Key calls: `recursive_subclasses`, `hasattr`, `any`, `cls.__module__.startswith`, `getattr(sys.modules[cls.__module__], '__file__', '').endswith`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:303 (SymbolGraph._build_class_diagram)`

#### `SymbolGraph._build_class_diagram`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L297-L304`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L297-L304) (8 LOC)

```python
def _build_class_diagram(self) -> ClassDiagram
```

**Explanation:** Build a class diagram from the currently known `Symbol` subclasses.

**Returns:** `ClassDiagram` — Returns `ClassDiagram(classes=classes, introspector=DescriptorAwareIntrospector())`.

**Implementation Details:**
- Key calls: `ClassDiagram`, `DescriptorAwareIntrospector`, `self._collect_symbol_classes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:276 (SymbolGraph.__post_init__)`

#### `SymbolGraph.class_diagram`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L307-L308`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L307-L308) (2 LOC)

```python
@property
def class_diagram(self) -> ClassDiagram
```

**Explanation:** Read-only property exposing the singleton `SymbolGraph`'s underlying `ClassDiagram` (`self._class_diagram`), which captures the class hierarchy, dataclass fields, and property descriptors of all registered `Symbol` subclasses for EQL query planning, ORM introspection, and DOT visualization.

**Returns:** `ClassDiagram`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 6, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:556 (SymbolGraph.to_dot)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:552 (SymbolGraph.to_dot)`, `krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:139 (get_wrapped_class)`, `krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:136 (get_wrapped_class)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:408 (PropertyDescriptor.get_association_of_source_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:439 (PropertyDescriptor.get_superproperties_associations)`
- Test references: `test/krrood_test/test_patterns/test_role_registration_after_graph_build.py:29 (test_role_registers_when_class_defined_after_symbol_graph_built)`

#### `SymbolGraph.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L310-L321`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L310-L321) (12 LOC)

```python
def add_node(self, *, wrapped_instance: WrappedInstance)
```

**Explanation:** Add a wrapped instance to the cache.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The instance to add.

**Implementation Details:**
- Key calls: `id`, `self._instance_graph.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:84 (Symbol.__new__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:370 (SymbolGraph.ensure_wrapped_instance)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:386 (SymbolGraph.add_instance)`
- Test references: `test/conftest.py:1192 (rclpy_node)`

#### `SymbolGraph.remove_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L323-L333`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L323-L333) (11 LOC)

```python
def remove_node(self, *, wrapped_instance: WrappedInstance) -> None
```

**Explanation:** Remove a wrapped instance from the cache.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The instance to remove.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._instance_graph.remove_node`, `self._instance_index.pop`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 11)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:338 (SymbolGraph.remove_dead_instances)`
- Test references: `test/cramph_test/test_statechart/test_node_ownership.py:266 (test_a_refused_removal_leaves_the_statechart_usable)`, `test/cramph_test/test_statechart/test_node_ownership.py:377 (test_a_framework_follows_the_owner_removing_a_child_and_its_parent)`, `test/cramph_test/test_statechart/test_node_ownership.py:376 (test_a_framework_follows_the_owner_removing_a_child_and_its_parent)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:416 (TestHeartbeatWhileNodeIsBusy.test_a_client_keeps_announcing_itself_while_its_node_is_busy)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:280 (ControllerManagerMimics.stop)` (+6 more)

#### `SymbolGraph.remove_dead_instances`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L335-L338`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L335-L338) (4 LOC)

```python
def remove_dead_instances(self)
```

**Explanation:** Garbage-collection sweep that iterates over all `WrappedInstance` nodes in `self._instance_graph.nodes()` and invokes `self.remove_node(wrapped_instance=node)` for every wrapper whose weak reference (`node.instance`) has resolved to `None`.

**Implementation Details:**
- Key calls: `self._instance_graph.nodes`, `self.remove_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:374 (SymbolicExpression._processed_results_)`
- Test references: `test/krrood_test/test_symbol_graph/test_instance_removal.py:44 (test_dead_instances_are_removed_and_live_ones_kept)`

#### `SymbolGraph.get_instances_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L340-L351`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L340-L351) (12 LOC)

```python
def get_instances_of_type(self, *, type_: type) -> Iterable
```

**Explanation:** Get all wrapped instances of the given type and all its subclasses.

**Parameters:**
- `type_`: `type` — The symbol type to look for

**Returns:** `Iterable` — All wrapped instances that refer to an instance of the given type.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `recursive_subclasses`, `list`, `self._class_to_wrapped_instances[cls].values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:159 (InstancesOfType.__post_init__)`
- Test references: `test/krrood_test/test_patterns/test_role_instance_caching.py:35 (test_a_role_is_not_cached_as_a_symbol_graph_instance_by_default)`, `test/krrood_test/test_patterns/test_role_instance_caching.py:45 (test_a_subclass_can_opt_into_instance_caching)`, `test/krrood_test/test_symbol_graph/test_instance_removal.py:27 (test_removing_an_instance_keeps_an_equal_one)`, `test/krrood_test/test_symbol_graph/test_instance_removal.py:46 (test_dead_instances_are_removed_and_live_ones_kept)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_apartment_reasoning.py:521 (test_the_inferred_annotations_are_in_the_symbol_graph)`

#### `SymbolGraph.get_wrapped_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L353-L356`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L353-L356) (4 LOC)

```python
def get_wrapped_instance(self, *, instance: Any) -> WrappedInstance | None
```

**Explanation:** Fast O(1) lookup returning the `WrappedInstance` corresponding to `instance`: passes `WrappedInstance` objects through unchanged, and otherwise looks up `id(instance)` in `self._instance_index` (returning `None` if the object is not registered in the graph).

**Parameters:**
- `instance`: `Any`

**Returns:** `WrappedInstance | None`

**Implementation Details:**
- Key calls: `self._instance_index.get`, `id`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:367 (SymbolGraph.ensure_wrapped_instance)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:473 (SymbolGraph.get_incoming_relations)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:526 (SymbolGraph.get_outgoing_relations)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:572 (PropertyDescriptorRelation.find_relation_for_triple)`
- Test references: `test/krrood_test/test_ontomatic/test_property_chains.py:165 (test_an_explanation_shows_a_fact_above_the_facts_it_was_inferred_from)`, `test/krrood_test/test_patterns/test_role_instance_caching.py:33 (test_a_role_is_not_cached_as_a_symbol_graph_instance_by_default)`, `test/krrood_test/test_patterns/test_role_instance_caching.py:43 (test_a_subclass_can_opt_into_instance_caching)`, `test/krrood_test/test_symbol_graph/test_instance_removal.py:23 (test_removing_an_instance_keeps_an_equal_one)`

#### `SymbolGraph.ensure_wrapped_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L358-L371`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L358-L371) (14 LOC)

```python
def ensure_wrapped_instance(self, *, instance: Any) -> WrappedInstance
```

**Explanation:** Ensures that the given instance is wrapped into a `WrappedInstance`. If the
instance is not already wrapped, creates a new `WrappedInstance` object and
adds it as a node. Returns the wrapped instance.

**Parameters:**
- `instance`: `Any` — The object to be checked and wrapped if necessary.:

**Returns:** `WrappedInstance` — WrappedInstance: The wrapped object.

**Implementation Details:**
- Key calls: `WrappedInstance`, `self.add_node`, `self.get_wrapped_instance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:124 (PredicateClassRelation.__post_init__)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:125 (PredicateClassRelation.__post_init__)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:265 (PropertyDescriptorRelation.add_inferred_relation)`

#### `SymbolGraph.clear`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L374-L377`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L374-L377) (4 LOC)

```python
@classmethod
def clear(cls) -> None
```

**Explanation:** Classmethod that tears down the singleton `SymbolGraph` instance by clearing its cached `_class_diagram` (if an instance exists in `cls._instances`) and removing the singleton via `cls.clear_instance()`. Actively called across `7` cross-package production sites in `experiments` (benchmark sessions and EQL monitoring profiles) and tests to guarantee clean state between runs.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cls.clear_instance`, `cls._instances[cls]._class_diagram.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:721 (IsolatedBenchmarkSession.__enter__)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:732 (IsolatedBenchmarkSession.__exit__)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:168 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:177 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:188 (_workload_aggregation)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:197 (_workload_inference)` (+1 more)
- Test references: `test/krrood_test/conftest.py:89 (generate_sqlalchemy_interface)`, `test/krrood_test/conftest.py:214 (cleanup_after_test)`, `test/krrood_test/conftest.py:217 (cleanup_after_test)`, `test/krrood_test/test_eql/test_symbol_graph.py:21 (test_visualize_symbol_graph)`, `test/krrood_test/test_ontomatic/test_property_descriptor.py:13 (<module>)` (+1 more)

#### `SymbolGraph.add_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L380-L386`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L380-L386) (7 LOC)

```python
def add_instance(self, *, wrapped_instance: WrappedInstance) -> None
```

**Explanation:** Add a wrapped instance to the graph.

This is an adapter that delegates to add_node to keep API compatibility with
SymbolGraphMapping.create_from_dao.

**Parameters:**
- `wrapped_instance`: `WrappedInstance`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:49 (SymbolGraphMapping.to_domain_object)`

#### `SymbolGraph.add_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L388-L400`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L388-L400) (13 LOC)

```python
def add_relation(self, *, relation: PredicateClassRelation) -> bool
```

**Explanation:** Add a relation edge to the instance graph.

**Parameters:**
- `relation`: `PredicateClassRelation`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._relation_index[relation.wrapped_field].add`, `set`, `self._instance_graph.add_edge`, `self.relation_exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:133 (PredicateClassRelation.add_to_graph)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:51 (SymbolGraphMapping.to_domain_object)`
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:88 (test_an_added_relation_is_among_the_outgoing_relations)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:99 (test_a_removed_relation_is_no_longer_among_the_outgoing_relations)`

#### `SymbolGraph.relation_exists`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L402-L406`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L402-L406) (5 LOC)

```python
def relation_exists(self, *, relation: PredicateClassRelation) -> bool
```

**Explanation:** Checks in O(1) time whether a `PredicateClassRelation` between `(relation.source.index, relation.target.index)` for `relation.wrapped_field` is already recorded in `self._relation_index`, guarding `add_relation()` against duplicate edges.

**Parameters:**
- `relation`: `PredicateClassRelation`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._relation_index.get`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:390 (SymbolGraph.add_relation)`

#### `SymbolGraph.relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L408-L409`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L408-L409) (2 LOC)

```python
def relations(self) -> Iterable[PredicateClassRelation]
```

**Explanation:** Generator yielding every `PredicateClassRelation` edge stored in `self._instance_graph.edges()`, backing `predicate_relations` and graph inspection/serialization routines.

**Returns:** `Iterable[PredicateClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._instance_graph.edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:427 (SymbolGraph.predicate_relations)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:177 (test_symbol_graph_exposes_instances_and_predicate_relations)`

#### `SymbolGraph.wrapped_instances`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L412-L413`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L412-L413) (2 LOC)

```python
@property
def wrapped_instances(self) -> list[WrappedInstance]
```

**Explanation:** Property returning the list of all `WrappedInstance` nodes currently stored in `self._instance_graph.nodes()` (also aliased by `SymbolGraph.instances`).

**Returns:** `list[WrappedInstance]`

**Implementation Details:**
- Key calls: `self._instance_graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:420 (SymbolGraph.instances)`
- Test references: `test/krrood_test/test_eql/test_symbol_graph.py:46 (test_memory_leak)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:176 (test_symbol_graph_exposes_instances_and_predicate_relations)`

#### `SymbolGraph.instances`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L416-L420`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L416-L420) (5 LOC)

```python
@property
def instances(self) -> list[WrappedInstance]
```

**Explanation:** Read-only property returning `self.wrapped_instances`.

**Returns:** `list[WrappedInstance]` — All wrapped instances tracked by this graph.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:42 (SymbolGraphMapping.from_domain_object)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:176 (test_symbol_graph_exposes_instances_and_predicate_relations)`

#### `SymbolGraph.predicate_relations`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L423-L427`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L423-L427) (5 LOC)

```python
@property
def predicate_relations(self) -> list[PredicateClassRelation]
```

**Explanation:** Read-only property returning `list(self.relations())`.

**Returns:** `list[PredicateClassRelation]` — All relations between the instances tracked by this graph.

**Implementation Details:**
- Key calls: `list`, `self.relations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:43 (SymbolGraphMapping.from_domain_object)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:177 (test_symbol_graph_exposes_instances_and_predicate_relations)`

#### `SymbolGraph.get_incoming_relations_with_type`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L429-L444`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L429-L444) (16 LOC)

```python
def get_incoming_relations_with_type(self, *, wrapped_instance: WrappedInstance, relation_type: type[PredicateClassRelation[TSymbol]]) -> Iterator[PredicateClassRelation[TSymbol]]
```

**Explanation:** Get all relations with the given type that are incoming to the given wrapped instance.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The wrapped instance to get the relations from.
- `relation_type`: `type[PredicateClassRelation[TSymbol]]` — The type of the relation to filter for.

**Returns:** `Iterator[PredicateClassRelation[TSymbol]]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_incoming_relations_with_condition`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolGraph.get_incoming_relations_with_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L446-L461`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L446-L461) (16 LOC)

```python
def get_incoming_relations_with_condition(self, *, wrapped_instance: WrappedInstance, edge_condition: Callable[[PredicateClassRelation], bool]) -> Iterator[PredicateClassRelation]
```

**Explanation:** Get all relations with the given condition that are incoming to the given wrapped instance.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The wrapped instance to get the relations from.
- `edge_condition`: `Callable[[PredicateClassRelation], bool]` — The condition to filter for.

**Returns:** `Iterator[PredicateClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `filter`, `self.get_incoming_relations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:441 (SymbolGraph.get_incoming_relations_with_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:471 (PropertyDescriptorRelation.incoming_relations_of_descriptor)`

#### `SymbolGraph.get_incoming_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L463-L480`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L463-L480) (18 LOC)

```python
def get_incoming_relations(self, *, wrapped_instance: WrappedInstance) -> Iterator[PredicateClassRelation]
```

**Explanation:** Get all relations incoming to the given wrapped instance.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The wrapped instance to get the relations from.

**Returns:** `Iterator[PredicateClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._instance_graph.in_edges`, `self.get_wrapped_instance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:460 (SymbolGraph.get_incoming_relations_with_condition)`

#### `SymbolGraph.get_outgoing_relations_with_type`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L482-L497`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L482-L497) (16 LOC)

```python
def get_outgoing_relations_with_type(self, *, wrapped_instance: WrappedInstance, relation_type: type[PredicateClassRelation]) -> Iterable[PredicateClassRelation]
```

**Explanation:** Get all relations with the given type that are outgoing from the given wrapped instance.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The wrapped instance to get the relations from.
- `relation_type`: `type[PredicateClassRelation]` — The type of the relation to filter for.

**Returns:** `Iterable[PredicateClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_outgoing_relations_with_condition`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolGraph.get_outgoing_relations_with_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L499-L514`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L499-L514) (16 LOC)

```python
def get_outgoing_relations_with_condition(self, *, wrapped_instance: WrappedInstance, edge_condition: Callable[[PredicateClassRelation], bool]) -> Iterable[PredicateClassRelation]
```

**Explanation:** Get all relations with the given condition that are outgoing from the given wrapped instance.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The wrapped instance to get the relations from.
- `edge_condition`: `Callable[[PredicateClassRelation], bool]` — The condition to filter for.

**Returns:** `Iterable[PredicateClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `filter`, `self.get_outgoing_relations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:494 (SymbolGraph.get_outgoing_relations_with_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:486 (PropertyDescriptorRelation.outgoing_relations_of_descriptor)`

#### `SymbolGraph.get_outgoing_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L516-L532`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L516-L532) (17 LOC)

```python
def get_outgoing_relations(self, *, wrapped_instance: WrappedInstance) -> Iterable[PredicateClassRelation]
```

**Explanation:** Get all relations outgoing from the given wrapped instance.

**Parameters:**
- `wrapped_instance`: `WrappedInstance` — The wrapped instance to get the relations from.

**Returns:** `Iterable[PredicateClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._instance_graph.out_edges`, `self.get_wrapped_instance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:513 (SymbolGraph.get_outgoing_relations_with_condition)`

#### `SymbolGraph.to_dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L534-L559`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L534-L559) (26 LOC)

```python
def to_dot(self, *, filepath: str, format_='svg', graph_type: GraphType=GraphType.INSTANCE, without_inherited_associations: bool=True) -> None
```

**Explanation:** Exports either the live instance graph (`GraphType.INSTANCE`) or the schema class diagram (`GraphType.CLASS`, optionally pruned via `to_subdiagram_without_inherited_associations(include_field_name=True)`) to a Graphviz DOT/rendered file (`svg`, `png`, etc.) by delegating to `ClassDiagram.graph_to_dot(filepath=filepath, graph=graph, format_=format_)`.

**Contract (Docstring):** Generate a dot file from the instance graph, requires graphviz and pydot libraries.

**Parameters:**
- `filepath`: `str` — The path to the dot file.
- `format_` = `'svg'` — The format of the dot file (svg, png, ...).
- `graph_type`: `GraphType` = `GraphType.INSTANCE` — The type of the graph to generate (instance, class).
- `without_inherited_associations`: `bool` = `True` — Whether to include inherited associations in the graph.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ClassDiagram.graph_to_dot`, `self.class_diagram.to_subdiagram_without_inherited_associations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1276 (ClassDiagram.graph_to_dot)`
- Test references: `test/krrood_test/test_eql/test_symbol_graph.py:23 (test_visualize_symbol_graph)`

### Class `GarbageCollectionPause`

**Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L566-L586`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L566-L586) | **Bases:** `AbstractContextManager` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Keeps Python's cyclic garbage collector from running inside a `with` block.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collector_was_running` | `bool` | `False` | Whether the collector ran when the block was entered, so it runs again after it. |

#### `GarbageCollectionPause.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L576-L582`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L576-L582) (7 LOC)

```python
def __enter__(self) -> GarbageCollectionPause
```

**Explanation:** Pauses the collector, unlike `contextlib.AbstractContextManager.__enter__`.

**Returns:** `GarbageCollectionPause` — Returns `self`.

**Implementation Details:**
- Mutates state: `self.collector_was_running`
- Key calls: `gc.disable`, `gc.isenabled`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GarbageCollectionPause.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L584-L586`](../../../../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py#L584-L586) (3 LOC)

```python
def __exit__(self, *exception_information: Any) -> None
```

**Explanation:** Context-manager exit hook that re-enables Python's cyclic garbage collector (`gc.enable()`) if and only if `self.collector_was_running` was `True` when `__enter__` paused it, restoring the exact prior GC state even if an exception occurred inside the `with` block.

**Parameters:**
- `*exception_information`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `gc.enable`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
