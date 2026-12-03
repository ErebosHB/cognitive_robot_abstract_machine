[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.exceptions`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py) (1599 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 67 classes, 0 top-level functions, 112 total functions/methods (112 active, 0 test-only, 0 unreferenced)

## Overview

Central catalog of 67 structured `DataclassException` types (1,599 LOC) covering every EQL validation, quantification, query-compilation, match-pattern, causal-query, and runtime error (`QuantificationNotSatisfiedError`, `MultipleSolutionFound`, `NoSolutionFound`, `UsageError`, `TryingToModifyAnAlreadyBuiltQuery`, `SymbolicDunderAccessError`, `AmbiguousQueryAttribute`, `NotNumberLikeFieldError`, `BackendCannotReadState`, etc.), each carrying typed diagnostic fields plus `error_message()` and `suggest_correction()`.

> **Module docstring:** This module defines some custom exception types used by the entity_query_language
package.

## Contents

- **Classes:** [`QuantificationNotSatisfiedError`](#class-quantificationnotsatisfiederror) (0 methods), [`GreaterThanExpectedNumberOfSolutions`](#class-greaterthanexpectednumberofsolutions) (2 methods), [`LessThanExpectedNumberOfSolutions`](#class-lessthanexpectednumberofsolutions) (2 methods), [`MultipleSolutionFound`](#class-multiplesolutionfound) (0 methods), [`NoSolutionFound`](#class-nosolutionfound) (0 methods), [`LogicalError`](#class-logicalerror) (0 methods), [`VariableCannotBeEvaluated`](#class-variablecannotbeevaluated) (2 methods), [`UsageError`](#class-usageerror) (0 methods), [`TryingToModifyAnAlreadyBuiltQuery`](#class-tryingtomodifyanalreadybuiltquery) (2 methods), [`SymbolicDunderAccessError`](#class-symbolicdunderaccesserror) (2 methods), [`UnsupportedExpressionTypeForDistinct`](#class-unsupportedexpressiontypefordistinct) (2 methods), [`NoConditionsProvided`](#class-noconditionsprovided) (2 methods), [`AmbiguousQueryAttribute`](#class-ambiguousqueryattribute) (2 methods), [`NotNumberLikeFieldError`](#class-notnumberlikefielderror) (2 methods), [`MultipleValuesAlongAccessPath`](#class-multiplevaluesalongaccesspath) (2 methods), [`NoValueAlongAccessPath`](#class-novaluealongaccesspath) (2 methods), [`UnselectedQueryVariable`](#class-unselectedqueryvariable) (2 methods), [`ReadOnlyMapping`](#class-readonlymapping) (2 methods), [`NestedAggregationError`](#class-nestedaggregationerror) (2 methods), [`AggregationUsageError`](#class-aggregationusageerror) (0 methods), [`UnsupportedAggregationOfAGroupedByVariable`](#class-unsupportedaggregationofagroupedbyvariable) (2 methods), [`NonAggregatedSelectedVariablesError`](#class-nonaggregatedselectedvariableserror) (2 methods), [`NonAggregatorInHavingConditionsError`](#class-nonaggregatorinhavingconditionserror) (2 methods), [`AggregatorInWhereConditionsError`](#class-aggregatorinwhereconditionserror) (2 methods), [`WrongSelectableType`](#class-wrongselectabletype) (2 methods), [`LiteralConditionError`](#class-literalconditionerror) (2 methods), [`CannotProcessResultOfGivenChildType`](#class-cannotprocessresultofgivenchildtype) (2 methods), [`NonPositiveLimitValue`](#class-nonpositivelimitvalue) (2 methods), [`UnsupportedOperation`](#class-unsupportedoperation) (0 methods), [`UnSupportedOperand`](#class-unsupportedoperand) (2 methods), [`UnsupportedNegation`](#class-unsupportednegation) (2 methods), [`QuantificationSpecificationError`](#class-quantificationspecificationerror) (0 methods), [`QuantificationConsistencyError`](#class-quantificationconsistencyerror) (0 methods), [`InvalidQuantificationRangeError`](#class-invalidquantificationrangeerror) (2 methods), [`NegativeQuantificationError`](#class-negativequantificationerror) (2 methods), [`InvalidChildType`](#class-invalidchildtype) (2 methods), [`NoExpressionFoundForGivenID`](#class-noexpressionfoundforgivenid) (2 methods), [`ClassDiagramError`](#class-classdiagramerror) (0 methods), [`NoneWrappedFieldError`](#class-nonewrappedfielderror) (2 methods), [`SelfReferentialInsertionError`](#class-selfreferentialinsertionerror) (2 methods), [`NoChildToReplace`](#class-nochildtoreplace) (2 methods), [`GenerativeBackendQueryIsNotUnderspecifiedVariable`](#class-generativebackendqueryisnotunderspecifiedvariable) (2 methods), [`SelectiveBackendCannotResolveEllipsisMatch`](#class-selectivebackendcannotresolveellipsismatch) (2 methods), [`BackendCannotEvaluateCause`](#class-backendcannotevaluatecause) (2 methods), [`BackendCannotReadState`](#class-backendcannotreadstate) (2 methods), [`BackendCannotEvaluateProbabilisticQuery`](#class-backendcannotevaluateprobabilisticquery) (2 methods), [`EvidenceHasZeroProbability`](#class-evidencehaszeroprobability) (2 methods), [`CalledMatchMultipleTimes`](#class-calledmatchmultipletimes) (2 methods), [`AmbiguousQuerySubject`](#class-ambiguousquerysubject) (2 methods), [`PositionalArgumentsInMatchPattern`](#class-positionalargumentsinmatchpattern) (2 methods), [`CalledMatchAfterResolution`](#class-calledmatchafterresolution) (2 methods), [`UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration`](#class-underspecifiedstatementinfeasibleforentityquerylanguagegeneration) (2 methods), [`UnboundPatternVariable`](#class-unboundpatternvariable) (2 methods), [`NoAttributeWithAccessPathName`](#class-noattributewithaccesspathname) (2 methods), [`CausesEffectRequiresEqualityComparator`](#class-causeseffectrequiresequalitycomparator) (2 methods), [`NoCausesEffectConditionForCause`](#class-nocauseseffectconditionforcause) (2 methods), [`NoCauseVariablesForRanking`](#class-nocausevariablesforranking) (2 methods), [`MatchTypeCannotBeDetermined`](#class-matchtypecannotbedetermined) (2 methods), [`ResultTypeIsNotAType`](#class-resulttypeisnotatype) (2 methods), [`ResultTypeCannotBeDetermined`](#class-resulttypecannotbedetermined) (2 methods), [`ModelingError`](#class-modelingerror) (0 methods), [`WrongPropertyReturnStatementImplementation`](#class-wrongpropertyreturnstatementimplementation) (2 methods), [`NoReturnStatementInProperty`](#class-noreturnstatementinproperty) (2 methods), [`EffectNotIdentified`](#class-effectnotidentified) (2 methods), [`VariableNotInCausalGraph`](#class-variablenotincausalgraph) (2 methods), [`NoLearnedCausalStructure`](#class-nolearnedcausalstructure) (2 methods), [`ProbabilisticLibrariesNotInstalled`](#class-probabilisticlibrariesnotinstalled) (2 methods)

## Classes

### Class `QuantificationNotSatisfiedError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L51-L69`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L51-L69) | **Bases:** `DataclassException`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Represents a custom exception where the quantification constraints are not
satisfied.

This exception is used to indicate errors related to the quantification of the query
results.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The query expression whose result count violated the quantification constraint. |
| `expected_number` | `int` | *(required)* | Expected number of solutions (i.e, quantification constraint value). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GreaterThanExpectedNumberOfSolutions`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L73-L84`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L73-L84) | **Bases:** `QuantificationNotSatisfiedError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Represents an error when the number of solutions exceeds the expected threshold.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### `GreaterThanExpectedNumberOfSolutions.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L80-L81`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L80-L81) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GreaterThanExpectedNumberOfSolutions.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L83-L84`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L83-L84) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LessThanExpectedNumberOfSolutions`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L88-L108`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L88-L108) | **Bases:** `QuantificationNotSatisfiedError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Represents an error that occurs when the number of solutions found is lower than the
expected number.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `found_number` | `int` | *(required)* | The number of solutions found. |

#### `LessThanExpectedNumberOfSolutions.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L101-L105`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L101-L105) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `LessThanExpectedNumberOfSolutions.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L107-L108`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L107-L108) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MultipleSolutionFound`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L112-L120`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L112-L120) | **Bases:** `GreaterThanExpectedNumberOfSolutions` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a query unexpectedly yields more than one solution where a single result
was expected.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_number` | `int` | `1` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NoSolutionFound`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L124-L132`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L124-L132) | **Bases:** `LessThanExpectedNumberOfSolutions` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Raised when a query does not yield any solution.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_number` | `int` | `1` |  |
| `found_number` | `int` | `0` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LogicalError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L136-L139`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L136-L139) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when there is an error in the logical structure/evaluation of the query.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VariableCannotBeEvaluated`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L143-L159`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L143-L159) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when a variable cannot be evaluated due to missing or invalid information in
the variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* |  |

#### `VariableCannotBeEvaluated.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L151-L156`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L151-L156) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `VariableCannotBeEvaluated.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L158-L159`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L158-L159) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UsageError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L163-L168`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L163-L168) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 23 prod, 0 test

