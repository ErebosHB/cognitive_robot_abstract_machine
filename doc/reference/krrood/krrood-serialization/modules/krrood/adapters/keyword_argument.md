[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.keyword_argument`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py) (32 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides `SerializationKeywordArgument`, a mixin for context objects (such as `DeserializedObjectTracker` and `ReferenceWriter`) that propagate through recursive `to_json`/`from_json` `**kwargs`. Keys each context object uniquely by its fully qualified class name via `_keyword()` and packages it into a kwargs dictionary with `create_kwargs()`.

## Contents

- **Classes:** [`SerializationKeywordArgument`](#class-serializationkeywordargument) (2 methods)

## Classes

### Class `SerializationKeywordArgument`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py:L11-L32`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py#L11-L32) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

An object that travels through nested `to_json` or `from_json` calls in their
keyword arguments.

The top-level caller passes `create_kwargs`, and every call hands its keyword
arguments on to the calls it makes.

#### `SerializationKeywordArgument._keyword`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py:L21-L26`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py#L21-L26) (6 LOC)

```python
@classmethod
def _keyword(cls) -> str
```

**Explanation:** Classmethod returning `get_full_class_name(cls)` as the dictionary key under which instances of this `SerializationKeywordArgument` subclass travel inside `to_json`/`from_json` `**kwargs`. Using the fully qualified class name guarantees collision-free propagation across independent context objects.

**Returns:** `str` — The keyword argument this type of object is passed as, distinct for every type.

**Implementation Details:**
- Key calls: `get_full_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `cramph/src/cramph/node.py:2592 (ReadingFramework.is_ticked_by_reader)`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py:44 (DeserializedObjectTracker.from_kwargs)`, `krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py:32 (SerializationKeywordArgument.create_kwargs)`

#### `SerializationKeywordArgument.create_kwargs`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py:L28-L32`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py#L28-L32) (5 LOC)

```python
def create_kwargs(self) -> dict[str, Self]
```

**Explanation:** Returns `{self._keyword(): self}` so top-level callers can unpack `**tracker.create_kwargs()` or `**writer.create_kwargs()` into `from_json` / `to_json`. Widely used (`19` cross-package production sites across `cramph`, `coraplex`, `semantic_digital_twin`, and `robokudo`) to inject trackers and reference writers into serialization pipelines.

**Returns:** `dict[str, Self]` — Keyword arguments carrying this object, to pass to the top-level call.

**Implementation Details:**
- Key calls: `self._keyword`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 0, dynamic: 1, tests: 82)
- Cross-package callers: `cramph/src/cramph/orm/model.py:161 (StatechartMapping.to_domain_object)`, `cramph/src/cramph/statechart.py:611 (Statechart.apply_change_block_from_json)`, `cramph/src/cramph/statechart.py:1137 (Statechart.nodes_from_to_json)`, `cramph/src/cramph/statechart.py:1201 (Statechart.add_nodes_from_json)`, `cramph/src/cramph/statechart_changes.py:666 (StatechartChangeBlock.to_json)`, `cramph/src/cramph/statechart_changes.py:685 (StatechartChangeBlock._from_json)` (+13 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:671 (test_an_action_is_sent_with_its_collision_allowances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2397 (test_a_carry_runs_where_the_statechart_was_received)`, `test/coraplex_test/test_perception.py:964 (receiving_world_kwargs)`, `test/coraplex_test/test_plan/test_plan_statechart.py:535 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:564 (test_an_expanded_action_is_received_with_the_steps_it_runs)` (+77 more)
