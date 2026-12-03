[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.eql_interface`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py) (1854 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 20 classes, 1 top-level functions, 80 total functions/methods (79 active, 0 test-only, 1 unreferenced)

## Overview

Implements the EQL-to-SQLAlchemy compiler and evaluator (`EQLTranslator`, `eql_to_sql`, and `SQLAlchemyBackend`) together with helper components (`VariableTypeExtractor`, `AttributeChainResolver`, `RelationshipResolver`, `OperatorMapper`, `DomainValueExtractor`, `JoinManager`) and eleven structured translation error dataclasses (`EQLTranslationError` hierarchy). Translates EQL `Entity`, `SetOf`, `Match`, logical operators (`AND`, `OR`, `Not`, correlated `Exists`), `Comparator`s (equality joins, comparisons, `contains`/`in_`/`not_contains`), `CaseWhen`, aggregators (`CountAll`, `Count`, `Max`, `Min`, `Average`, `Sum`), and `WHERE`/`GROUP BY`/`HAVING`/`ORDER BY`/`LIMIT`/`DISTINCT` clauses into native SQLAlchemy `Select` queries with support for open classes (`StoredObjectDAO`), secondary-base part tables, and generic subclass column coalescing.

> **Module docstring:** Translation of EQL queries into SQLAlchemy selections over the ORM's data access
objects.

## Contents

- **Top-Level Functions:** [`eql_to_sql`](#eql_to_sql)
- **Classes:** [`EQLTranslationError`](#class-eqltranslationerror) (1 methods), [`UnsupportedQueryTypeError`](#class-unsupportedquerytypeerror) (2 methods), [`UnsupportedNestedQueryError`](#class-unsupportednestedqueryerror) (2 methods), [`UnsupportedOperatorError`](#class-unsupportedoperatorerror) (2 methods), [`UnsupportedQuantifierError`](#class-unsupportedquantifiererror) (2 methods), [`AttributeResolutionError`](#class-attributeresolutionerror) (0 methods), [`AttributeChainRootHasNoTypeError`](#class-attributechainroothasnotypeerror) (2 methods), [`DAOAttributeResolutionError`](#class-daoattributeresolutionerror) (2 methods), [`MissingRelationshipError`](#class-missingrelationshiperror) (2 methods), [`NonRelationshipInChainError`](#class-nonrelationshipinchainerror) (2 methods), [`MissingColumnError`](#class-missingcolumnerror) (2 methods), [`EmptyAttributeChainError`](#class-emptyattributechainerror) (1 methods), [`VariableTypeExtractor`](#class-variabletypeextractor) (1 methods), [`AttributeChainResolver`](#class-attributechainresolver) (2 methods), [`RelationshipResolver`](#class-relationshipresolver) (2 methods), [`OperatorMapper`](#class-operatormapper) (2 methods), [`DomainValueExtractor`](#class-domainvalueextractor) (3 methods), [`JoinManager`](#class-joinmanager) (5 methods), [`EQLTranslator`](#class-eqltranslator) (43 methods), [`SQLAlchemyBackend`](#class-sqlalchemybackend) (1 methods)

## Top-Level Functions

### `eql_to_sql`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1789-L1828`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1789-L1828) (40 LOC)

```python
def eql_to_sql(query: HasExpression, session: Session, *, result_loading: ResultLoading | None=None) -> EQLTranslator
```

**Explanation:** Primary public entry point (used cross-package and across 79 test calls) that unwraps an EQL query or `Match` via `query._get_expression_()` (raising `UnsupportedQueryTypeError` if not a `Query`), calls `expression.build()`, constructs an `EQLTranslator` with `result_loading` (defaulting to `ResultLoading.from_query`), executes `translate()`, and returns the translator holding `.sql_query` and `.evaluate()`.

**Contract (Docstring):** Translate an EQL query, or an object standing for one such as a match, to SQL.

.. code-block:: python

    translator = eql_to_sql(query, session)

    # Joined into another query as common table expression:
    large_bodies = eql_to_sql(inner_query, session).sql_query.cte("large_bodies")
    outer_translator = eql_to_sql(outer_query, session)
    outer_translator.sql_query = (
        outer_translator.sql_query
        .join(large_bodies, large_bodies.c.database_id == ContainerDAO.database_id)
    )

**Parameters:**
- `query`: `HasExpression` — The EQL query, or the object standing for it
- `session`: `Session` — The SQLAlchemy session
- `result_loading`: `ResultLoading | None` = `None` — How the evaluation loads the selected objects; by default the one `ResultLoading.from_query` picks for *query*.

**Returns:** `EQLTranslator` — The translator holding the translated query

**Implementation Details:**
- Key calls: `result.translate`, `EQLTranslator`, `ResultLoading.from_query`, `expression.build`, `isinstance`, `UnsupportedQueryTypeError`, `query._get_expression_`
- Raises: `UnsupportedQueryTypeError` (When *query* stands for an expression that is not a query.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 79)
- Cross-package callers: `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/querying.py:511 (run_experiment)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1847 (SQLAlchemyBackend._evaluate)`
- Test references: `test/krrood_test/test_ormatic/test_eql.py:74 (test_translate_simple_greater)`, `test/krrood_test/test_ormatic/test_eql.py:105 (test_translate_or_condition)`, `test/krrood_test/test_ormatic/test_eql.py:148 (test_translate_join_one_to_one)`, `test/krrood_test/test_ormatic/test_eql.py:185 (test_translate_in_operator)`, `test/krrood_test/test_ormatic/test_eql.py:224 (test_the_quantifier)` (+74 more)

## Classes

### Class `EQLTranslationError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L84-L91`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L84-L91) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Base class for errors raised when an EQL expression cannot be translated into
SQLAlchemy.

#### `EQLTranslationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L90-L91`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L90-L91) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `krrood.ormatic.eql_interface.UnsupportedQueryTypeError.suggest_correction`, `krrood.ormatic.eql_interface.UnsupportedNestedQueryError.suggest_correction`, `krrood.ormatic.eql_interface.UnsupportedOperatorError.suggest_correction`, `krrood.ormatic.eql_interface.UnsupportedQuantifierError.suggest_correction`, `krrood.ormatic.eql_interface.AttributeChainRootHasNoTypeError.suggest_correction`, `krrood.ormatic.eql_interface.MissingRelationshipError.suggest_correction`, `krrood.ormatic.eql_interface.NonRelationshipInChainError.suggest_correction`, `krrood.ormatic.eql_interface.MissingColumnError.suggest_correction`

### Class `UnsupportedQueryTypeError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L95-L112`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L95-L112) | **Bases:** `EQLTranslationError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when an EQL expression node has no SQLAlchemy translation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `SymbolicExpression` | *(required)* | The EQL expression node whose type is not supported. |