Raised when there is an incorrect usage of the entity query language API.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TryingToModifyAnAlreadyBuiltQuery`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L172-L189`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L172-L189) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 1 test

Raised when trying to build an already built `Query`.

Check how to write queries correctly in
`/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query that has already been built. |

#### `TryingToModifyAnAlreadyBuiltQuery.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L185-L186`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L185-L186) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TryingToModifyAnAlreadyBuiltQuery.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L188-L189`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L188-L189) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SymbolicDunderAccessError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L193-L220`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L193-L220) | **Bases:** `AttributeError`, `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a dunder attribute is accessed symbolically on a query variable.

Subclasses `AttributeError` so that `copy`/`pickle` and other machinery
that probes optional dunder hooks via `getattr(obj, "__hook__", default)` still
treats the access as a missing attribute instead of propagating an error.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_name` | `str` | *(required)* | The dunder attribute name that was accessed symbolically. |

#### `SymbolicDunderAccessError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L207-L213`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L207-L213) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SymbolicDunderAccessError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L215-L220`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L215-L220) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedExpressionTypeForDistinct`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L224-L238`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L224-L238) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an expression type is not supported for distinct operation.

For further details, see the section on `distinct` and its usage in aggregations in
`/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unsupported_expression_type` | `type[SymbolicExpression]` | *(required)* |  |

