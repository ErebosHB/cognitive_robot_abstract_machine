[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.inference.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py) (464 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 0 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Implements `InferencePlanner` and its plan data structures (`AggregationStatus`, `AntecedentInformation`, `ConsequentBinding`, `RuleStructure`), decomposing inference `Entity` queries into antecedent variables, attributed vs unmatched `WHERE` conditions, grouping keys, and consequent field bindings.

## Contents

- **Classes:** [`AggregationStatus`](#class-aggregationstatus) (0 methods), [`AntecedentInformation`](#class-antecedentinformation) (0 methods), [`ConsequentBinding`](#class-consequentbinding) (0 methods), [`RuleStructure`](#class-rulestructure) (0 methods), [`InferencePlanner`](#class-inferenceplanner) (16 methods)

## Classes

### Class `AggregationStatus`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L26-L44`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L26-L44) | **Bases:** `Enum` | **Class references:** 9 prod, 3 test

How a consequent binding or antecedent relates to the GROUP BY clause.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AntecedentInformation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L48-L80`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L48-L80) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 0 test

Descriptor for one antecedent variable in the IF clause.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `Variable \| Entity` | *(required)* | The underlying Variable/Entity (unwrapped from any ResultQuantifier). |
| `variable` | `Variable \| None` | *(required)* | The antecedent's restriction subject — the variable its conditions attach to (`root` for a Variable root, the selected variable for an Entity root). |
| `type_name` | `str` | *(required)* | Human-readable Python type name of *root* (e.g. `"Robot"`). |
| `aggregation_status` | `AggregationStatus` | *(required)* | Whether this antecedent is a group key, aggregated, or neither. |
| `conditions` | `list[SymbolicExpression]` | `field(default_factory=list)` | The raw WHERE conditions attributable to this antecedent; their surface form/slot is the condition-form registry's concern at render time, not the plan's. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConsequentBinding`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L84-L107`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L84-L107) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Descriptor for one field binding in the THEN clause.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_name` | `str` | *(required)* | Python attribute name on the consequent type (e.g. `"tasks"`). |
| `value_expression` | `SymbolicExpression` | *(required)* | EQL expression providing the value for *field_name*. |
| `is_plural_field` | `bool` | *(required)* | `True` when *field_name* is already plural. |
| `aggregation_status` | `AggregationStatus` | *(required)* | Whether the value is a group key, aggregated, or neither. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuleStructure`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L111-L144`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L111-L144) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Complete decomposition of an inference-rule Entity query (the plan).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `primary_antecedents` | `list[AntecedentInformation]` | *(required)* | Antecedents with at least one condition — items in the IF block. |
| `secondary_antecedents` | `list[AntecedentInformation]` | *(required)* | Antecedents with no conditions — only registered for coreference. |
| `consequent_type` | `str` | *(required)* | Python type name of the inferred variable (e.g. `"Drawer"`). |
| `consequent_bindings` | `list[ConsequentBinding]` | *(required)* | Ordered field bindings for the THEN clause. |
| `unmatched_conditions` | `list[SymbolicExpression]` | *(required)* | Outer WHERE conditions not attributable to any antecedent. |
| `group_key_ids` | `frozenset[uuid.UUID]` | *(required)* | `_id_` values of the GROUP BY key variables. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InferencePlanner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L148-L464`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L148-L464) | **Bases:** `Planner[Entity, RuleStructure]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Decompose an inference-rule query (an entity whose selected variable is an
instantiated variable) into a `RuleStructure` (the IF/THEN
decomposition).

Reference: :cite:t:`reiter2000building` — content/structure determination (microplanning).

#### `InferencePlanner.can_handle`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L158-L172`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L158-L172) (15 LOC)

```python
@staticmethod
def can_handle(*, entity: Entity) -> bool
```

**Explanation:** >>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> InferencePlanner.can_handle(entity=entity(drawer))
True
>>> InferencePlanner.can_handle(entity=entity(variable(Robot, [])))
False

**Parameters:**
- `entity`: `Entity` — Candidate query.

**Returns:** `bool` — `True` when *entity*'s selected variable is an instantiated variable.

**Implementation Details:**
- Key calls: `isinstance`, `entity.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py:43 (InferenceRuleRule.when)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2211 (test_inference_planner_decomposes_rule_without_rendering)`

#### `InferencePlanner.plan`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L174-L200`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L174-L200) (27 LOC)

```python
def plan(self) -> RuleStructure
```

**Explanation:** Decomposes an inference `Entity` query into a structured `RuleStructure` for `IF ... THEN ...` verbalization. Builds `self.node`, collects `group_key_ids`, plans antecedents and unmatched conditions via `_plan_antecedents`, splits antecedents into conditioned `primary_antecedents` vs unconditioned `secondary_antecedents`, and records `consequent_type` and planned `consequent_bindings`.

**Contract (Docstring):** Its contribution is assembling the whole `RuleStructure`; the shown `'Drawer'` is the
`consequent_type` field it fills from the inferred (THEN) variable.

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> InferencePlanner(node=entity(drawer)).plan().consequent_type
'Drawer'

**Returns:** `RuleStructure` — The IF/THEN decomposition: antecedents, consequent bindings, and grouping.

**Implementation Details:**
- Key calls: `RuleStructure`, `self._consequent_type`, `self._plan_consequent`, `self._plan_antecedents`, `self._group_key_ids`, `self.node.build`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2212 (test_inference_planner_decomposes_rule_without_rendering)`

#### `InferencePlanner._inferred`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L205-L214`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L205-L214) (10 LOC)