#### `UnsupportedQueryTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L105-L106`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L105-L106) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedQueryTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L108-L112`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L108-L112) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedNestedQueryError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L116-L138`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L116-L138) | **Bases:** `EQLTranslationError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Raised when a query selected by another query, such as the query of a match wrapped
in `entity()`, states a modifier its translation would lose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Entity` | *(required)* | The selected query whose modifiers cannot be translated. |

#### `UnsupportedNestedQueryError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L127-L131`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L127-L131) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedNestedQueryError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L133-L138`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L133-L138) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Overrides `EQLTranslationError.suggest_correction` to move the modifiers
to the outer query.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedOperatorError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L142-L158`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L142-L158) | **Bases:** `EQLTranslationError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when an EQL operator has no SQLAlchemy translation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation` | `Callable[[Any, Any], bool]` | *(required)* | The operator callable that could not be mapped to a SQLAlchemy expression. |

#### `UnsupportedOperatorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L152-L153`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L152-L153) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedOperatorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L155-L158`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L155-L158) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedQuantifierError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L162-L176`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L162-L176) | **Bases:** `EQLTranslationError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when an EQL result quantifier cannot be evaluated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quantifier_type` | `type[ResultQuantifier]` | *(required)* | The result-quantifier kind that has no evaluation strategy. |

#### `UnsupportedQuantifierError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L172-L173`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L172-L173) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedQuantifierError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L175-L176`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L175-L176) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AttributeResolutionError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L180-L184`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L180-L184) | **Bases:** `EQLTranslationError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Base class for errors raised when an EQL attribute chain cannot be resolved to a
column.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AttributeChainRootHasNoTypeError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L188-L205`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L188-L205) | **Bases:** `AttributeResolutionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when the root of an attribute chain carries no python type to resolve a DAO
from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute` | `Attribute` | *(required)* | The attribute chain whose root variable has no associated class. |

#### `AttributeChainRootHasNoTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L199-L202`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L199-L202) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AttributeChainRootHasNoTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L204-L205`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L204-L205) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DAOAttributeResolutionError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L209-L236`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L209-L236) | **Bases:** `AttributeResolutionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Base class for attribute resolution errors that reference a specific DAO attribute.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dao_class` | `type` | *(required)* | The DAO class involved in the failed resolution. |
| `attribute_name` | `str` | *(required)* | The attribute name that could not be resolved on the DAO class. |

#### `DAOAttributeResolutionError.mapped_column_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L224-L228`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L224-L228) (5 LOC)

```python
def mapped_column_names(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — The names of all columns mapped on the DAO class.

**Implementation Details:**
- Key calls: `sorted`, `sqlalchemy.inspection.inspect(self.dao_class).columns.keys`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:291 (MissingColumnError.suggest_correction)`

#### `DAOAttributeResolutionError.mapped_relationship_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L230-L236`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L230-L236) (7 LOC)

```python
def mapped_relationship_names(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — The names of all relationships mapped on the DAO class.

**Implementation Details:**
- Key calls: `sorted`, `sqlalchemy.inspection.inspect(self.dao_class).relationships.keys`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:249 (MissingRelationshipError.suggest_correction)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:269 (NonRelationshipInChainError.suggest_correction)`

### Class `MissingRelationshipError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L240-L252`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L240-L252) | **Bases:** `DAOAttributeResolutionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when an attribute chain hop expects a relationship the DAO does not define.

#### `MissingRelationshipError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L245-L246`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L245-L246) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingRelationshipError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L248-L252`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L248-L252) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `self.mapped_relationship_names`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonRelationshipInChainError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L256-L278`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L256-L278) | **Bases:** `DAOAttributeResolutionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when a non-final attribute in a chain is a plain column rather than a
relationship.

#### `NonRelationshipInChainError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L262-L266`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L262-L266) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonRelationshipInChainError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L268-L278`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L268-L278) (11 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `self.mapped_relationship_names`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingColumnError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L282-L291`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L282-L291) | **Bases:** `DAOAttributeResolutionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when the leaf of an attribute chain is not a column on the DAO.

#### `MissingColumnError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L287-L288`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L287-L288) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingColumnError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L290-L291`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L290-L291) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `self.mapped_column_names`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.eql_interface.EQLTranslationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyAttributeChainError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L295-L314`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L295-L314) | **Bases:** `AttributeResolutionError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when an attribute chain yields no attribute names to walk.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dao_class` | `type` | *(required)* | The DAO class the empty chain started from. |
| `attribute_names` | `list[str]` | *(required)* | The (empty) list of attribute names collected from the chain. |

#### `EmptyAttributeChainError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L310-L314`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L310-L314) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `VariableTypeExtractor`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L318-L339`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L318-L339) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Extracts underlying Variable and its python type from a leaf-like node.

#### `VariableTypeExtractor.extract`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L323-L339`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L323-L339) (17 LOC)

```python
def extract(self, *, node: Any) -> tuple[Variable | None, type | None]
```

**Explanation:** Extract variable and type from a node.

**Parameters:**
- `node`: `Any` — The node to extract from

**Returns:** `tuple[Variable | None, type | None]` — Tuple of (variable, type)

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 32)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:359 (AttributeChainResolver.extract_leaf_variable)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:373 (AttributeChainResolver.extract_base_dao)`
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:68 (test_a_class_records_its_named_superclass)`, `test/krrood_test/test_ontomatic/test_extraction.py:77 (test_a_class_without_a_superclass_derives_from_symbol)`, `test/krrood_test/test_ontomatic/test_extraction.py:86 (test_a_class_keeps_its_label_and_comment)`, `test/krrood_test/test_ontomatic/test_extraction.py:132 (test_a_class_records_the_named_classes_it_is_disjoint_with)`, `test/krrood_test/test_ontomatic/test_extraction.py:143 (test_a_class_records_the_named_classes_it_is_equivalent_to)` (+27 more)

### Class `AttributeChainResolver`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L343-L378`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L343-L378) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Resolves attribute chains for EQL Attribute expressions.

#### `AttributeChainResolver.extract_leaf_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L348-L360`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L348-L360) (13 LOC)

```python
def extract_leaf_variable(self, *, attribute: Attribute) -> Any
```

**Explanation:** Extract the leaf variable from an attribute chain.

**Parameters:**
- `attribute`: `Attribute` — The attribute to extract from

**Returns:** `Any` — The leaf variable or node

**Implementation Details:**
- Key calls: `extractor.extract`, `isinstance`, `VariableTypeExtractor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1323 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1324 (EQLTranslator._handle_attribute_equality_join)`

#### `AttributeChainResolver.extract_base_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L362-L378`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L362-L378) (17 LOC)

```python
def extract_base_dao(self, *, attribute: Attribute) -> type | None
```

**Explanation:** Extract the base DAO class from an attribute chain.

**Parameters:**
- `attribute`: `Attribute` — The attribute to extract from

**Returns:** `type | None` — The DAO class or None

**Implementation Details:**
- Key calls: `get_mapping_data_access_object_class`, `extractor.extract`, `isinstance`, `VariableTypeExtractor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:886 (EQLTranslator._find_dao_in_expression)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1289 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1325 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1326 (EQLTranslator._handle_attribute_equality_join)`

### Class `RelationshipResolver`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L382-L434`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L382-L434) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Resolves relationships and foreign keys for DAO classes.

#### `RelationshipResolver.resolve_relationship_and_foreign_key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L387-L407`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L387-L407) (21 LOC)

```python
def resolve_relationship_and_foreign_key(self, *, dao_class: type, attribute_name: str) -> tuple[Any, Any]
```

**Explanation:** Resolve the relationship and foreign key column for a DAO attribute.

**Parameters:**
- `dao_class`: `type` — The DAO class
- `attribute_name`: `str` — The attribute name

**Returns:** `tuple[Any, Any]` — Tuple of (relationship, foreign_key_column)

**Implementation Details:**
- Key calls: `getattr`, `next`, `iter`, `self._find_relationship`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1297 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1334 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1338 (EQLTranslator._handle_attribute_equality_join)`

#### `RelationshipResolver._find_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L409-L434`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L409-L434) (26 LOC)

```python
def _find_relationship(self, *, mapper: Any, attribute_name: str) -> Any
```

**Explanation:** Looks up a SQLAlchemy relationship named `attribute_name` on either a plain `Mapper` or an `AliasedInsp` (accessing `mapper.mapper.relationships`). Checks direct key lookup first and falls back to linear scan by `rel.key`, returning `None` if no relationship matches.

**Contract (Docstring):** Find a relationship by name in a mapper or aliased mapper.

**Parameters:**
- `mapper`: `Any` — The SQLAlchemy mapper or alias inspection
- `attribute_name`: `str` — The attribute name to find

**Returns:** `Any` — The relationship or None

**Implementation Details:**
- Key calls: `relationships.get`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:398 (RelationshipResolver.resolve_relationship_and_foreign_key)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:777 (EQLTranslator._translate_entity_from_attribute)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1548 (EQLTranslator._walk_attribute_chain)`

### Class `OperatorMapper`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L438-L497`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L438-L497) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Maps EQL operators to SQLAlchemy expressions.

#### `OperatorMapper.map_comparison_operator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L443-L467`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L443-L467) (25 LOC)

```python
def map_comparison_operator(self, *, operation: Any, left: Any, right: Any) -> Any
```

**Explanation:** Maps Python/EQL comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`, checked both by `operator` identity and `__name__`) onto SQLAlchemy column comparison expressions, raising `UnsupportedOperatorError` for any unsupported callable.

**Contract (Docstring):** Map a comparison operator to a SQLAlchemy expression.

**Parameters:**
- `operation`: `Any` — The operator
- `left`: `Any` — Left operand
- `right`: `Any` — Right operand

**Returns:** `Any` — SQLAlchemy expression

**Implementation Details:**
- Key calls: `UnsupportedOperatorError`
- Raises: `UnsupportedOperatorError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1239 (EQLTranslator.translate_comparator)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1751 (EQLTranslator._translate_exists_condition)`

#### `OperatorMapper.map_contains_operator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L469-L497`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L469-L497) (29 LOC)

```python
def map_contains_operator(self, *, operation: Any, left: Any, right: Any) -> Any
```

**Explanation:** Translates EQL `contains`, `not_contains`, and `in_` operations into SQLAlchemy predicates, handling list/tuple/set membership (`in_`), substring searches (`column.contains`, `LIKE`, or `func.instr(...) > 0`), and constant string checks (`literal(right in left)`), wrapping the expression in `sa_not` when `operator_name == 'not_contains'`.

**Contract (Docstring):** Map a contains operator to a SQLAlchemy expression.

**Parameters:**
- `operation`: `Any` — The operator
- `left`: `Any` — Left operand
- `right`: `Any` — Right operand

**Returns:** `Any` — SQLAlchemy expression

**Implementation Details:**
- Key calls: `sa_not`, `isinstance`, `right.in_`, `left.in_`, `func.instr`, `literal`, `hasattr`, `left.contains`, `left.like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1476 (EQLTranslator._handle_contains_operator)`

### Class `DomainValueExtractor`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L501-L578`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L501-L578) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Extracts values from EQL Variable/Literal domains.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `session` | `Session` | *(required)* |  |

