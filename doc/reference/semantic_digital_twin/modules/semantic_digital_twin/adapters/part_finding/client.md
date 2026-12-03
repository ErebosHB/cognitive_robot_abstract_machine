[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.part_finding.client`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py) (108 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (4 active, 1 test-only, 0 unreferenced)

## Overview

Implements `RemotePartLocator`, an HTTP client that sends `PartQuery` payloads to a remote part-finding server configured via `PART_FINDING_SERVER_URL` so GPU-less clients can locate semantic object parts.

> **Module docstring:** Asking a part finding server, such as the institute's internal one, where the parts of a
shape are.

## Contents

- **Classes:** [`RemotePartLocator`](#class-remotepartlocator) (5 methods)

## Classes

### Class `RemotePartLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L39-L108`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py#L39-L108) | **Bases:** `PartLocator` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 8 test

Locates parts by asking a part finding server.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_url` | `str \| None` | `field(default_factory=lambda: os.environ.get(EnvironmentVariable.PART_FINDING_SERVER_URL))` | The address of the server; by default the value of the environment variable `SEMANTIC_DIGITAL_TWIN_PART_FINDING_SERVER_URL`. |
| `timeout` | `timedelta` | `timedelta(seconds=30)` | How long to wait for an answer, including the time the query waits behind others; the server takes about 5 seconds per object. |
| `session` | `requests.Session` | `field(default_factory=requests.Session)` | The connection the queries are sent on. |

#### `RemotePartLocator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L65-L69`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py#L65-L69) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validates during `RemotePartLocator` initialization that `self.base_url` was configured (either explicitly or from the environment), raising `PartFindingServerUnknownError` referencing `EnvironmentVariable.PART_FINDING_SERVER_URL` if it is `None`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `PartFindingServerUnknownError`
- Raises: `PartFindingServerUnknownError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RemotePartLocator.locate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L71-L72`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py#L71-L72) (2 LOC)

```python
def locate(self, query: PartQuery) -> list[LocatedPart]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `PartQuery` — The mesh and the parts wanted.

**Returns:** `list[LocatedPart]` — The parts found: for a relationship that holds a single part at most one, for one that holds any number each separate piece. A part that is not found is left out.

**Implementation Details:**
- Key calls: `self.answer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.locating.PartLocator.locate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.part_finding.locating.PartLocator.locate`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:69 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:70 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:107 (test_a_shape_with_too_many_faces_is_refused)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:118 (test_a_query_for_a_relationship_the_annotation_does_not_have_is_refused)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:194 (test_the_faces_of_a_handle_are_located)` (+4 more)

#### `RemotePartLocator.answer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L74-L91`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py#L74-L91) (18 LOC)

```python
def answer(self, query: PartQuery) -> PartFindingAnswer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `PartQuery` — The shape and the parts wanted.

**Returns:** `PartFindingAnswer` — The server's whole answer, with the parts and how it found them.

**Implementation Details:**
- Key calls: `from_json`, `response.json`, `PartFindingServerError`, `self.session.post`, `gzip.compress`, `json.dumps(to_json(query)).encode`, `json.dumps`, `to_json`, `self.timeout.total_seconds`, `self._url`
- Raises: `PartFindingServerError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:72 (RemotePartLocator.locate)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:440 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:101 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:131 (ClientFollowingTheStates._follow)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:80 (test_a_repeated_query_is_answered_from_the_cache)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:81 (test_a_repeated_query_is_answered_from_the_cache)` (+1 more)

#### `RemotePartLocator.status`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L93-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py#L93-L101) (9 LOC)

```python
def status(self) -> PartFindingServerStatus
```

**Explanation:** Implementation defined in source.

**Returns:** `PartFindingServerStatus` — Which locator the server runs and how busy it is.

**Implementation Details:**
- Key calls: `from_json`, `response.json`, `PartFindingServerError`, `self.session.get`, `self.timeout.total_seconds`, `self._url`
- Raises: `PartFindingServerError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:100 (test_a_query_the_locator_fails_on_is_no_longer_waiting)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:124 (test_the_status_names_the_locator)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:144 (test_a_client_asks_the_server_the_environment_names)`

#### `RemotePartLocator._url`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L103-L108`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py#L103-L108) (6 LOC)

```python
def _url(self, route: PartFindingRoute) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `route`: `PartFindingRoute` — A path the server answers.

**Returns:** `str` — Its address.

**Implementation Details:**
- Key calls: `self.base_url.rstrip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:79 (RemotePartLocator.answer)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:97 (RemotePartLocator.status)`