#### `UnsupportedExpressionTypeForDistinct.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L234-L235`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L234-L235) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedExpressionTypeForDistinct.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L237-L238`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L237-L238) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoConditionsProvided`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L242-L259`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L242-L259) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when no conditions are provided to the where/having statement of a query.

For further details, see the section on writing queries and `where` clauses in
`/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query that has no conditions in its where/having statement. |

#### `NoConditionsProvided.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L255-L256`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L255-L256) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoConditionsProvided.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L258-L259`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L258-L259) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousQueryAttribute`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L263-L293`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L263-L293) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a condition takes an attribute from a query that selects several
variables, leaving the attribute without a single subject.

For further details, see the section on writing queries and `where` clauses in
`/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query the attribute was taken from. |
| `attribute` | `SymbolicExpression` | *(required)* | The attribute chain rooted at that query. |

#### `AmbiguousQueryAttribute.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L282-L287`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L282-L287) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousQueryAttribute.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L289-L293`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L289-L293) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotNumberLikeFieldError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L297-L320`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L297-L320) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Raised when accessing a field expected to be number-like (see
`krrood.entity_query_language.core.mapped_variable.Attribute.number_like_field`),
but it does not exist or resolves to a non-numeric type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute` | `Attribute` | *(required)* | The attribute that was accessed. |
| `resolved_type` | `type \| None` | *(required)* | The attribute's resolved type, or None if it does not exist at all. |

#### `NotNumberLikeFieldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L314-L317`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L314-L317) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotNumberLikeFieldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L319-L320`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L319-L320) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MultipleValuesAlongAccessPath`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L324-L351`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L324-L351) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when a chain is followed from a value outside query evaluation and a step maps
that value to several, leaving the rest of the chain without one value to follow.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `chain` | `MappedVariable` | *(required)* | The chain that was being followed. |
| `step` | `MappedVariable` | *(required)* | The step along it that reaches more than one value. |

#### `MultipleValuesAlongAccessPath.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L340-L345`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L340-L345) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MultipleValuesAlongAccessPath.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L347-L351`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L347-L351) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoValueAlongAccessPath`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L355-L387`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L355-L387) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when a chain is followed from a value outside query evaluation and a step maps
that value to none, leaving the rest of the chain with nothing to follow.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `chain` | `MappedVariable` | *(required)* | The chain that was being followed. |
| `step` | `MappedVariable` | *(required)* | The step along it that reaches no value. |
| `instance` | `Any` | *(required)* | The value the chain was being followed from. |

#### `NoValueAlongAccessPath.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L376-L381`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L376-L381) (6 LOC)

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