#### `DomainValueExtractor.extract_from_literal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L508-L530`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L508-L530) (23 LOC)

```python
def extract_from_literal(self, *, literal_node: Literal) -> Any
```

**Explanation:** Extract values from a Literal node.

**Parameters:**
- `literal_node`: `Literal` — The Literal node

**Returns:** `Any` — The extracted value(s)

**Implementation Details:**
- Key calls: `hasattr`, `len`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1431 (EQLTranslator._translate_comparator_operand)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1462 (EQLTranslator._handle_contains_operator)`

#### `DomainValueExtractor.extract_from_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L532-L557`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L532-L557) (26 LOC)

```python
def extract_from_variable(self, *, variable: Variable) -> Any
```

**Explanation:** Extracts a bindable scalar or database ID from an EQL `Variable`'s domain when it appears as a comparator operand. Reads the first sample from `_values_domain_.listed_values`, returns it directly for `Literal`s or unmapped Python types, extracts `.id` if it is already a DAO instance, or queries the session via `_resolve_dao_instance` (matching `id_` or `name`) to obtain the persisted row identifier.

**Contract (Docstring):** Extract a value from a Variable domain.

**Parameters:**
- `variable`: `Variable` — The Variable

**Returns:** `Any` — The extracted value

**Implementation Details:**
- Key calls: `self._resolve_dao_instance`, `isinstance`, `hasattr`, `get_data_access_object_class`, `type`, `next`, `iter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1438 (EQLTranslator._translate_comparator_operand)`

#### `DomainValueExtractor._resolve_dao_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L559-L578`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L559-L578) (20 LOC)

```python
def _resolve_dao_instance(self, *, sample: Any, dao_class: type) -> Any
```

**Explanation:** Resolve a DAO instance from a sample entity.

**Parameters:**
- `sample`: `Any` — The sample entity
- `dao_class`: `type` — The DAO class

**Returns:** `Any` — The DAO id or the sample itself

**Implementation Details:**
- Key calls: `self.session.query(dao_class).filter_by(**filters).first`, `self.session.query(dao_class).filter_by`, `self.session.query`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:557 (DomainValueExtractor.extract_from_variable)`

### Class `JoinManager`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L582-L637`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L582-L637) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Manages JOIN operations for the EQL translator.

Tracks both which relationship paths have been joined and the SQLAlchemy alias used
for each path so that downstream column references can bind to the correct FROM
element without triggering implicit joins.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aliases_by_path` | `dict[tuple[type, str], Any]` | `field(default_factory=dict)` |  |
| `joined_tables` | `set[type]` | `field(default_factory=set)` |  |

#### `JoinManager.add_path_join`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L594-L604`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L594-L604) (11 LOC)

```python
def add_path_join(self, *, dao_class: type, attribute_name: str, alias: Any) -> None
```

**Explanation:** Register a path-based JOIN and its alias.

**Parameters:**
- `dao_class`: `type` — The DAO class
- `attribute_name`: `str` — The attribute name
- `alias`: `Any` — The SQLAlchemy aliased entity used for the join

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1661 (EQLTranslator._join_on_id)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1705 (EQLTranslator._apply_relationship_join)`

#### `JoinManager.is_path_joined`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L606-L614`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L606-L614) (9 LOC)

```python
def is_path_joined(self, *, dao_class: type, attribute_name: str) -> bool
```

**Explanation:** Check if a path has already been joined.

**Parameters:**
- `dao_class`: `type` — The DAO class
- `attribute_name`: `str` — The attribute name

**Returns:** `bool` — True if already joined

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1651 (EQLTranslator._join_on_id)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1683 (EQLTranslator._apply_relationship_join)`

#### `JoinManager.get_alias_for_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L616-L620`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L616-L620) (5 LOC)

```python
def get_alias_for_path(self, *, dao_class: type, attribute_name: str) -> Any
```

**Explanation:** Get the alias associated with a previously joined path.

**Parameters:**
- `dao_class`: `type`
- `attribute_name`: `str`

**Returns:** `Any` — Returns `self.aliases_by_path.get((dao_class, attribute_name))`.

**Implementation Details:**
- Key calls: `self.aliases_by_path.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1654 (EQLTranslator._join_on_id)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1687 (EQLTranslator._apply_relationship_join)`

#### `JoinManager.add_table_join`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L622-L628`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L622-L628) (7 LOC)

```python
def add_table_join(self, *, dao_class: type) -> None
```

**Explanation:** Register a table-level JOIN.

**Parameters:**
- `dao_class`: `type` — The DAO class

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.joined_tables.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1317 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1312 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1382 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1709 (EQLTranslator._apply_relationship_join)`

#### `JoinManager.is_table_joined`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L630-L637`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L630-L637) (8 LOC)

```python
def is_table_joined(self, *, dao_class: type) -> bool
```

**Explanation:** Check if a table has already been joined.

**Parameters:**
- `dao_class`: `type` — The DAO class

**Returns:** `bool` — True if already joined

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1314 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1309 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1370 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1364 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1379 (EQLTranslator._handle_attribute_equality_join)`

### Class `EQLTranslator`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L641-L1786`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L641-L1786) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Translate an EQL query into an SQLAlchemy query.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `eql_query` | `Query` | *(required)* |  |
| `session` | `Session` | *(required)* |  |
| `sql_query` | `Select \| None` | `None` |  |
| `join_manager` | `JoinManager` | `field(default_factory=JoinManager)` |  |
| `result_loading` | `ResultLoading` | `field(default_factory=ResultLoading)` | How the evaluation loads the objects the query selects. |
| `ordering_column` | `ColumnElement \| None` | `None` | The column the translated query orders by, without its direction. |

#### `EQLTranslator.quantifier_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L662-L666`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L662-L666) (5 LOC)