```python
@property
def _inferred(self) -> InstantiatedVariable
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=connection.parent, handle=connection.child)))
>>> _ = planner.node.build()
>>> planner._inferred._type_.__name__
'Drawer'

**Returns:** `InstantiatedVariable` — The instantiated variable selected by the entity (after build).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:225 (InferencePlanner._consequent_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:284 (InferencePlanner._plan_consequent)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:327 (InferencePlanner._discover_antecedents)`

#### `InferencePlanner._consequent_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L216-L226`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L216-L226) (11 LOC)

```python
def _consequent_type(self) -> str
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=connection.parent, handle=connection.child)))
>>> _ = planner.node.build()
>>> planner._consequent_type()
'Drawer'

**Returns:** `str` — The Python type name of the inferred (THEN) variable (*"Drawer"*).

**Implementation Details:**
- Key calls: `getattr`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:196 (InferencePlanner.plan)`

#### `InferencePlanner._group_key_ids`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L228-L243`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L228-L243) (16 LOC)

```python
def _group_key_ids(self) -> frozenset[uuid.UUID]
```

**Explanation:** ungrouped.

>>> connection = variable(FixedConnection, [])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=connection.parent, handle=connection.child)))
>>> _ = planner.node.build()
>>> len(planner._group_key_ids())
0

**Returns:** `frozenset[uuid.UUID]` — The `_id_` set of the GROUP BY key variables — empty when the query is

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:187 (InferencePlanner.plan)`

#### `InferencePlanner._aggregation_status`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L246-L260`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L246-L260) (15 LOC)

```python
@staticmethod
def _aggregation_status(*, node_id: uuid.UUID, group_key_ids: frozenset[uuid.UUID]) -> AggregationStatus
```

**Explanation:** >>> import uuid
>>> key = uuid.uuid4()
>>> InferencePlanner._aggregation_status(node_id=key, group_key_ids=frozenset({key})).name
'GROUP_KEY'
>>> InferencePlanner._aggregation_status(node_id=uuid.uuid4(), group_key_ids=frozenset()).name
'NONE'

**Parameters:**
- `node_id`: `uuid.UUID`
- `group_key_ids`: `frozenset[uuid.UUID]`

**Returns:** `AggregationStatus` — GROUP_KEY if a group key, else AGGREGATED when grouping is present, else NONE.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:280 (InferencePlanner._plan_consequent)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:336 (InferencePlanner._discover_antecedents)`

#### `InferencePlanner._plan_consequent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L264-L285`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L264-L285) (22 LOC)

```python
def _plan_consequent(self, *, group_key_ids: frozenset[uuid.UUID]) -> list[ConsequentBinding]
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=connection.parent, handle=connection.child)))
>>> _ = planner.node.build()
>>> [binding.field_name for binding in planner._plan_consequent(group_key_ids=frozenset())]
['container', 'handle']

**Parameters:**
- `group_key_ids`: `frozenset[uuid.UUID]`

**Returns:** `list[ConsequentBinding]` — One `ConsequentBinding` per THEN-clause field, in construction order.