#### `NoValueAlongAccessPath.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L383-L387`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L383-L387) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnselectedQueryVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L391-L420`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L391-L420) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a query over several variables is indexed by a variable it does not
select, so the index names nothing in the rows the query yields.

For further details, see the section on writing queries and `where` clauses in
`/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query that was indexed. |
| `key` | `Any` | *(required)* | What the query was indexed by. |

#### `UnselectedQueryVariable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L410-L414`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L410-L414) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnselectedQueryVariable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L416-L420`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L416-L420) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ReadOnlyMapping`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L424-L445`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L424-L445) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a value is written back through a chain whose step computes or picks its
value instead of naming where that value is kept.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mapping` | `MappedVariable` | *(required)* | The step the value would have been written through. |

#### `ReadOnlyMapping.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L435-L439`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L435-L439) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ReadOnlyMapping.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L441-L445`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L441-L445) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NestedAggregationError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L449-L472`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L449-L472) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an aggregation is nested within another aggregation.

For further details, see the "Features and Constraints" section
regarding nested aggregations in
`/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent_aggregator` | `Aggregator` | *(required)* | The parent aggregator. |

#### `NestedAggregationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L463-L469`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L463-L469) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NestedAggregationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L471-L472`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L471-L472) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AggregationUsageError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L476-L487`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L476-L487) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Raised when there is an incorrect usage of aggregation in the entity query language
API.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query \| None` | `field(default=None, kw_only=True)` | The query that contains the aggregation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnsupportedAggregationOfAGroupedByVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L491-L512`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L491-L512) | **Bases:** `AggregationUsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when there is an aggregation over a grouped_by variable that is not Count.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grouped_by` | `GroupedBy` | *(required)* | The grouped_by operation that contains the grouped_by variable that is being aggregated over. |

#### `UnsupportedAggregationOfAGroupedByVariable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L504-L509`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L504-L509) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedAggregationOfAGroupedByVariable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L511-L512`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L511-L512) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonAggregatedSelectedVariablesError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L516-L547`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L516-L547) | **Bases:** `AggregationUsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a non-aggregated and not grouped_by variable(s) is selected along with
an aggregated variable.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grouped_by_builder` | `GroupedByBuilder` | *(required)* | The builder class for the GroupedDataSource operation. |
| `non_aggregated_variables` | `list[Selectable]` | *(required)* | The non-aggregated selected variables. |
| `aggregated_variables` | `list[Selectable]` | *(required)* | The aggregated variables. |

#### `NonAggregatedSelectedVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L539-L544`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L539-L544) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonAggregatedSelectedVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L546-L547`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L546-L547) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonAggregatorInHavingConditionsError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L551-L564`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L551-L564) | **Bases:** `AggregationUsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a non-aggregator is used in a having condition.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `non_aggregators` | `tuple[Selectable, ...]` | *(required)* |  |

#### `NonAggregatorInHavingConditionsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L560-L561`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L560-L561) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonAggregatorInHavingConditionsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L563-L564`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L563-L564) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AggregatorInWhereConditionsError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L568-L587`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L568-L587) | **Bases:** `AggregationUsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an aggregator is used in a where condition.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aggregators` | `tuple[Aggregator, ...]` | *(required)* | The aggregators in the where condition. |

#### `AggregatorInWhereConditionsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L580-L581`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L580-L581) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AggregatorInWhereConditionsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L583-L587`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L583-L587) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WrongSelectableType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L591-L606`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L591-L606) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when a wrong variable type is given to the select() statement.

For further details, see the sections on `entity()`, `set_of()`, and `variable()` in
`/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrong_variable_type` | `type` | *(required)* |  |
| `expected_types` | `list[type]` | *(required)* |  |

#### `WrongSelectableType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L602-L603`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L602-L603) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WrongSelectableType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L605-L606`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L605-L606) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LiteralConditionError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L610-L644`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L610-L644) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a literal (i.e. a non-variable) condition is given to the query.
Example:
    >>> a = True
    >>> body = let(Body, None)
    >>> query = an(entity(body, a))
This could also happen when you are using a predicate or a symbolic_function and all the given arguments are literals.
Example:
    >>> predicate = HasType(variable=Body("Body1"), types_=Body)
    >>> query = an(entity(let(Body, None), predicate))
So make sure that at least one of the arguments to the predicate or symbolic function are variables.