```python
@property
def quantifier_type(self) -> type[ResultQuantifier]
```

**Explanation:** Read-only property returning `self.eql_query._quantifier_builder_.type`.

**Returns:** `type[ResultQuantifier]` — The result-quantifier kind (`An` / `The`) requested by the query.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:979 (EQLTranslator._evaluate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:978 (EQLTranslator._evaluate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:986 (EQLTranslator._evaluate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:991 (EQLTranslator._evaluate_entity)`
- Test references: `test/krrood_test/test_eql/test_result_transformers.py:28 (test_result_stages_reports_the_quantifier_kind)`, `test/krrood_test/test_eql/test_result_transformers.py:34 (test_result_stages_reports_the_quantifier_kind)`

#### `EQLTranslator.select_like`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L669-L673`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L669-L673) (5 LOC)

```python
@property
def select_like(self) -> Query
```

**Explanation:** Get the select-like expression from the query.

**Returns:** `Query` — Returns `self.eql_query`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:707 (EQLTranslator._translate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:816 (EQLTranslator._translate_set_of)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:969 (EQLTranslator.evaluate)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1078 (EQLTranslator._evaluate_set_of)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1349 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1346 (EQLTranslator._handle_attribute_equality_join)`

#### `EQLTranslator.root_condition`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L676-L680`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L676-L680) (5 LOC)

```python
@property
def root_condition(self) -> SymbolicExpression
```

**Explanation:** Get the root condition from the query.

**Returns:** `SymbolicExpression` — Returns `self.eql_query._conditions_root_`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EQLTranslator._require_dao_class`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L683-L693`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L683-L693) (11 LOC)

```python
@staticmethod
def _require_dao_class(*, domain_type: type) -> type
```

**Explanation:** Resolve the DAO class for a domain type, raising when none exists.

**Parameters:**
- `domain_type`: `type` — The domain type whose DAO is required.

**Returns:** `type` — Returns `dao_class`.

**Implementation Details:**
- Key calls: `NoDAOFoundForTypeError`, `get_mapping_data_access_object_class`
- Raises: `NoDAOFoundForTypeError` (When the type has no associated DAO.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:713 (EQLTranslator._translate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:770 (EQLTranslator._translate_entity_from_attribute)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:824 (EQLTranslator._translate_set_of)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1348 (EQLTranslator._handle_attribute_equality_join)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1493 (EQLTranslator.translate_attribute)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1640 (EQLTranslator._join_declared_type)` (+1 more)

#### `EQLTranslator.translate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L695-L701`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L695-L701) (7 LOC)

```python
def translate(self) -> None
```

**Explanation:** Dispatches top-level EQL query translation by inspecting `self.eql_query`: delegates `Entity` queries to `_translate_entity()` and `SetOf` queries to `_translate_set_of()`, raising `UnsupportedQueryTypeError` for any other node type.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `self._translate_entity`, `self._translate_set_of`, `UnsupportedQueryTypeError`
- Raises: `UnsupportedQueryTypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:750 (EQLTranslator._translate_entity_from_selected_query)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1827 (eql_to_sql)`

#### `EQLTranslator._translate_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L703-L724`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L703-L724) (22 LOC)

```python
def _translate_entity(self) -> None
```

**Explanation:** Translate the EQL query to SQL.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `self._apply_clauses`, `isinstance`, `self._translate_entity_from_selected_query`, `self._translate_entity_from_attribute`, `self._require_dao_class`, `select`, `get_part_class`, `self.sql_query.join(StoredObjectDAO, StoredObjectDAO.database_id == selected_dao.database_id).with_only_columns`, `self.sql_query.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:697 (EQLTranslator.translate)`

#### `EQLTranslator._translate_entity_from_selected_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L726-L751`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L726-L751) (26 LOC)

```python
def _translate_entity_from_selected_query(self, *, query: Entity) -> None
```

**Explanation:** Translates nested `entity(inner_query)` expressions (such as `entity(a(Drawer)(body=...))`) by recursively running a child `EQLTranslator` sharing `self.join_manager` and adopting its `sql_query`. Guards against silent loss of inner modifiers by raising `UnsupportedNestedQueryError` if the inner `Entity` specifies `limit`, `order_by`, `group_by`, `having`, `distinct`, or any quantifier other than `An`.

**Contract (Docstring):** Translate `entity(query)`, such as `entity(a(Drawer)(body=...))`, into the
selection of *query* restricted by its conditions.

**Parameters:**
- `query`: `Entity` — The query the outer query selects.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `selected_query_translator.translate`, `EQLTranslator`, `issubclass`, `UnsupportedNestedQueryError`
- Raises: `UnsupportedNestedQueryError` (When *query* states a modifier besides its conditions.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:709 (EQLTranslator._translate_entity)`

#### `EQLTranslator._translate_entity_from_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L753-L791`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L753-L791) (39 LOC)

```python
def _translate_entity_from_attribute(self, *, attribute: Attribute) -> None
```

**Explanation:** Translates `entity(var.rel1.rel2...)` queries whose selected variable is an `Attribute` chain. Resolves the root DAO class, initializes `select(current_dao)`, walks each attribute hop while applying aliased relationship joins via `_apply_relationship_join` (raising `MissingRelationshipError` if a hop is not a relationship), and projects only the final joined target DAO via `with_only_columns(current_dao)`.

**Contract (Docstring):** Translate `entity(n.attr1.attr2...)` when the selected variable is an
attribute chain.

Walks every hop in the chain from the root DAO outward, building JOIN clauses
via `_apply_relationship_join` so that path tracking is consistent with
subsequent WHERE clause translations that traverse the same chain.

**Parameters:**
- `attribute`: `Attribute` — The outermost `Attribute` node used as selected variable.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `self.sql_query.with_only_columns`, `sqlalchemy.inspection.inspect`, `rel_resolver._find_relationship`, `MissingRelationshipError`, `self._apply_relationship_join`, `select`, `RelationshipResolver`, `self._require_dao_class`, `self._extract_base_class`, `self._collect_attribute_chain`
- Raises: `MissingRelationshipError` (When any hop in the chain is not a relationship.); `NoDAOFoundForTypeError` (When the root variable type has no DAO.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:711 (EQLTranslator._translate_entity)`

#### `EQLTranslator._translate_set_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L793-L845`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L793-L845) (53 LOC)

```python
def _translate_set_of(self) -> None
```

**Explanation:** Translates multi-column `set_of(...)` EQL queries into SQLAlchemy `Select` statements. When all selected items are plain entity `Variable`s, selects all corresponding DAO classes directly; when selecting attributes, aggregates, or `CaseWhen` expressions, infers a base DAO from the selected expressions or falls back to scanning the `WHERE` clause (`_extract_dao_from_where_clause`, raising `NoDAOFoundForSelectionError` if none is found), projects the translated column expressions, and applies all query clauses.

**Contract (Docstring):** Translate logic for set_of() queries.

Supports two cases:

Case 1 — Attribute variables:

.. code-block:: python

    b = variable(type_=Body, domain=[])
    query = an(set_of(b.size, b.name))
    # → SELECT size, name FROM BodyDAO

Case 2 — Entity variables:

.. code-block:: python

    C = variable(Container, domain=world.bodies)
    H = variable(Handle, domain=world.bodies)
    query = an(set_of(C, H).where(C == FC.parent))
    # → SELECT ContainerDAO.*, HandleDAO.* FROM ... JOIN ...

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `self._apply_clauses`, `self._require_dao_class`, `select`, `self._extract_dao_from_expression`, `self._extract_dao_from_where_clause`, `NoDAOFoundForSelectionError`, `self._translate_comparator_operand`, `self.sql_query.with_only_columns`, `all`, `isinstance`
- Raises: `NoDAOFoundForSelectionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:699 (EQLTranslator.translate)`

#### `EQLTranslator._extract_dao_from_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L847-L861`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L847-L861) (15 LOC)

```python
def _extract_dao_from_expression(self, *, expression: Any) -> type | None
```

**Explanation:** Extract the base DAO class from an expression node.

Handles Attribute chains and CaseWhen nodes.

**Parameters:**
- `expression`: `Any`

**Returns:** `type | None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `hasattr`, `self._extract_dao_from_expression`, `AttributeChainResolver`, `resolver.extract_base_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:830 (EQLTranslator._translate_set_of)`

#### `EQLTranslator._extract_dao_from_where_clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L863-L876`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L863-L876) (14 LOC)

```python
def _extract_dao_from_where_clause(self) -> type | None
```

**Explanation:** Extract a base DAO class by scanning the WHERE clause for variable types.

Used as a fallback when the selected expressions (e.g. `count_all()`) carry no
DAO information of their own.

**Returns:** `type | None` — The first DAO class found in the WHERE clause, or None.

**Implementation Details:**
- Key calls: `self._find_dao_in_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:835 (EQLTranslator._translate_set_of)`

#### `EQLTranslator._find_dao_in_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L878-L909`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L878-L909) (32 LOC)

```python
def _find_dao_in_expression(self, *, expression: Any) -> type | None
```

**Explanation:** Recursively traverses an arbitrary EQL expression tree (`Attribute`, `Variable`, `_child_`, `left`, `right`, `condition`, `then_value`, `else_value`, `_children_`) to locate the first DAO-mapped class referenced inside it. Used as a fallback by `_extract_dao_from_where_clause` for DAO-less projections like `set_of(count_all())`.

**Contract (Docstring):** Recursively walk an EQL expression tree to find the first DAO-bearing variable.

**Parameters:**
- `expression`: `Any` — The EQL expression node to search.

**Returns:** `type | None` — The first DAO class found, or None.

**Implementation Details:**
- Recursive implementation.
- Key calls: `hasattr`, `self._find_dao_in_expression`, `getattr`, `isinstance`, `get_mapping_data_access_object_class`, `AttributeChainResolver().extract_base_dao`, `AttributeChainResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:874 (EQLTranslator._extract_dao_from_where_clause)`

#### `EQLTranslator._apply_clauses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L911-L956`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L911-L956) (46 LOC)

```python
def _apply_clauses(self) -> None
```

**Explanation:** Applies all optional query modifiers from `self.eql_query` onto `self.sql_query` in SQL clause order: translates and attaches `WHERE`, `GROUP BY` (for `Attribute` group keys), `HAVING`, `ORDER BY` (recording `self.ordering_column` for ID/type projection queries and applying `.desc()` if requested), `LIMIT`, and `DISTINCT`.

**Contract (Docstring):** Apply WHERE, GROUP BY, HAVING, ORDER BY and LIMIT to the SQL query.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.ordering_column`, `self.sql_query`
- Key calls: `self.sql_query.distinct`, `self.sql_query.limit`, `isinstance`, `self.translate_attribute`, `self._translate_comparator_operand`, `self.sql_query.order_by`, `self.ordering_column.desc`, `self.translate_query`, `self.sql_query.having`, `self.sql_query.group_by` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:715 (EQLTranslator._translate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:724 (EQLTranslator._translate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:845 (EQLTranslator._translate_set_of)`

#### `EQLTranslator.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L958-L971`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L958-L971) (14 LOC)

```python
def evaluate(self) -> list[Any]
```

**Explanation:** Executes the translated SQLAlchemy query inside `self.result_loading.create_evaluation_context(session=self.session)` (optionally enabling `GarbageCollectionPause` and `selectin_loading`) and delegates to `_evaluate_set_of()` for `SetOf` queries or `_evaluate_entity()` for `Entity` queries. Active cross-package API and heavily tested (65 test calls).

**Contract (Docstring):** Evaluate the translated SQL query.

For entity() queries, returns what `result_loading` asks for of every
selected object. For set_of() queries with multiple variables, returns a list of
dicts mapping each EQL variable to its corresponding DAO object.

**Returns:** `list[Any]` — Query results

**Implementation Details:**
- Key calls: `self.result_loading.create_evaluation_context`, `isinstance`, `self._evaluate_set_of`, `self._evaluate_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 65)
- Cross-package callers: `experiments/src/experiments/circuit_learning/database.py:81 (BenchmarkDatabase.run_records)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1106 (EQLTranslator.__iter__)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1854 (SQLAlchemyBackend._evaluate)`
- Test references: `test/krrood_test/test_ormatic/test_eql.py:79 (test_translate_simple_greater)`, `test/krrood_test/test_ormatic/test_eql.py:112 (test_translate_or_condition)`, `test/krrood_test/test_ormatic/test_eql.py:157 (test_translate_join_one_to_one)`, `test/krrood_test/test_ormatic/test_eql.py:190 (test_translate_in_operator)`, `test/krrood_test/test_ormatic/test_eql.py:232 (test_the_quantifier)` (+60 more)

#### `EQLTranslator._evaluate_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L973-L1007`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L973-L1007) (35 LOC)

```python
def _evaluate_entity(self) -> list[Any]
```

**Explanation:** Evaluates a translated `Entity` query respecting `self.quantifier_type` (`An` -> `.all()`, `The` -> `.one()`, raising `UnsupportedQuantifierError` otherwise) and `self.result_loading`. On the direct `loads_selected_rows` path, runs `session.scalars` with loader options and replaces `StoredObjectDAO` entries via `_object_daos`; on the two-phase ID/type path (`_select_ids_and_types`), either returns raw `database_id`s or delegates to `result_loading.load_selected_objects` (forcing `BOUND_IDS` whenever `LIMIT` is present so re-evaluation cannot drift).

**Returns:** `list[Any]` — What `result_loading` asks for of every object an entity() query selects, in its order.

**Implementation Details:**
- Key calls: `result_loading.load_selected_objects`, `replace`, `issubclass`, `rows.one`, `list`, `rows.all`, `self.session.execute`, `self._select_ids_and_types`, `self.session.scalars`, `self.sql_query.options` (+5 more)
- Raises: `UnsupportedQuantifierError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:971 (EQLTranslator.evaluate)`

#### `EQLTranslator._select_ids_and_types`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1009-L1025`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1009-L1025) (17 LOC)

```python
def _select_ids_and_types(self) -> Select
```

**Explanation:** Implementation defined in source.

**Returns:** `Select` — The translated query, selecting the `krrood.ormatic.stored_object.StoredObjectDAO.database_id` and `krrood.ormatic.stored_object.StoredObjectDAO.polymorphic_type` of every object instead of the object.

**Implementation Details:**
- Key calls: `self.sql_query.with_only_columns`, `selected_entity.database_id.label`, `selected_entity.polymorphic_type.label`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:989 (EQLTranslator._evaluate_entity)`

#### `EQLTranslator._build_loader_options_of_selected_classes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1027-L1039`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1027-L1039) (13 LOC)

```python
def _build_loader_options_of_selected_classes(self) -> tuple[Any, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[Any, ...]` — The loader options of `result_loading` for the objects the translated query selects as a whole.

**Implementation Details:**
- Key calls: `self.result_loading.build_loader_options`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:983 (EQLTranslator._evaluate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1086 (EQLTranslator._evaluate_set_of)`

#### `EQLTranslator._object_daos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1041-L1065`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1041-L1065) (25 LOC)

```python
def _object_daos(self, *, results: list[Any]) -> list[Any]
```

**Explanation:** Post-processes entity query results when selecting an open class whose SQL query projected `StoredObjectDAO` rows. Collects all `StoredObjectDAO` elements, batch-loads their concrete `DataAccessObject` instances in order via `StoredObjectDAO.object_daos(...)`, and splices them back into their exact result positions.

**Parameters:**
- `results`: `list[Any]` — The DAOs a query selected.

**Returns:** `list[Any]` — The results, with the rows in the table of every stored object that an open class's selection gives replaced by the DAOs of their objects.

**Implementation Details:**
- Key calls: `isinstance`, `next`, `iter`, `StoredObjectDAO.object_daos`, `self.result_loading.build_loader_options`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:988 (EQLTranslator._evaluate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:987 (EQLTranslator._evaluate_entity)`

#### `EQLTranslator._evaluate_set_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1067-L1100`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1067-L1100) (34 LOC)

```python
def _evaluate_set_of(self) -> list[Any]
```

**Explanation:** Executes a translated `SetOf` query and wraps each SQL result row into an EQL `UnificationDict` mapping each selected EQL variable or attribute expression to its corresponding DAO object or scalar column value. Raises `UnsupportedResultLoadingError` if `self.result_loading` requests non-default subclass loading or non-DAO result content.

**Contract (Docstring):** Evaluate a set_of() query.

For Attribute variables: returns a list of dicts mapping each EQL variable
to its corresponding column value.
For Entity variables: returns a list of dicts mapping each EQL variable
to its corresponding DAO object.

**Returns:** `list[Any]` — List of dicts mapping each variable to its value

**Implementation Details:**
- Key calls: `UnificationDict`, `zip`, `self.session.execute(self.sql_query.options(*self._build_loader_options_of_selected_classes())).all`, `self.session.execute`, `self.sql_query.options`, `self._build_loader_options_of_selected_classes`, `UnsupportedResultLoadingError`, `all`, `isinstance`
- Raises: `UnsupportedResultLoadingError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:970 (EQLTranslator.evaluate)`

#### `EQLTranslator.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1102-L1106`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1102-L1106) (5 LOC)

```python
def __iter__(self)
```

**Explanation:** Iterate over evaluation results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EQLTranslator.translate_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1108-L1136`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1108-L1136) (29 LOC)

```python
def translate_query(self, *, query: SymbolicExpression) -> Any | None
```

**Explanation:** Recursive pattern-matching (`match query`) AST dispatcher that translates EQL condition and expression nodes (`AND`, `OR`, `Not`, `EQLExists`, `Comparator`, `Attribute`, `Where`, `CaseWhen`, and bare `Variable` -> `None`) into SQLAlchemy boolean or column expressions, raising `UnsupportedQueryTypeError` for unrecognized node types.

**Contract (Docstring):** Translate an EQL query expression to SQL.

**Parameters:**
- `query`: `SymbolicExpression` — The EQL query expression

**Returns:** `Any | None` — SQLAlchemy expression or None

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.translate_and`, `self.translate_or`, `self.translate_query`, `sa_not`, `self._translate_exists`, `self.translate_comparator`, `self.translate_attribute`, `self.translate_case_when`, `UnsupportedQueryTypeError`
- Raises: `UnsupportedQueryTypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:916 (EQLTranslator._apply_clauses)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:930 (EQLTranslator._apply_clauses)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1142 (EQLTranslator.translate_case_when)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1191 (EQLTranslator._collect_logical_parts)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1183 (EQLTranslator._collect_logical_parts)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1182 (EQLTranslator._collect_logical_parts)` (+6 more)

#### `EQLTranslator.translate_case_when`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1138-L1150`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1138-L1150) (13 LOC)

```python
def translate_case_when(self, *, query: CaseWhen) -> Any
```

**Explanation:** Translate EQL-node CaseWhen in a native SQLAlchemy case()-construct.

**Parameters:**
- `query`: `CaseWhen`

**Returns:** `Any` — Returns `case((compiled_condition, compiled_then), else_=compiled_else)`.

**Implementation Details:**
- Key calls: `case`, `self._translate_comparator_operand`, `self.translate_query`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1132 (EQLTranslator.translate_query)`

#### `EQLTranslator.translate_and`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1152-L1160`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1152-L1160) (9 LOC)

```python
def translate_and(self, *, query: AND) -> Any | None
```

**Explanation:** Translate an eql.AND query into an sql.AND.

**Parameters:**
- `query`: `AND` — EQL query

**Returns:** `Any | None` — SQL expression or None if all parts are handled via JOINs.

**Implementation Details:**
- Key calls: `self._combine_logical_parts`, `self._collect_logical_parts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1117 (EQLTranslator.translate_query)`

#### `EQLTranslator.translate_or`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1162-L1170`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1162-L1170) (9 LOC)

```python
def translate_or(self, *, query: OR) -> Any | None
```

**Explanation:** Translate an eql.OR query into an sql.OR.

**Parameters:**
- `query`: `OR` — EQL query

**Returns:** `Any | None` — SQL expression or None if all parts are handled via JOINs.

**Implementation Details:**
- Key calls: `self._combine_logical_parts`, `self._collect_logical_parts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1119 (EQLTranslator.translate_query)`

#### `EQLTranslator._collect_logical_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1172-L1195`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1172-L1195) (24 LOC)

```python
def _collect_logical_parts(self, *, query: Any) -> list[Any]
```

**Explanation:** Collect parts from a binary logical expression.

**Parameters:**
- `query`: `Any` — The logical expression (AND/OR)

**Returns:** `list[Any]` — List of translated parts

**Implementation Details:**
- Key calls: `hasattr`, `self.translate_query`, `parts.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1159 (EQLTranslator.translate_and)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1169 (EQLTranslator.translate_or)`

#### `EQLTranslator._combine_logical_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1197-L1209`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1197-L1209) (13 LOC)

```python
def _combine_logical_parts(self, *, parts: list[Any], combiner: Any) -> Any | None
```

**Explanation:** Combine logical parts using a combiner function.

**Parameters:**
- `parts`: `list[Any]` — List of parts to combine
- `combiner`: `Any` — The combining function (and_ or or_)

**Returns:** `Any | None` — Combined expression or None

**Implementation Details:**
- Key calls: `combiner`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1160 (EQLTranslator.translate_and)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1170 (EQLTranslator.translate_or)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1759 (EQLTranslator._translate_exists_condition)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1767 (EQLTranslator._translate_exists_condition)`

#### `EQLTranslator.translate_comparator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1211-L1241`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1211-L1241) (31 LOC)

```python
def translate_comparator(self, *, query: Comparator) -> Any | None
```

**Explanation:** Translates an EQL `Comparator` node into a SQLAlchemy predicate or explicit `JOIN`. First checks `_is_attribute_equality_join` and attempts `_handle_attribute_equality_join` (returning `None` if satisfied purely via a SQL `JOIN`); otherwise translates both operands via `_translate_comparator_operand` and routes membership/substring operators to `_handle_contains_operator` and ordering/equality operators to `OperatorMapper.map_comparison_operator`.

**Contract (Docstring):** Translate an eql.Comparator query into a SQLAlchemy expression.

**Parameters:**
- `query`: `Comparator` — The comparator query

**Returns:** `Any | None` — SQLAlchemy expression or None if handled via JOIN

**Implementation Details:**
- Key calls: `mapper.map_comparison_operator`, `OperatorMapper`, `self._handle_contains_operator`, `self._translate_comparator_operand`, `self._is_attribute_equality_join`, `self._handle_attribute_equality_join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1126 (EQLTranslator.translate_query)`

#### `EQLTranslator._is_attribute_equality_join`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1243-L1265`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1243-L1265) (23 LOC)

```python
def _is_attribute_equality_join(self, *, query: Comparator) -> bool
```

**Explanation:** Check if a comparator represents an attribute equality join.

**Parameters:**
- `query`: `Comparator` — The comparator query

**Returns:** `bool` — True if it's an attribute equality join

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1218 (EQLTranslator.translate_comparator)`

#### `EQLTranslator._handle_attribute_equality_join`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1267-L1384`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1267-L1384) (118 LOC)

