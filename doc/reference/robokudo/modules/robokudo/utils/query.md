[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.query`

- **Source:** [`robokudo/src/robokudo/utils/query.py`](../../../../../../robokudo/src/robokudo/utils/query.py) (401 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ObjectHypothesisQueryMatcher` (with `QueryAttributeMatcher` rules normalizing and matching `uid`, `type`, `shape`, `color`, `location`, `size`, `attribute`, and `description` fields of ROS `ObjectDesignator` queries) and `QueryHandler` (mediating blackboard feedback queues, answers, and preemption flags with `QueryActionServer`).

> **Module docstring:** Matching of object hypotheses against the object designator of a query, and
`QueryHandler`, which answers queries through the ROS action interface.

## Contents

- **Classes:** [`QueryAttributeMatcher`](#class-queryattributematcher) (0 methods), [`ObjectHypothesisQueryMatcher`](#class-objecthypothesisquerymatcher) (14 methods), [`QueryHandler`](#class-queryhandler) (8 methods)

## Classes

### Class `QueryAttributeMatcher`

**Source:** [`robokudo/src/robokudo/utils/query.py:L30-L44`](../../../../../../robokudo/src/robokudo/utils/query.py#L30-L44) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 8 prod, 0 test

Connect an ObjectDesignator field extractor with its matcher.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `requested_values` | `Callable[[ObjectDesignator], Any]` | *(required)* | Function that extracts requested values from an ObjectDesignator. |
| `matches` | `Callable[..., bool]` | *(required)* | Function that checks if an ObjectHypothesis satisfies the requested values, taking them as the keyword arguments `object_hypothesis` and `requested_values`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectHypothesisQueryMatcher`

**Source:** [`robokudo/src/robokudo/utils/query.py:L47-L299`](../../../../../../robokudo/src/robokudo/utils/query.py#L47-L299) | **Class references:** 2 prod, 0 test

Match ObjectHypotheses against requested ObjectDesignator attributes.

#### `ObjectHypothesisQueryMatcher.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L52-L86`](../../../../../../robokudo/src/robokudo/utils/query.py#L52-L86) (35 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes `ObjectHypothesisQueryMatcher` with an ordered list of 8 `QueryAttributeMatcher` descriptors binding each `robokudo_msgs` requested object field (`uid`, `type`, `shape`, `color`, `location`, `size`, `attribute`, and `description`) to its corresponding predicate method on the matcher instance.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.query_matchers`
- Key calls: `QueryAttributeMatcher`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:447 (QueryActionServer.__init__)`

#### `ObjectHypothesisQueryMatcher.normalize_query_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L89-L93`](../../../../../../robokudo/src/robokudo/utils/query.py#L89-L93) (5 LOC)

```python
@staticmethod
def normalize_query_value(*, value: Any) -> str
```

**Explanation:** Normalize string-like query values for robust comparisons.

**Parameters:**
- `value`: `Any`

**Returns:** `str` — Returns `str(value).strip().lower()`.

**Implementation Details:**
- Key calls: `str(value).strip().lower`, `str(value).strip`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:103 (ObjectHypothesisQueryMatcher.normalized_values)`, `robokudo/src/robokudo/utils/query.py:108 (ObjectHypothesisQueryMatcher.normalized_values)`, `robokudo/src/robokudo/utils/query.py:121 (ObjectHypothesisQueryMatcher.normalized_values)`

#### `ObjectHypothesisQueryMatcher.normalized_values`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L96-L124`](../../../../../../robokudo/src/robokudo/utils/query.py#L96-L124) (29 LOC)

```python
@classmethod
def normalized_values(cls, *, values: Any) -> set[str]
```

**Explanation:** Recursively flattens and normalizes scalar strings, nested iterables, or single non-string values into a set of non-empty canonical query strings via `normalize_query_value`. Returns an empty set for `None` or blank values, avoids iterating over characters of `str` instances, and recursively expands nested sequences so heterogeneous ROS query fields can be matched uniformly.

**Contract (Docstring):** Return normalized, non-empty string values from scalar or sequence input.

**Parameters:**
- `values`: `Any`

**Returns:** `set[str]`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `iter`, `normalized_values.update`, `cls.normalized_values`, `cls.normalize_query_value`, `normalized_values.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:149 (ObjectHypothesisQueryMatcher.any_requested_value_matches)`, `robokudo/src/robokudo/utils/query.py:156 (ObjectHypothesisQueryMatcher.any_requested_value_matches)`, `robokudo/src/robokudo/utils/query.py:170 (ObjectHypothesisQueryMatcher.matches)`

#### `ObjectHypothesisQueryMatcher.value_variants`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L127-L140`](../../../../../../robokudo/src/robokudo/utils/query.py#L127-L140) (14 LOC)

```python
@staticmethod
def value_variants(*, value: Any) -> list[Any]
```

**Explanation:** Return common string-like representations for semantic names.

**Parameters:**
- `value`: `Any`

**Returns:** `list[Any]`

**Implementation Details:**
- Key calls: `isinstance`, `variants.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:156 (ObjectHypothesisQueryMatcher.any_requested_value_matches)`, `robokudo/src/robokudo/utils/query.py:246 (ObjectHypothesisQueryMatcher.matches_location)`

#### `ObjectHypothesisQueryMatcher.any_requested_value_matches`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L143-L158`](../../../../../../robokudo/src/robokudo/utils/query.py#L143-L158) (16 LOC)

```python
@classmethod
def any_requested_value_matches(cls, *, requested_values: Any, candidate_values: list[Any]) -> bool
```

**Explanation:** Return true if any requested value matches any candidate value.

**Parameters:**
- `requested_values`: `Any`
- `candidate_values`: `list[Any]`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `requested.isdisjoint`, `candidates.update`, `cls.normalized_values`, `cls.value_variants`, `set`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:184 (ObjectHypothesisQueryMatcher.matches_uid)`, `robokudo/src/robokudo/utils/query.py:199 (ObjectHypothesisQueryMatcher.matches_type)`, `robokudo/src/robokudo/utils/query.py:214 (ObjectHypothesisQueryMatcher.matches_shape)`, `robokudo/src/robokudo/utils/query.py:229 (ObjectHypothesisQueryMatcher.matches_color)`, `robokudo/src/robokudo/utils/query.py:248 (ObjectHypothesisQueryMatcher.matches_location)`, `robokudo/src/robokudo/utils/query.py:266 (ObjectHypothesisQueryMatcher.matches_attribute)` (+2 more)

#### `ObjectHypothesisQueryMatcher.matches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L160-L176`](../../../../../../robokudo/src/robokudo/utils/query.py#L160-L176) (17 LOC)

```python
def matches(self, *, object_hypothesis: ObjectHypothesis, requested_object: ObjectDesignator) -> bool
```

**Explanation:** Return true if an object hypothesis satisfies all supported query fields.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_object`: `ObjectDesignator`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `query_attribute_matcher.requested_values`, `len`, `self.normalized_values`, `query_attribute_matcher.matches`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:389 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:569 (adapter_for_fit)`

#### `ObjectHypothesisQueryMatcher.matches_uid`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L178-L186`](../../../../../../robokudo/src/robokudo/utils/query.py#L178-L186) (9 LOC)

```python
def matches_uid(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match an ObjectDesignator uid request against the object hypothesis id.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=[object_hypothesis.id])`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:56 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L188-L201`](../../../../../../robokudo/src/robokudo/utils/query.py#L188-L201) (14 LOC)

```python
def matches_type(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match requested object type against Classification annotations.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:60 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L203-L216`](../../../../../../robokudo/src/robokudo/utils/query.py#L203-L216) (14 LOC)

```python
def matches_shape(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match requested shapes against shape annotations.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`, `candidate_values.append`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:64 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_color`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L218-L231`](../../../../../../robokudo/src/robokudo/utils/query.py#L218-L231) (14 LOC)

```python
def matches_color(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match requested colors against SemanticColor annotations.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:68 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_location`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L233-L250`](../../../../../../robokudo/src/robokudo/utils/query.py#L233-L250) (18 LOC)

```python
def matches_location(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match requested location against LocationAnnotation annotations.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`, `candidate_values.append`, `candidate_values.extend`, `self.value_variants`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:72 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L252-L268`](../../../../../../robokudo/src/robokudo/utils/query.py#L252-L268) (17 LOC)

```python
def matches_attribute(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match generic requested attributes against known annotation fields.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`, `candidate_values.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:80 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_size`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L270-L284`](../../../../../../robokudo/src/robokudo/utils/query.py#L270-L284) (15 LOC)

```python
def matches_size(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match semantic size requests against bounding-box dimensions.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`, `candidate_values.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:76 (ObjectHypothesisQueryMatcher.__init__)`

#### `ObjectHypothesisQueryMatcher.matches_description`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L286-L299`](../../../../../../robokudo/src/robokudo/utils/query.py#L286-L299) (14 LOC)

```python
def matches_description(self, *, object_hypothesis: ObjectHypothesis, requested_values: Any) -> bool
```

**Explanation:** Match generic requested descriptions against classification labels.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `requested_values`: `Any`

**Returns:** `bool` — Returns `self.any_requested_value_matches(requested_values=requested_values, candidate_values=candidate_values)`.

**Implementation Details:**
- Key calls: `self.any_requested_value_matches`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:84 (ObjectHypothesisQueryMatcher.__init__)`

### Class `QueryHandler`

**Source:** [`robokudo/src/robokudo/utils/query.py:L302-L401`](../../../../../../robokudo/src/robokudo/utils/query.py#L302-L401) | **Bases:** `object` | **Class references:** 7 prod, 13 test

QueryHandler provides an interface to interact with the ROS Action-based query
interface.

This wrapper eases the use of the various Blackboard variables devoted to the
communication with the query interface.

#### `QueryHandler.init_feedback_queue`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L312-L323`](../../../../../../robokudo/src/robokudo/utils/query.py#L312-L323) (12 LOC)

```python
@staticmethod
def init_feedback_queue() -> None
```

**Explanation:** Initializes the feedback queue on the Blackboard.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Queue`, `blackboard.set`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:330 (QueryHandler.get_feedback_queue)`
- Test references: `test/robokudo_test/test_utils_query.py:25 (TestUtilsQuery.test_init_feedback_queue)`, `test/robokudo_test/test_utils_query.py:31 (TestUtilsQuery.test_init_feedback_queue)`

#### `QueryHandler.get_feedback_queue`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L326-L333`](../../../../../../robokudo/src/robokudo/utils/query.py#L326-L333) (8 LOC)

```python
@staticmethod
def get_feedback_queue() -> Queue
```

**Explanation:** Retrieves and returns the feedback queue from the Blackboard.

**Returns:** `Queue` — Returns `blackboard.get(BBIdentifier.QUERY_FEEDBACK)`.

**Implementation Details:**
- Key calls: `blackboard.get`, `Blackboard`, `QueryHandler.init_feedback_queue`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:342 (QueryHandler.send_feedback)`
- Test references: `test/robokudo_test/test_utils_query.py:39 (TestUtilsQuery.test_get_feedback_queue)`

#### `QueryHandler.send_feedback`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L336-L343`](../../../../../../robokudo/src/robokudo/utils/query.py#L336-L343) (8 LOC)

```python
@staticmethod
def send_feedback(*, feedback: Query.Feedback) -> None
```

**Explanation:** Add a feedback part of the Query msg to the feedback queue, ready to be sent.

**Parameters:**
- `feedback`: `Query.Feedback` — The feedback message to send.

**Returns:** `None`

**Implementation Details:**
- Key calls: `feedback_queue.put`, `QueryHandler.get_feedback_queue`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:354 (QueryHandler.send_feedback_str)`
- Test references: `test/robokudo_test/test_utils_query.py:46 (TestUtilsQuery.test_send_feedback)`

#### `QueryHandler.send_feedback_str`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L346-L354`](../../../../../../robokudo/src/robokudo/utils/query.py#L346-L354) (9 LOC)

```python
@staticmethod
def send_feedback_str(*, feedback_str: str) -> None
```

**Explanation:** Add a simple string to the feedback to the feedback queue, ready to be sent.

**Parameters:**
- `feedback_str`: `str` — The string to send as feedback.

**Returns:** `None`

**Implementation Details:**
- Key calls: `QueryHandler.send_feedback`, `Query.Feedback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:186 (QueryFeedback.update)`, `robokudo/src/robokudo/annotators/query.py:234 (QueryFeedbackAndCount.update)`
- Test references: `test/robokudo_test/test_utils_query.py:55 (TestUtilsQuery.test_send_feedback_str)`

#### `QueryHandler.send_answer`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L357-L369`](../../../../../../robokudo/src/robokudo/utils/query.py#L357-L369) (13 LOC)

```python
@staticmethod
def send_answer(*, result: Query.Result) -> None
```

**Explanation:** Raise a standard RoboKudo Query Result as a query answer to the blackboard.

**Parameters:**
- `result`: `Query.Result` — The result to raise to the blackboard.

**Returns:** `None`

**Implementation Details:**
- Key calls: `QueryHandler.send_arbitrary_answer`, `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:292 (QueryReply.update)`, `robokudo/src/robokudo/annotators/query.py:423 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_query.py:64 (TestUtilsQuery.test_send_answer)`, `test/robokudo_test/test_utils_query.py:72 (TestUtilsQuery.test_send_answer_invalid_type)`

#### `QueryHandler.send_arbitrary_answer`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L372-L379`](../../../../../../robokudo/src/robokudo/utils/query.py#L372-L379) (8 LOC)

```python
@staticmethod
def send_arbitrary_answer(*, result: Any) -> None
```

**Explanation:** Raise any data as a query answer to the blackboard.

**Parameters:**
- `result`: `Any` — The data to raise to the blackboard.

**Returns:** `None`

**Implementation Details:**
- Key calls: `blackboard.set`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/query.py:369 (QueryHandler.send_answer)`
- Test references: `test/robokudo_test/test_utils_query.py:76 (TestUtilsQuery.test_send_arbitrary_answer)`

#### `QueryHandler.preempt_requested`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L382-L393`](../../../../../../robokudo/src/robokudo/utils/query.py#L382-L393) (12 LOC)

```python
@staticmethod
def preempt_requested() -> bool
```

**Explanation:** Checks whether a preempt request is pending on the blackboard.

**Returns:** `bool` — True if a preempt request is pending, False otherwise.

**Implementation Details:**
- Key calls: `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:367 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_query.py:85 (TestUtilsQuery.test_preempt_requested)`, `test/robokudo_test/test_utils_query.py:91 (TestUtilsQuery.test_preempt_requested)`, `test/robokudo_test/test_utils_query.py:97 (TestUtilsQuery.test_preempt_requested)`

#### `QueryHandler.acknowledge_preempt_request`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/query.py:L396-L401`](../../../../../../robokudo/src/robokudo/utils/query.py#L396-L401) (6 LOC)

```python
@staticmethod
def acknowledge_preempt_request() -> None
```

**Explanation:** Acknowledges the preempt request on the blackboard.

**Returns:** `None`

**Implementation Details:**
- Key calls: `blackboard.set`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:368 (GenerateQueryResult.update)`
- Test references: `test/robokudo_test/test_utils_query.py:105 (TestUtilsQuery.test_acknowledge_preempt_request)`