For further details, see the warning about literal conditions in `/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query that contains the literal condition. |
| `literal_conditions` | `list[Any]` | *(required)* | The literal conditions that are given to the query. |

#### `LiteralConditionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L636-L641`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L636-L641) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `LiteralConditionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L643-L644`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L643-L644) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CannotProcessResultOfGivenChildType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L648-L668`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L648-L668) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when the entity query language API cannot process the results of a given
child type during evaluation.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unsupported_child_type` | `type` | *(required)* | The unsupported child type. |

#### `CannotProcessResultOfGivenChildType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L661-L665`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L661-L665) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotProcessResultOfGivenChildType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L667-L668`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L667-L668) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonPositiveLimitValue`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L672-L688`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L672-L688) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 6 test

Raised when a limit value for the query results is not positive.

For further details, see `/krrood/doc/eql/result_processors`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrong_limit_value` | `int` | *(required)* |  |

#### `NonPositiveLimitValue.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L681-L685`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L681-L685) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonPositiveLimitValue.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L687-L688`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L687-L688) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedOperation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L692-L700`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L692-L700) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when an operation is not supported by the entity query language API.

For further details, see `/krrood/doc/eql/logical_operators` and
`/krrood/doc/eql/comparators`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnSupportedOperand`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L704-L726`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L704-L726) | **Bases:** `UnsupportedOperation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when an operand is not supported by the operation.

For further details, see `/krrood/doc/eql/logical_operators` and
`/krrood/doc/eql/comparators`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation` | `type[SymbolicExpression]` | *(required)* | The operation used. |
| `unsupported_operand` | `Any` | *(required)* | The operand that is not supported by the operation. |

#### `UnSupportedOperand.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L722-L723`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L722-L723) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnSupportedOperand.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L725-L726`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L725-L726) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedNegation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L730-L751`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L730-L751) | **Bases:** `UnsupportedOperation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when negating quantifiers.

For further details, see the section on negation in
`/krrood/doc/eql/logical_operators`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation_type` | `type[SymbolicExpression]` | *(required)* | The type of the operation that is being negated. |

#### `UnsupportedNegation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L743-L748`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L743-L748) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedNegation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L750-L751`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L750-L751) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `QuantificationSpecificationError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L755-L761`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L755-L761) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Raised when the quantification constraints specified on the query results are
invalid or inconsistent.

For further details, see `/krrood/doc/eql/result_quantifiers`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QuantificationConsistencyError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L765-L773`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L765-L773) | **Bases:** `QuantificationSpecificationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the quantification constraints specified on the query results are
inconsistent.

For further details, see `/krrood/doc/eql/result_quantifiers`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InvalidQuantificationRangeError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L777-L798`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L777-L798) | **Bases:** `QuantificationConsistencyError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the upper quantification bound is smaller than the lower bound.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `at_least` | `Any` | *(required)* | The lower bound of the quantification range. |
| `at_most` | `Any` | *(required)* | The upper bound of the quantification range. |

#### `InvalidQuantificationRangeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L794-L795`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L794-L795) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidQuantificationRangeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L797-L798`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L797-L798) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NegativeQuantificationError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L802-L814`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L802-L814) | **Bases:** `QuantificationConsistencyError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the quantification constraints specified on the query results have a
negative value.

For further details, see `/krrood/doc/eql/result_quantifiers`.

#### `NegativeQuantificationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L810-L811`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L810-L811) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NegativeQuantificationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L813-L814`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L813-L814) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidChildType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L818-L839`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L818-L839) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when an invalid entity type is given to the quantification operation.

For further details, see `/krrood/doc/eql/writing_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `invalid_child_type` | `type` | *(required)* | The invalid child type. |
| `correct_child_types` | `list[type]` | *(required)* | The list of valid child types. |

#### `InvalidChildType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L835-L836`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L835-L836) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidChildType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L838-L839`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L838-L839) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoExpressionFoundForGivenID`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L843-L862`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L843-L862) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Raised when no expression is found for the given expression ID.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `symbolic_expression` | `SymbolicExpression` | *(required)* | The current symbolic expression being evaluated. |
| `expression_id` | `uuid.UUID` | *(required)* | The ID of the expression that was not found. |

#### `NoExpressionFoundForGivenID.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L858-L859`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L858-L859) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoExpressionFoundForGivenID.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L861-L862`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L861-L862) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ClassDiagramError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L866-L871`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L866-L871) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

An error related to the class diagram.

For further details, see `/krrood/doc/eql/domain_mapping`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NoneWrappedFieldError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L875-L889`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L875-L889) | **Bases:** `ClassDiagramError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when a field of a class is not wrapped by a WrappedField.