```python
def _handle_attribute_equality_join(self, *, query: Comparator) -> bool | None
```

**Explanation:** Detects and emits explicit SQLAlchemy `JOIN`s for relational equality constraints between two EQL variables (`var == other.rel` or `a.rel1 == b.rel2`). Resolves the underlying DAO classes and foreign keys via `AttributeChainResolver` and `RelationshipResolver`, joins the unjoined table onto `self.sql_query` using `foreign_key == variable_dao.database_id` or `target_fk == source_fk`, registers it in `self.join_manager`, and returns `None` when tables are already joined so the caller falls back to a `WHERE` predicate.

**Contract (Docstring):** Handle an attribute equality join.

**Parameters:**
- `query`: `Comparator` — The comparator query

**Returns:** `bool | None` — True if JOIN was performed, None otherwise

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `self.join_manager.is_table_joined`, `self.sql_query.join`, `self.join_manager.add_table_join`, `isinstance`, `self._require_dao_class`, `rel_resolver.resolve_relationship_and_foreign_key`, `resolver.extract_base_dao`, `resolver.extract_leaf_variable`, `get_mapping_data_access_object_class`, `RelationshipResolver` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1219 (EQLTranslator.translate_comparator)`

#### `EQLTranslator._translate_comparator_operand`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1386-L1440`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1386-L1440) (55 LOC)

