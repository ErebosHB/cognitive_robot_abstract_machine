[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.user_interface.object_diagram`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py) (162 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (2 active, 1 test-only, 0 unreferenced)

## Overview

Generates color-coded Graphviz SVG object diagrams (`generate_object_graph`, `get_colored_value`, `is_simple`) from arbitrary Python objects, dataclasses, `Case`, and `CaseQuery` instances. Recursively renders HTML table nodes with per-attribute ports, cycle tracking via `seen`, depth and iterable-length caps, and attribute-chain filtering.

## Contents

- **Top-Level Functions:** [`is_simple`](#is_simple), [`get_colored_value`](#get_colored_value), [`generate_object_graph`](#generate_object_graph)

## Top-Level Functions

### `is_simple`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:L13-L14`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py#L13-L14) (2 LOC)

```python
def is_simple(obj)
```

**Explanation:** Type predicate returning `True` when `obj` is a scalar display primitive (`int`, `float`, `str`, `bool`, or `NoneType`) rendered inline inside an object-diagram table row rather than expanded into a child graph node.

**Parameters:**
- `obj`

**Implementation Details:**
- Key calls: `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:112 (generate_object_graph)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:86 (generate_object_graph)`

### `get_colored_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:L17-L42`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py#L17-L42) (26 LOC)

```python
def get_colored_value(value)
```

**Explanation:** Formats a simple Python value as a Graphviz HTML `<FONT COLOR=...>` snippet color-coded by type (red strings, green numbers, blue booleans, gray `None`, black fallback), strips angle brackets/quotes/newlines that break Graphviz HTML labels, and truncates strings exceeding 50 characters.

**Parameters:**
- `value`

**Implementation Details:**
- Key calls: `len`, `val.replace('class ', '').replace("'", '').replace('<', '').replace('>', '').replace('?', '').replace`, `val.replace('class ', '').replace("'", '').replace('<', '').replace('>', '').replace`, `val.replace('class ', '').replace("'", '').replace('<', '').replace`, `val.replace('class ', '').replace("'", '').replace`, `val.replace('class ', '').replace`, `val.replace`, `isinstance`, `repr`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:113 (generate_object_graph)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:87 (generate_object_graph)`

### `generate_object_graph`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:L45-L162`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py#L45-L162) (118 LOC)

```python
def generate_object_graph(obj, name='root', seen=None, graph=None, current_depth=0, max_depth=3, chain_name=None, included_attrs=None, iterable_limit=3)
```

**Explanation:** Recursively builds a `graphviz.Digraph(format='svg')` HTML-table object diagram rooted at `obj`, preventing cycles with `seen` (`id(obj)`) and bounding traversal by `max_depth`, `iterable_limit`, and optional `included_attrs` dot-chains. Renders collections (`list`, `tuple`, `set`, `dict`) and public non-callable object attributes (skipping `CaseQuery.scope` and `Case.data`) as table rows with named ports, then recursively connects non-simple child nodes via directed port edges. Currently exercised in tests (`TEST_ONLY`).

**Parameters:**
- `obj`
- `name` = `'root'`
- `seen` = `None`
- `graph` = `None`
- `current_depth` = `0`
- `max_depth` = `3`
- `chain_name` = `None`
- `included_attrs` = `None`
- `iterable_limit` = `3`

**Implementation Details:**
- Recursive implementation.
- Key calls: `attr.startswith`, `callable`, `generate_object_graph`, `graph.edge`, `str`, `id`, `graph.node`, `''.join`, `isinstance`, `obj.items` (+12 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_ripple_down_rules/test_object_diagram.py:50 (ObjectDiagramTestCase.test_generate_person_diagram)`, `test/krrood_test/test_ripple_down_rules/test_object_diagram.py:63 (ObjectDiagramTestCase.test_generate_case_query_diagram)`