For further details, see `/krrood/doc/eql/domain_mapping`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* |  |
| `attr_name` | `str` | *(required)* |  |

#### `NoneWrappedFieldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L885-L886`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L885-L886) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoneWrappedFieldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L888-L889`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L888-L889) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SelfReferentialInsertionError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L893-L911`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L893-L911) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when insert_at would create a self-referential selector node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `anchor` | `SymbolicExpression` | `field(kw_only=True)` | The existing rule-tree node that the new condition would have been spliced onto. |

#### `SelfReferentialInsertionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L903-L908`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L903-L908) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SelfReferentialInsertionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L910-L911`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L910-L911) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoChildToReplace`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L915-L939`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L915-L939) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when trying to replace a child of an expression that has no children.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The expression that has no children. |
| `old_child` | `SymbolicExpression` | *(required)* | The child that was attempted to be replaced. |
| `new_child` | `SymbolicExpression` | *(required)* | The new child that was attempted to be set. |

#### `NoChildToReplace.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L935-L936`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L935-L936) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoChildToReplace.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L938-L939`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L938-L939) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GenerativeBackendQueryIsNotUnderspecifiedVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L943-L957`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L943-L957) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when a query is not a match inside a generative backend.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `Query` | *(required)* | The query that was passed to the generative backend. |

#### `GenerativeBackendQueryIsNotUnderspecifiedVariable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L953-L954`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L953-L954) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GenerativeBackendQueryIsNotUnderspecifiedVariable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L956-L957`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L956-L957) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SelectiveBackendCannotResolveEllipsisMatch`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L961-L980`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L961-L980) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Exception raised when a match with an `...` (Ellipsis) attribute is evaluated with
a selective backend.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `Match` | *(required)* | The match that has an Ellipsis attribute. |

#### `SelectiveBackendCannotResolveEllipsisMatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L972-L977`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L972-L977) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SelectiveBackendCannotResolveEllipsisMatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L979-L980`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L979-L980) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BackendCannotEvaluateCause`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L984-L1010`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L984-L1010) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Raised when a match with a `krrood.entity_query_language.operators.causal.Cause`
(`cause`) intervention is evaluated with a backend that has no notion of a
causal graph to search over, and that backend was configured (via
`raise_on_unresolvable_cause=True`) to fail loudly instead of warning and treating
the intervention as an ordinary unspecified field.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `Match` | *(required)* | The match that has a `Cause` attribute. |
| `backend_type` | `type[QueryBackend]` | *(required)* | The type of the backend that cannot evaluate the intervention causally. |

#### `BackendCannotEvaluateCause.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1003-L1007`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1003-L1007) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `BackendCannotEvaluateCause.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1009-L1010`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1009-L1010) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BackendCannotReadState`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1014-L1036`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1014-L1036) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an evaluation is given a state to read ground terms from, but its
backend computes values where no state can reach them, such as in a database.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `backend_type` | `type[QueryBackend]` | *(required)* | The type of the backend that cannot read the state. |

#### `BackendCannotReadState.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1025-L1030`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1025-L1030) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `BackendCannotReadState.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1032-L1036`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1032-L1036) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BackendCannotEvaluateProbabilisticQuery`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1040-L1068`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1040-L1068) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a
`krrood.parametrization.probabilistic_queries.ProbabilisticQuery`
is evaluated with any backend other than
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend`.

Querying a probabilistic model directly is a probabilistic operation, not a data
selection, so most of these have no native/SQL evaluation strategy at all --
unlike every other query construct in this package. The one exception is
`krrood.parametrization.probabilistic_queries.Probability`
(`probability_of(...)`), which *does* evaluate natively (counting matching rows
over an enumerable domain) and never raises this; `distribution_of(...)` still
does, unconditionally.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `ProbabilisticQuery` | *(required)* | The probabilistic query that was evaluated. |

#### `BackendCannotEvaluateProbabilisticQuery.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1061-L1065`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1061-L1065) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `BackendCannotEvaluateProbabilisticQuery.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1067-L1068`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1067-L1068) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EvidenceHasZeroProbability`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1072-L1092`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1072-L1092) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Raised when a
`krrood.parametrization.probabilistic_queries.Probability`
is conditioned on evidence that has zero probability, which leaves the conditional
probability undefined.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `Probability` | *(required)* | The probability query whose evidence has zero probability. |

#### `EvidenceHasZeroProbability.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1085-L1089`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1085-L1089) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EvidenceHasZeroProbability.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1091-L1092`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1091-L1092) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CalledMatchMultipleTimes`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1096-L1111`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1096-L1111) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when a match expression is called multiple times.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `AbstractMatchExpression` | *(required)* |  |