```python
def _translate_comparator_operand(self, *, operand: Any) -> Any
```

**Explanation:** Translates any leaf or aggregate operand of a comparator, `set_of` projection, `ORDER BY`, or `CaseWhen` branch into a SQLAlchemy expression or Python bind value. Handles `Attribute`, SQL aggregates (`CountAll`, `Count`, `Max`, `Min`, `Average`, `Sum`), nested `CaseWhen`, `Literal` (via `DomainValueExtractor.extract_from_literal`), and mapped or domain-backed `Variable`s (yielding `variable_dao.database_id` when mapped).

**Contract (Docstring):** Translate a comparator operand to SQL.

**Parameters:**
- `operand`: `Any` — The operand

**Returns:** `Any` — Translated SQL value or expression

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `get_mapping_data_access_object_class`, `DomainValueExtractor`, `extractor.extract_from_variable`, `extractor.extract_from_literal`, `self.translate_query`, `self._translate_comparator_operand`, `case`, `func.sum`, `func.avg` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:841 (EQLTranslator._translate_set_of)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:943 (EQLTranslator._apply_clauses)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1144 (EQLTranslator.translate_case_when)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1148 (EQLTranslator.translate_case_when)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1223 (EQLTranslator.translate_comparator)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1224 (EQLTranslator.translate_comparator)` (+2 more)

#### `EQLTranslator._handle_contains_operator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1442-L1478`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1442-L1478) (37 LOC)

```python
def _handle_contains_operator(self, *, query: Comparator, left: Any, right: Any, operator_name: str) -> Any
```

**Explanation:** Translates `contains`, `not_contains`, and `in_` comparators with a special-case fast path for `Literal` membership lists against an `Attribute` (`in_(values)`), unwrapping single-element nested lists/tuples while preserving substring semantics for single strings before falling back to `OperatorMapper.map_contains_operator`.

**Contract (Docstring):** Handle contains/in operators with special cases.

**Parameters:**
- `query`: `Comparator` — The comparator query
- `left`: `Any` — Left operand (translated)
- `right`: `Any` — Right operand (translated)
- `operator_name`: `str` — Name of the operator

**Returns:** `Any` — SQLAlchemy expression

**Implementation Details:**
- Key calls: `mapper.map_contains_operator`, `OperatorMapper`, `isinstance`, `DomainValueExtractor`, `extractor.extract_from_literal`, `len`, `self.translate_attribute`, `column.in_`, `sa_not`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1234 (EQLTranslator.translate_comparator)`

