[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.conversion_order`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py) (190 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 4 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Computes a valid topological conversion order for `AlternativeMapping` classes during `from_dao` hydration using `rustworkx`. Combines explicit `DeclaredOrder` edges (from `AlternativeMapping.required_pre_build_classes`) with implicit `HoldingOrder` edges (when one mapping instance holds another inside its fields, yielding to explicit declarations on conflict), raising `ConversionOrderCycle` with actionable diagnostics when a cycle remains.

## Contents

- **Classes:** [`ConversionOrderConstraint`](#class-conversionorderconstraint) (2 methods), [`DeclaredOrder`](#class-declaredorder) (2 methods), [`HoldingOrder`](#class-holdingorder) (2 methods), [`ConversionOrder`](#class-conversionorder) (4 methods)

## Classes

### Class `ConversionOrderConstraint`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L20-L45`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L20-L45) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 0 test

One reason why an alternative mapping type is converted before another.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `earlier` | `type[AlternativeMapping]` | *(required)* | The mapping type that is converted first. |
| `later` | `type[AlternativeMapping]` | *(required)* | The mapping type that is converted after it. |

#### `ConversionOrderConstraint.description`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L36-L39`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L36-L39) (4 LOC)

```python
@abstractmethod
def description(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — What this constraint orders and where it comes from.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.data_access_objects.conversion_order.DeclaredOrder.description`, `krrood.ormatic.data_access_objects.conversion_order.HoldingOrder.description`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:207 (ConversionOrderCycle.error_message)`

#### `ConversionOrderConstraint.suggest_correction`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L42-L45`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L42-L45) (4 LOC)

```python
@abstractmethod
def suggest_correction(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — Advice on how to drop this constraint.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.data_access_objects.conversion_order.DeclaredOrder.suggest_correction`, `krrood.ormatic.data_access_objects.conversion_order.HoldingOrder.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `DeclaredOrder`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L49-L66`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L49-L66) | **Bases:** `ConversionOrderConstraint` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

An order the later mapping asks for in its
`AlternativeMapping.required_pre_build_classes`.

#### `DeclaredOrder.description`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L55-L60`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L55-L60) (6 LOC)

```python
def description(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — What this constraint orders and where it comes from.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.conversion_order.ConversionOrderConstraint.description`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:207 (ConversionOrderCycle.error_message)`

#### `DeclaredOrder.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L62-L66`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L62-L66) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to drop this constraint.

**Implementation Details:**
- Key calls: `self.earlier.original_class`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.conversion_order.ConversionOrderConstraint.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.conversion_order.ConversionOrderConstraint.suggest_correction`

### Class `HoldingOrder`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L70-L87`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L70-L87) | **Bases:** `ConversionOrderConstraint` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 1 prod, 2 test

An order that holding one mapping inside another asks for.

A mapping builds its domain object out of what it holds, so a mapping it still holds
at that point ends up inside that domain object instead of the domain object of the
held mapping.

#### `HoldingOrder.description`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L79-L80`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L79-L80) (2 LOC)

```python
def description(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — What this constraint orders and where it comes from.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.conversion_order.ConversionOrderConstraint.description`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:207 (ConversionOrderCycle.error_message)`

#### `HoldingOrder.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L82-L87`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L82-L87) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to drop this constraint.

**Implementation Details:**
- Key calls: `self.later.original_class`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.conversion_order.ConversionOrderConstraint.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.conversion_order.ConversionOrderConstraint.suggest_correction`

### Class `ConversionOrder`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L94-L190`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L94-L190) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The order the alternative mappings of a single conversion are converted in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `declared_dependencies` | `rustworkx.PyDiGraph` | *(required)* | The mapping types of the conversion and the orders declared in their `AlternativeMapping.required_pre_build_classes`. |
| `references` | `dict[AlternativeMapping, list[tuple[Any, MappedVariable]]]` | *(required)* | Every occurrence of an alternative mapping instance inside another object, keyed by the mapping instance being referenced. |
| `graph` | `rustworkx.PyDiGraph` | `field(init=False)` | The declared orders together with the orders holding asks for, where an edge `(source, target)` carries the constraint putting `source` before `target`. |

#### `ConversionOrder.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L117-L125`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L117-L125) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Copies `self.declared_dependencies` into `self.graph`, indexes every node's mapping type, and augments the graph with implicit `HoldingOrder` constraints for every distinct `(held_type, holder_type)` pair discovered across `self.references` via `_held_and_holder_types` and `_order_held_before_holder`.

**Implementation Details:**
- Mutates state: `self.graph`
- Key calls: `self._held_and_holder_types`, `self._order_held_before_holder`, `self.graph.node_indices`, `self.declared_dependencies.copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ConversionOrder._held_and_holder_types`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L127-L141`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L127-L141) (15 LOC)

```python
def _held_and_holder_types(self) -> set[tuple[type, type]]
```

**Explanation:** The distinct pairs of the type of a held mapping and the type holding it.

The types are what the order is asked of, so a conversion holding the same pair
a thousand times asks once.

**Returns:** `set[tuple[type, type]]` — Pairs of the held type and the type holding it.

**Implementation Details:**
- Key calls: `self.references.items`, `type`, `held_and_holder_types.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:122 (ConversionOrder.__post_init__)`

#### `ConversionOrder._order_held_before_holder`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L143-L174`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L143-L174) (32 LOC)

```python
def _order_held_before_holder(self, *, held: type[AlternativeMapping], holder: type, index_of_type: dict[type, int])
```

**Explanation:** Adds a directed `HoldingOrder(earlier=held, later=holder)` edge to `self.graph` when one `AlternativeMapping` subclass holds another. Skips self-references, non-`AlternativeMapping` holders, types absent from the graph, duplicate edges, and any pair where `self.declared_dependencies` already has a path from `holder` to `held` so explicit `required_pre_build_classes` declarations always take precedence.

**Contract (Docstring):** Add the order holding asks for, unless what is declared already asks for the
opposite.

A declaration is what the author of the mappings decided, so it wins and the
held mapping is left to be converted afterwards.

**Parameters:**
- `held`: `type[AlternativeMapping]` — The type of the mapping being held.
- `holder`: `type` — The type of whatever holds it, which is only ordered when it is an alternative mapping itself.
- `index_of_type`: `dict[type, int]` — The node of every mapping type of the conversion.

**Implementation Details:**
- Key calls: `self.graph.add_edge`, `HoldingOrder`, `self.graph.has_edge`, `rustworkx.has_path`, `index_of_type.get`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:123 (ConversionOrder.__post_init__)`

#### `ConversionOrder.sort_types`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py:L176-L190`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py#L176-L190) (15 LOC)

```python
def sort_types(self) -> list[type[AlternativeMapping]]
```

**Explanation:** Put the mapping types of the conversion in the order they are converted in.

**Returns:** `list[type[AlternativeMapping]]` — The mapping types, every one of them after the ones it waits for.

**Implementation Details:**
- Key calls: `rustworkx.topological_sort`, `ConversionOrderCycle`, `self.graph.get_edge_data`, `rustworkx.digraph_find_cycle`
- Raises: `ConversionOrderCycle` (If the constraints leave no such order.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:425 (FromDataAccessObjectState.convert_alternative_mappings_to_domain_objects)`