#### `CalledMatchMultipleTimes.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1103-L1108`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1103-L1108) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CalledMatchMultipleTimes.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1110-L1111`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1110-L1111) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousQuerySubject`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1115-L1137`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1115-L1137) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a condition uses a query that selects several variables as a value,
leaving it without a single subject to stand for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query that was used as a value in its own condition. |

#### `AmbiguousQuerySubject.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1126-L1131`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1126-L1131) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousQuerySubject.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1133-L1137`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1133-L1137) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PositionalArgumentsInMatchPattern`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1141-L1168`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1141-L1168) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the parentheses that state a match's pattern are given positional
arguments, which a pattern of named fields has no place for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `AbstractMatchExpression` | *(required)* | The match whose pattern was given positional arguments. |
| `arguments` | `tuple[Any, ...]` | *(required)* | The positional arguments that were given. |

#### `PositionalArgumentsInMatchPattern.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1157-L1161`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1157-L1161) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PositionalArgumentsInMatchPattern.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1163-L1168`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1163-L1168) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CalledMatchAfterResolution`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1172-L1194`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1172-L1194) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a match expression is called with keyword arguments after it was already
resolved into its query expression, so the keyword arguments could no longer
constrain the query.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `AbstractMatchExpression` | *(required)* | The match that was called after its resolution. |

#### `CalledMatchAfterResolution.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1184-L1189`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1184-L1189) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CalledMatchAfterResolution.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1191-L1194`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1191-L1194) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1198-L1215`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1198-L1215) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_match` | `AttributeMatch` | *(required)* |  |

#### `UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1203-L1210`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1203-L1210) (8 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnderspecifiedStatementInfeasibleForEntityQueryLanguageGeneration.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1212-L1215`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1212-L1215) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnboundPatternVariable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1219-L1240`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1219-L1240) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an instance is constructed from bindings that leave a variable of the
match's pattern without a value, and the pattern states none for it either.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_match` | `AttributeMatch` | *(required)* | The attribute match whose assigned variable the bindings do not bind. |

#### `UnboundPatternVariable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1230-L1234`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1230-L1234) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnboundPatternVariable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1236-L1240`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1236-L1240) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoAttributeWithAccessPathName`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1244-L1270`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1244-L1270) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a match's pattern assigns a variable to no attribute whose access path
has the requested name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `Match` | *(required)* | The match whose pattern was searched. |
| `access_path_name` | `str` | *(required)* | The requested name of an attribute's access path. |

#### `NoAttributeWithAccessPathName.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1260-L1264`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1260-L1264) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoAttributeWithAccessPathName.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1266-L1270`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1266-L1270) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CausesEffectRequiresEqualityComparator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1274-L1302`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1274-L1302) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when a `krrood.entity_query_language.query.match.Match.causes_effect`
condition is not an equality comparator (or a conjunction of equality comparators).

A causal effect must be expressed as `attribute == value` (or several such
comparisons ANDed together), the same restriction Pearl's atomic point-intervention
`do(X=x)` already implies: you can ask what causes an attribute to equal a value,
not what causes it to satisfy an inequality or an arbitrary relation to another
attribute.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `SymbolicExpression` | *(required)* | The condition that is not an equality comparator or conjunction thereof. |

#### `CausesEffectRequiresEqualityComparator.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1291-L1295`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1291-L1295) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CausesEffectRequiresEqualityComparator.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1297-L1302`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1297-L1302) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoCausesEffectConditionForCause`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1306-L1330`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1306-L1330) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a `krrood.entity_query_language.operators.causal.Cause` (`cause`)
is present in a match but no
`krrood.entity_query_language.query.match.Match.causes_effect` condition
declares which variable it should optimize for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `Query` | *(required)* | The query that has a `Cause` but no declared effect. |

#### `NoCausesEffectConditionForCause.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1319-L1324`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1319-L1324) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoCausesEffectConditionForCause.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1326-L1330`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1326-L1330) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoCauseVariablesForRanking`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1334-L1351`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1334-L1351) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend.rank_causes` is
called on a match with no `krrood.entity_query_language.operators.causal.Cause`
(`cause`) fields to rank.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `Query` | *(required)* | The query that has no `Cause` fields. |