#### `EQLTranslator.translate_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1480-L1497`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1480-L1497) (18 LOC)

```python
def translate_attribute(self, *, query: Attribute) -> Any
```

**Explanation:** Translate an eql.Attribute query into a SQLAlchemy column.

**Parameters:**
- `query`: `Attribute` — The attribute query

**Returns:** `Any` — SQLAlchemy column expression

**Implementation Details:**
- Key calls: `self._walk_attribute_chain`, `self._require_dao_class`, `AttributeChainRootHasNoTypeError`, `self._extract_base_class`, `self._collect_attribute_chain`
- Raises: `AttributeChainRootHasNoTypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:922 (EQLTranslator._apply_clauses)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:939 (EQLTranslator._apply_clauses)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1128 (EQLTranslator.translate_query)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1394 (EQLTranslator._translate_comparator_operand)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1471 (EQLTranslator._handle_contains_operator)`

#### `EQLTranslator._collect_attribute_chain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1499-L1511`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1499-L1511) (13 LOC)

```python
def _collect_attribute_chain(self, *, query: Attribute) -> list[str]
```

**Explanation:** Collect attribute names from the chain.

**Parameters:**
- `query`: `Attribute` — The attribute query

**Returns:** `list[str]` — List of attribute names (reversed, from base to leaf)

**Implementation Details:**
- Key calls: `list`, `reversed`, `isinstance`, `names.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:768 (EQLTranslator._translate_entity_from_attribute)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1487 (EQLTranslator.translate_attribute)`

#### `EQLTranslator._extract_base_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1513-L1531`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1513-L1531) (19 LOC)

```python
def _extract_base_class(self, *, query: Attribute) -> type | None
```

**Explanation:** Extract the base class from an attribute chain.

**Parameters:**
- `query`: `Attribute` — The attribute query

**Returns:** `type | None` — The base class or None

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:769 (EQLTranslator._translate_entity_from_attribute)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1488 (EQLTranslator.translate_attribute)`

#### `EQLTranslator._walk_attribute_chain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1533-L1579`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1533-L1579) (47 LOC)

```python
def _walk_attribute_chain(self, *, current_dao: type, names: list[str]) -> Any
```

**Explanation:** Walks an ordered list of attribute names from `current_dao` to resolve a leaf SQLAlchemy column or foreign-key column. At each hop, checks for secondary-base part attributes via `_join_part_holding`, joins intermediate relationships with `_apply_relationship_join` followed by `_join_declared_type` (for `StoredObjectDAO`-backed open relationships), returns the local foreign-key column if the final hop is a relationship, raises `NonRelationshipInChainError` if a non-final hop is scalar, and falls back to `_join_subclass_columns` if the leaf column lives only on mapped subclasses.

**Contract (Docstring):** Walk the attribute chain and return the final column.

**Parameters:**
- `current_dao`: `type` — The starting DAO class
- `names`: `list[str]` — List of attribute names to walk

**Returns:** `Any` — SQLAlchemy column expression

**Implementation Details:**
- Key calls: `EmptyAttributeChainError`, `enumerate`, `self._join_part_holding`, `sqlalchemy.inspection.inspect`, `rel_resolver._find_relationship`, `len`, `next`, `iter`, `getattr`, `self._apply_relationship_join` (+5 more)
- Raises: `EmptyAttributeChainError`; `NonRelationshipInChainError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1495 (EQLTranslator.translate_attribute)`

#### `EQLTranslator._join_subclass_columns`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1581-L1609`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1581-L1609) (29 LOC)

```python
def _join_subclass_columns(self, *, dao_class: Any, attribute_name: str) -> ColumnElement
```

**Explanation:** Handles leaf attributes declared on subclasses rather than the queried base DAO (e.g., fields typed by a generic type parameter whose columns exist only on concrete specialized child tables). Inspects `self_and_descendants` for `ColumnProperty` mappings of `attribute_name` (raising `MissingColumnError` if none exist), `OUTER JOIN`s each subclass table alias on `database_id`, and returns the column or `func.coalesce(*values)` across all matching tables.

**Parameters:**
- `dao_class`: `Any` — A DAO class, or an alias of one, whose subclasses map a column it does not, such as a field typed with the type parameter of a generic.
- `attribute_name`: `str` — The attribute.