**Implementation Details:**
- Key calls: `ConsequentBinding`, `morphology.is_plural`, `self._aggregation_status`, `self._inferred._child_variables_.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:197 (InferencePlanner.plan)`

#### `InferencePlanner._plan_antecedents`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L289-L310`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L289-L310) (22 LOC)

```python
def _plan_antecedents(self, *, group_key_ids: frozenset[uuid.UUID]) -> tuple[list[AntecedentInformation], list[SymbolicExpression]]
```

**Explanation:** Discover antecedent roots, then attribute outer-WHERE conditions to them.

>>> handle = variable(Handle, [])
>>> prismatic = variable(PrismaticConnection, [])
>>> fixed = a(FixedConnection)(parent=prismatic.child, child=handle).from_(domain=[])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=fixed.parent, handle=fixed.child)))
>>> _ = planner.node.build()
>>> antecedents, unmatched = planner._plan_antecedents(group_key_ids=frozenset())
>>> (len(antecedents), len(unmatched))
(1, 0)

**Parameters:**
- `group_key_ids`: `frozenset[uuid.UUID]`

**Returns:** `tuple[list[AntecedentInformation], list[SymbolicExpression]]` — The antecedents (their `conditions` mutated in place) and the conditions that matched no antecedent.

**Implementation Details:**
- Key calls: `self._attribute_conditions`, `self._outer_conditions`, `self._discover_antecedents`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:188 (InferencePlanner.plan)`

#### `InferencePlanner._discover_antecedents`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L312-L341`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L312-L341) (30 LOC)

```python
def _discover_antecedents(self, *, group_key_ids: frozenset[uuid.UUID]) -> list[AntecedentInformation]
```

**Explanation:** Discovers all distinct antecedent root expressions reachable from `self._inferred._child_variables_.values()` for an inference rule. Walks each child to its root via `_find_root`, deduplicates by `root._id_`, extracts type name and intrinsic conditions with `_extract_root_info`, resolves `aggregation_status` against `group_key_ids`, and returns a list of `AntecedentInformation` records.

**Contract (Docstring):** bindings (the IF-clause subjects).

>>> handle = variable(Handle, [])
>>> prismatic = variable(PrismaticConnection, [])
>>> fixed = a(FixedConnection)(parent=prismatic.child, child=handle).from_(domain=[])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=fixed.parent, handle=fixed.child)))
>>> _ = planner.node.build()
>>> [antecedent.type_name for antecedent in planner._discover_antecedents(group_key_ids=frozenset())]
['FixedConnection']

**Parameters:**
- `group_key_ids`: `frozenset[uuid.UUID]`

**Returns:** `list[AntecedentInformation]` — One `AntecedentInformation` per distinct root reached from the consequent

**Implementation Details:**
- Key calls: `list`, `antecedents_by_root_id.values`, `self._inferred._child_variables_.values`, `self._find_root`, `self._extract_root_info`, `AntecedentInformation`, `self._root_variable`, `self._aggregation_status`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:306 (InferencePlanner._plan_antecedents)`

#### `InferencePlanner._root_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L344-L356`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L344-L356) (13 LOC)

```python
@staticmethod
def _root_variable(*, root: Variable | Entity) -> Variable | None
```

**Explanation:** Entity root, the root itself for a Variable root.

>>> robot = variable(Robot, [])
>>> InferencePlanner._root_variable(root=robot) is robot
True

**Parameters:**
- `root`: `Variable | Entity`

**Returns:** `Variable | None` — The restriction subject of an antecedent root — the selected variable for an

**Implementation Details:**
- Key calls: `isinstance`, `root.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:334 (InferencePlanner._discover_antecedents)`

#### `InferencePlanner._outer_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L358-L369`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L358-L369) (12 LOC)

```python
def _outer_conditions(self) -> list[SymbolicExpression]
```

**Explanation:** `.where(...)`.

>>> connection = variable(FixedConnection, [])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=connection.parent, handle=connection.child)))
>>> _ = planner.node.build()
>>> len(planner._outer_conditions())
0

**Returns:** `list[SymbolicExpression]` — The flattened outer-WHERE conditions of the query — empty when it has no

**Implementation Details:**
- Key calls: `flatten_operands`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:308 (InferencePlanner._plan_antecedents)`