#### `NoCauseVariablesForRanking.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1347-L1348`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1347-L1348) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoCauseVariablesForRanking.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1350-L1351`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1350-L1351) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MatchTypeCannotBeDetermined`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1355-L1376`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1355-L1376) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a match fails at inferring its type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `Match` | *(required)* | The match that failed to infer its type. |

#### `MatchTypeCannotBeDetermined.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1365-L1373`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1365-L1373) (9 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MatchTypeCannotBeDetermined.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1375-L1376`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1375-L1376) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ResultTypeIsNotAType`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1380-L1397`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1380-L1397) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an instantiated variable is given a result type that is not a type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `result_type` | `Any` | *(required)* | The value given as the result type. |

#### `ResultTypeIsNotAType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1390-L1391`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1390-L1391) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ResultTypeIsNotAType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1393-L1397`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1393-L1397) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ResultTypeCannotBeDetermined`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1401-L1416`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1401-L1416) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Raised when the type of the values an instantiated variable binds is neither given
nor named by the return annotation of the callable that builds them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factory` | `Callable[..., Any]` | *(required)* | The callable whose return annotation names no type. |

#### `ResultTypeCannotBeDetermined.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1412-L1413`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1412-L1413) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ResultTypeCannotBeDetermined.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1415-L1416`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1415-L1416) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ModelingError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1420-L1424`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1420-L1424) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Exception raised when there's an error in the model (classes, functions, etc.)
definition.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WrongPropertyReturnStatementImplementation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1428-L1457`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1428-L1457) | **Bases:** `ModelingError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Exception raised when the implementation of a return statement of a property of a
class is wrong.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `property_object` | `property` | *(required)* | The property that is wrongly implemented. |
| `reason` | `str` | *(required)* | The reason for the wrong property. |
| `clazz` | `type \| None` | `None` | The class that has the property. |

#### `WrongPropertyReturnStatementImplementation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1449-L1454`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1449-L1454) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WrongPropertyReturnStatementImplementation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1456-L1457`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1456-L1457) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoReturnStatementInProperty`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1461-L1481`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1461-L1481) | **Bases:** `ModelingError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Exception raised when the implementation of a property has no return statement.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `property_object` | `property` | *(required)* | The property that is wrongly implemented. |
| `clazz` | `type \| None` | `None` | The class that has the property. |

#### `NoReturnStatementInProperty.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1476-L1478`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1476-L1478) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoReturnStatementInProperty.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1480-L1481`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1480-L1481) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EffectNotIdentified`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1485-L1522`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1485-L1522) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 6 test

Raised when the causal structure learned for a query's class does not identify the
effect of a cause on the query's effect by adjusting for the variables the query
names.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause` | `krrood.random_events.variable.Variable` | *(required)* | The cause variable. |
| `effect` | `krrood.random_events.variable.Variable` | *(required)* | The effect variable. |
| `identification` | `Identification` | *(required)* | What the learned structure says about the effect: a `krrood.probabilistic_models.causal_structure.identification.PartiallyIdentifiedEffect` or an `krrood.probabilistic_models.causal_structure.identification.UnidentifiedEffect`. |

#### `EffectNotIdentified.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1510-L1514`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1510-L1514) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EffectNotIdentified.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1516-L1522`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1516-L1522) (7 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:411 (test_an_effect_a_hidden_confounder_may_confound_is_refused)`

### Class `VariableNotInCausalGraph`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1526-L1544`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1526-L1544) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a causal query's cause or effect has no node in the causal structure
learned for its class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `krrood.random_events.variable.Variable` | *(required)* | The variable. |

#### `VariableNotInCausalGraph.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1537-L1541`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1537-L1541) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `VariableNotInCausalGraph.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1543-L1544`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1543-L1544) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoLearnedCausalStructure`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1548-L1574`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1548-L1574) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a causal query needs the learned causal structure of its class and the
backend has none for that class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `Query` | *(required)* | The query. |
| `queried_class` | `type` | *(required)* | The class the query asks about. |

#### `NoLearnedCausalStructure.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1564-L1568`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1564-L1568) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoLearnedCausalStructure.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1570-L1574`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1570-L1574) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ProbabilisticLibrariesNotInstalled`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1578-L1599`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1578-L1599) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a probabilistic query is built while a library it needs is not
installed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `missing_libraries` | `tuple[ProbabilisticLibrary, ...]` | *(required)* | The libraries that are not installed. |

#### `ProbabilisticLibrariesNotInstalled.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1589-L1593`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1589-L1593) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ProbabilisticLibrariesNotInstalled.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:L1595-L1599`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py#L1595-L1599) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `' and '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