**Returns:** `ColumnElement` — The value of the column for every object, from the table of whichever of the subclasses joined to the query declares it for the object.

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `len`, `func.coalesce`, `columns.items`, `table.alias`, `self.sql_query.outerjoin`, `values.append`, `table_alias.corresponding_column`, `MissingColumnError`, `sqlalchemy.inspection.inspect`, `isinstance` (+1 more)
- Raises: `MissingColumnError` (If no subclass maps the column.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1575 (EQLTranslator._walk_attribute_chain)`

#### `EQLTranslator._join_part_holding`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1611-L1625`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1611-L1625) (15 LOC)

```python
def _join_part_holding(self, *, dao_class: Any, attribute_name: str) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dao_class`: `Any` — A DAO class, or an alias of one, an attribute is read from.
- `attribute_name`: `str` — The attribute.

**Returns:** `Any` — The alias of the part of *dao_class* holding the attribute, joined to the query, if a secondary base class of *dao_class* declares the attribute; *dao_class* itself otherwise.

**Implementation Details:**
- Key calls: `get_dao_schema`, `sqlalchemy.inspection.inspect`, `self._join_on_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1544 (EQLTranslator._walk_attribute_chain)`

#### `EQLTranslator._join_declared_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1627-L1641`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1627-L1641) (15 LOC)

```python
def _join_declared_type(self, *, joined_object: Any, relationship: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `joined_object`: `Any` — The alias of the objects a relationship was joined to.
- `relationship`: `Any` — The relationship.

**Returns:** `Any` — The alias of the DAO of the type the relationship's field is declared with, joined to the query on the objects' ids, if the relationship refers to the table of every stored object; *joined_object* otherwise.

**Implementation Details:**
- Key calls: `self._join_on_id`, `self._require_dao_class`, `relationship.info.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1562 (EQLTranslator._walk_attribute_chain)`

#### `EQLTranslator._join_on_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1643-L1664`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1643-L1664) (22 LOC)

```python
def _join_on_id(self, *, joined_object: Any, dao_class: type) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `joined_object`: `Any` — A DAO class, or an alias of one, in the query.
- `dao_class`: `type` — A DAO class holding other rows of the same objects.

**Returns:** `Any` — The alias of *dao_class* joined to the query on the objects' ids, once per *joined_object*.

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `self.join_manager.add_path_join`, `self.sql_query.join`, `aliased`, `self.join_manager.is_path_joined`, `self.join_manager.get_alias_for_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1624 (EQLTranslator._join_part_holding)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1638 (EQLTranslator._join_declared_type)`

#### `EQLTranslator._apply_relationship_join`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1666-L1711`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1666-L1711) (46 LOC)

```python
def _apply_relationship_join(self, *, dao_class: type, attribute_name: str, relationship: Any) -> Any
```

**Explanation:** Adds an explicit aliased `JOIN` (`aliased(target_dao, flat=True)`) along `(dao_class, attribute_name)` onto `self.sql_query` if `self.join_manager` has not already joined that path, reusing the existing alias otherwise. Records both the path alias and target table in `JoinManager` so subsequent hops and conditions bind unambiguously to the same FROM element.

**Contract (Docstring):** Apply a JOIN for a relationship if not already joined.

This uses an explicit SQLAlchemy alias for the relationship target and joins
using the relationship attribute itself, allowing SQLAlchemy to derive the ON
clause while still binding subsequent column references to the correct FROM
element. This mirrors the default Core/ORM behavior for join(<entity>) that the
tests compare against, but avoids implicit joins by returning the alias for
downstream attribute resolution.

**Parameters:**
- `dao_class`: `type` — The DAO class where the relationship is defined
- `attribute_name`: `str` — The relationship attribute name on dao_class
- `relationship`: `Any` — The SQLAlchemy relationship object

**Returns:** `Any`

**Implementation Details:**
- Mutates state: `self.sql_query`
- Key calls: `self.join_manager.add_table_join`, `self.join_manager.add_path_join`, `self.sql_query.join`, `getattr`, `aliased`, `self.join_manager.is_path_joined`, `self.join_manager.get_alias_for_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:784 (EQLTranslator._translate_entity_from_attribute)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1557 (EQLTranslator._walk_attribute_chain)`

#### `EQLTranslator._translate_exists`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1713-L1734`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1713-L1734) (22 LOC)

```python
def _translate_exists(self, *, exists_node: EQLExists) -> Any
```

**Explanation:** Translate an EQL
`krrood.entity_query_language.operators.logical_quantifiers.Exists` node
into a SQLAlchemy correlated EXISTS subquery.

The existential variable's type must map to a DAO class. Conditions in the
EXISTS body are translated without touching the outer query's JOINs so that
outer-variable references become correlated column references.

**Parameters:**
- `exists_node`: `EQLExists` — The EQL Exists node (variable + condition).

**Returns:** `Any` — A SQLAlchemy EXISTS expression.

**Implementation Details:**
- Key calls: `sqlalchemy_exists`, `sub_query.where`, `select(literal(1)).select_from`, `select`, `literal`, `self._translate_exists_condition`, `self._require_dao_class`
- Raises: `NoDAOFoundForTypeError` (When the existential variable type has no DAO.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1124 (EQLTranslator.translate_query)`

#### `EQLTranslator._translate_exists_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1736-L1773`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1736-L1773) (38 LOC)

```python
def _translate_exists_condition(self, *, condition: Any) -> Any | None
```

**Explanation:** Translates the predicate body (`Comparator`, `AND`, `OR`, `Not`) of an EQL `Exists` quantifier into a correlated SQLAlchemy `WHERE` clause without mutating the outer query's `JOIN`s. Translates comparators directly via `_translate_comparator_operand` and `OperatorMapper` so references to outer variables produce correlated `FK == PK` predicates.

**Contract (Docstring):** Translate a condition expression for use inside an EXISTS subquery.

Unlike `translate_query`, this method does not mutate the outer query's
JOIN state. Attribute-to-variable comparisons produce direct column comparisons
(FK == PK) so that the outer variable acts as a correlated reference rather than
triggering a JOIN.

**Parameters:**
- `condition`: `Any` — The EQL condition expression.

**Returns:** `Any | None` — SQLAlchemy predicate or None.

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `self._translate_exists_condition`, `sa_not`, `self._extract_logical_children`, `self._combine_logical_parts`, `self._translate_comparator_operand`, `OperatorMapper().map_comparison_operator`, `OperatorMapper`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1730 (EQLTranslator._translate_exists)`

#### `EQLTranslator._extract_logical_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1775-L1786`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1775-L1786) (12 LOC)

```python
def _extract_logical_children(self, *, node: Any) -> list[Any]
```

**Explanation:** Extract child conditions from an AND/OR node.

**Parameters:**
- `node`: `Any` — AND or OR node.

**Returns:** `list[Any]` — List of child expressions.

**Implementation Details:**
- Key calls: `hasattr`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1755 (EQLTranslator._translate_exists_condition)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1763 (EQLTranslator._translate_exists_condition)`

### Class `SQLAlchemyBackend`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1835-L1854`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1835-L1854) | **Bases:** `SelectiveBackend` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 5 test

A backend that selects elements from a database that is available via SQLAlchemy.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `session_maker` | `sessionmaker` | *(required)* | The session maker used for the database interactions. |

#### `SQLAlchemyBackend._evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L1845-L1854`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py#L1845-L1854) (10 LOC)

```python
def _evaluate(self, *, expression: Query) -> Iterable
```

**Explanation:** Overrides EQL's `SelectiveBackend._evaluate` so any EQL query can evaluate transparently against a SQLAlchemy database. Opens a session from `self.session_maker`, translates the query via `eql_to_sql` with `RelationshipLoading.AS_MAPPED`, and yields all results from `translator.evaluate()`.

**Parameters:**
- `expression`: `Query`

**Returns:** `Iterable`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `translator.evaluate`, `eql_to_sql`, `ResultLoading.from_query`, `self.session_maker`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.SelectiveBackend._evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.SelectiveBackend._evaluate`