#### `InferencePlanner._attribute_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L371-L399`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L371-L399) (29 LOC)

```python
def _attribute_conditions(self, *, antecedents: list[AntecedentInformation], extra_conditions: list[SymbolicExpression]) -> list[SymbolicExpression]
```

**Explanation:** Distributes outer `WHERE` `extra_conditions` onto the `AntecedentInformation` entries whose variable owns each condition's left-hand side (`_condition_left_owner_id`). Appends matched conditions in place onto `id_to_antecedent[owner_id].conditions` and returns the remaining unmatched conditions to be rendered standalone.

**Contract (Docstring):** Distribute outer-WHERE conditions to owning antecedents (in place).

>>> connection = variable(FixedConnection, [])
>>> planner = InferencePlanner(node=entity(inference(Drawer)(container=connection.parent, handle=connection.child)))
>>> _ = planner.node.build()
>>> antecedents = planner._discover_antecedents(group_key_ids=frozenset())
>>> len(planner._attribute_conditions(antecedents=antecedents, extra_conditions=planner._outer_conditions()))
0

**Parameters:**
- `antecedents`: `list[AntecedentInformation]`
- `extra_conditions`: `list[SymbolicExpression]`

**Returns:** `list[SymbolicExpression]` — The conditions that matched no antecedent.

**Implementation Details:**
- Key calls: `self._condition_left_owner_id`, `id_to_antecedent[owner_id].conditions.append`, `unmatched.append`, `self._antecedent_variable_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:307 (InferencePlanner._plan_antecedents)`

#### `InferencePlanner._antecedent_variable_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L401-L410`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L401-L410) (10 LOC)

```python
def _antecedent_variable_id(self, *, antecedent: AntecedentInformation) -> uuid.UUID | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `antecedent`: `AntecedentInformation`

**Returns:** `uuid.UUID | None` — The stable `_id_` of the underlying variable for an antecedent.

**Implementation Details:**
- Key calls: `isinstance`, `root.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:389 (InferencePlanner._attribute_conditions)`

#### `InferencePlanner._condition_left_owner_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L412-L428`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L412-L428) (17 LOC)

```python
def _condition_left_owner_id(self, *, condition: SymbolicExpression) -> uuid.UUID | None
```

**Explanation:** `None`.

>>> planner = InferencePlanner(node=entity(variable(Robot, [])))
>>> planner._condition_left_owner_id(condition=variable(Robot, []).battery > 50) is None
True

**Parameters:**
- `condition`: `SymbolicExpression`

**Returns:** `uuid.UUID | None` — The `_id_` of the root variable on the left-hand side of an equality condition, else

**Implementation Details:**
- Key calls: `unwrap_result_quantifiers`, `chain_root`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:394 (InferencePlanner._attribute_conditions)`

#### `InferencePlanner._find_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L430-L442`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L430-L442) (13 LOC)

```python
def _find_root(self, *, expression: SymbolicExpression) -> Variable | Entity | None
```

**Explanation:** `None`.

>>> robot = variable(Robot, [])
>>> planner = InferencePlanner(node=entity(robot))
>>> planner._find_root(expression=robot.battery) is robot
True

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `Variable | Entity | None` — The `Variable`/`Entity` at the root of *expression*'s chain, else

**Implementation Details:**
- Key calls: `isinstance`, `unwrap_result_quantifiers`, `chain_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:328 (InferencePlanner._discover_antecedents)`

#### `InferencePlanner._extract_root_info`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:L444-L464`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py#L444-L464) (21 LOC)

```python
def _extract_root_info(self, *, root: Variable | Entity) -> tuple[str, list[SymbolicExpression]]
```

**Explanation:** >>> planner = InferencePlanner(node=entity(variable(Robot, [])))
>>> type_name, conditions = planner._extract_root_info(root=variable(Robot, []))
>>> (type_name, len(conditions))
('Robot', 0)

**Parameters:**
- `root`: `Variable | Entity`

**Returns:** `tuple[str, list[SymbolicExpression]]` — `(type_name, own_conditions)` for a root variable or entity.

**Implementation Details:**
- Key calls: `isinstance`, `FallbackNouns.VARIABLE.name_of`, `root.build`, `FallbackNouns.ENTITY.name_of`, `flatten_operands`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:331 (InferencePlanner._discover_antecedents)`
