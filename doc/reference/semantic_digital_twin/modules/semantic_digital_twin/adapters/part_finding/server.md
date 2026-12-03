[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.part_finding.server`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py) (372 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 18 total functions/methods (13 active, 2 test-only, 3 unreferenced)

## Overview

Implements `PartFindingServer` (a `ThreadingHTTPServer` wrapper), `PartFindingRequestHandler`, and `PartFindingCache` to serve cached, lock-serialized VLM+SAM part-localization requests over HTTP.

> **Module docstring:** A server that finds the parts of shapes for clients that have no GPU, such as the one on
the institute's internal server. Start it with ``semantic-digital-twin-part-finding-
server``, see `semantic_digital_twin.adapters.part_finding.command_line`.

The server answers one query at a time and keeps every answer, so the same question
about the same shape is only ever worked out once.

> **Warning:** The server checks no credentials; run it only inside a trusted network.

## Contents

- **Classes:** [`PartFindingCache`](#class-partfindingcache) (3 methods), [`PartFindingServer`](#class-partfindingserver) (9 methods), [`PartFindingRequestHandler`](#class-partfindingrequesthandler) (6 methods)

## Classes

### Class `PartFindingCache`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L59-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L59-L99) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

The parts found for every query so far, one file per query and locator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | `field(default_factory=lambda: create_cache_dir('part_finding'))` | Where the answers are kept. |

#### `PartFindingCache.key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L69-L76`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L69-L76) (8 LOC)

```python
def key(self, query: PartQuery, locator: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `PartQuery` — A query.
- `locator`: `str` — The settings of the locator that answers it.

**Returns:** `str` — A name that is the same exactly for the same query to the same locator.

**Implementation Details:**
- Key calls: `hashlib.sha256(content.encode()).hexdigest`, `hashlib.sha256`, `content.encode`, `json.dumps`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:217 (PartFindingServer.answer)`

#### `PartFindingCache.read`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L78-L86`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L78-L86) (9 LOC)

```python
def read(self, key: str) -> list[LocatedPart] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `str` — The query's key.

**Returns:** `list[LocatedPart] | None` — The parts found for it before; `None` if it was not answered yet.

**Implementation Details:**
- Key calls: `from_json`, `json.loads`, `path.read_text`, `path.is_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:218 (PartFindingServer.answer)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:231 (PartFindingServer.answer)`

#### `PartFindingCache.write`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L88-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L88-L99) (12 LOC)

```python
def write(self, key: str, parts: list[LocatedPart]) -> None
```

**Explanation:** Keep the parts found for a query.

The file appears only once it is complete.

**Parameters:**
- `key`: `str` — The query's key.
- `parts`: `list[LocatedPart]` — The parts found for it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `os.replace`, `partial_path.write_text`, `json.dumps`, `to_json`, `path.with_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:235 (PartFindingServer.answer)`

### Class `PartFindingServer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L106-L281`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L106-L281) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 2 test

Answers part queries over http with a locator that runs on this machine.

The server listens as soon as it is created; `serve_forever` or `start`
makes it answer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `locator` | `VisionLanguagePartLocator` | *(required)* | Finds the parts. |
| `host` | `str` | `'0.0.0.0'` | The address the server listens on. |
| `port` | `int` | `8790` | The port the server listens on; 0 picks a free one. |
| `cache` | `PartFindingCache` | `field(default_factory=PartFindingCache)` | Keeps the answers. |
| `maximum_faces` | `int` | `1000000` | The most faces a query's shape may have. |
| `maximum_request_bytes` | `int` | `512 * 2 ** 20` | The largest query the server reads, compressed. |
| `waiting_queries` | `int` | `field(default=0, init=False)` | How many queries are waiting for the locator, the one it is working on included. |
| `_locator_lock` | `threading.Lock` | `field(default_factory=threading.Lock, init=False)` | Lets one query at a time use the locator. |
| `_counter_lock` | `threading.Lock` | `field(default_factory=threading.Lock, init=False)` | Guards `waiting_queries`. |
| `http_server` | `ThreadingHTTPServer` | `field(init=False)` | Listens for and answers the requests. |

#### `PartFindingServer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L164-L167`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L164-L167) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Instantiates the underlying `ThreadingHTTPServer` bound to `(self.host, self.port)` using `partial(PartFindingRequestHandler, self)` as the request handler factory.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.http_server`
- Key calls: `ThreadingHTTPServer`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartFindingServer.url`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L170-L174`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L170-L174) (5 LOC)

```python
@property
def url(self) -> str
```

**Explanation:** Read-only property returning `f'http://localhost:{self.http_server.server_address[1]}'`.

**Returns:** `str` — The address clients on this machine reach the server at.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:190 (PartFindingServer.serve_forever)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:69 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:78 (test_a_repeated_query_is_answered_from_the_cache)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:107 (test_a_shape_with_too_many_faces_is_refused)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:118 (test_a_query_for_a_relationship_the_annotation_does_not_have_is_refused)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:124 (test_the_status_names_the_locator)` (+2 more)

#### `PartFindingServer.locator_settings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L177-L183`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L177-L183) (7 LOC)

```python
@property
def locator_settings(self) -> str
```

**Explanation:** Read-only property returning `json.dumps(to_json(self.locator), sort_keys=True)`.

**Returns:** `str` — The locator's settings as json, such as its models and the prompt, which the cache keys its answers by. A model is named by its enum member, so clear the cache after pinning a member to a new revision.

**Implementation Details:**
- Key calls: `json.dumps`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:190 (PartFindingServer.serve_forever)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:216 (PartFindingServer.answer)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:259 (PartFindingServer.status)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:86 (test_a_repeated_query_is_answered_from_the_cache)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:126 (test_the_status_names_the_locator)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:144 (test_a_client_asks_the_server_the_environment_names)`

#### `PartFindingServer.serve_forever`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L185-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L185-L191) (7 LOC)

```python
def serve_forever(self) -> None
```

**Explanation:** Load the locator's models and answer requests until the process is stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.http_server.serve_forever`, `logger.info`, `self.locator.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:128 (PartFindingCommandLine.run)`

#### `PartFindingServer.start`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L193-L201`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L193-L201) (9 LOC)

```python
def start(self) -> threading.Thread
```

**Explanation:** Answer requests in the background until `stop` is called.

**Returns:** `threading.Thread` — The thread answering them.

**Implementation Details:**
- Key calls: `thread.start`, `threading.Thread`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:63 (server)`

#### `PartFindingServer.stop`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L203-L208`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L203-L208) (6 LOC)

```python
def stop(self) -> None
```

**Explanation:** Stop answering requests and release the port.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.http_server.server_close`, `self.http_server.shutdown`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:65 (server)`

#### `PartFindingServer.answer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L210-L252`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L210-L252) (43 LOC)

```python
def answer(self, query: PartQuery) -> PartFindingAnswer
```

**Explanation:** Answers a `PartQuery` by checking `self.cache` under a key derived from `(query, self.locator_settings)` and returning immediately on a cache hit. On a miss, it increments `waiting_queries` under `_counter_lock`, serializes model inference with `_locator_lock` (re-checking the cache in case an identical concurrent query finished while waiting), runs `self.locator.locate(query)`, persists the result to cache, logs timing, and returns a `PartFindingAnswer`.

**Parameters:**
- `query`: `PartQuery` — A query.

**Returns:** `PartFindingAnswer` — The parts found for it, from the cache if it was asked before.

**Implementation Details:**
- Mutates state: `self.waiting_queries`
- Key calls: `PartFindingAnswer`, `timedelta`, `logger.info`, `len`, `time.perf_counter`, `self.cache.read`, `self.locator.locate`, `self.cache.write`, `self.cache.key`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:350 (PartFindingRequestHandler.do_POST)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:440 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:101 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:131 (ClientFollowingTheStates._follow)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:98 (test_a_query_the_locator_fails_on_is_no_longer_waiting)`

#### `PartFindingServer.status`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L254-L260`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L254-L260) (7 LOC)

```python
def status(self) -> PartFindingServerStatus
```

**Explanation:** Implementation defined in source.

**Returns:** `PartFindingServerStatus` — Which locator the server runs and how busy it is.

**Implementation Details:**
- Key calls: `PartFindingServerStatus`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:326 (PartFindingRequestHandler.do_GET)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:100 (test_a_query_the_locator_fails_on_is_no_longer_waiting)`

#### `PartFindingServer.is_answerable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L262-L281`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L262-L281) (20 LOC)

```python
def is_answerable(self, query: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Any` — What a client sent.

**Returns:** `bool` — Whether it is a query about parts of a part-whole relationship type that this server can find.

**Implementation Details:**
- Key calls: `set`, `PartRelationshipInspector.all_of_type`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:344 (PartFindingRequestHandler.do_POST)`

### Class `PartFindingRequestHandler`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L288-L372`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L288-L372) | **Bases:** `BaseHTTPRequestHandler` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Answers one http request to a `PartFindingServer`.

The http server creates one for each request, which is answered as soon as it is
created.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `part_finding_server` | `PartFindingServer` | *(required)* | The server the request is answered for. |
| `request` | `socket.socket` | *(required)* | The connection the request came in on. |
| `client_address` | `tuple[str, int]` | *(required)* | The address of the client. |
| `server` | `ThreadingHTTPServer` | *(required)* | The http server that received the request. |

#### `PartFindingRequestHandler.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L316-L317`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L316-L317) (2 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Completes dataclass initialization of `PartFindingRequestHandler` by delegating to `BaseHTTPRequestHandler.__init__(self.request, self.client_address, self.server)` so the incoming HTTP request is processed.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartFindingRequestHandler.do_GET`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L319-L326`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L319-L326) (8 LOC)

```python
def do_GET(self) -> None
```

**Explanation:** Answer a status request.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._send_json`, `to_json`, `self.part_finding_server.status`, `self._send_empty`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartFindingRequestHandler.do_POST`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L328-L350`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L328-L350) (23 LOC)

```python
def do_POST(self) -> None
```

**Explanation:** Answer a part query.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._send_json`, `to_json`, `server.answer`, `len`, `self._send_empty`, `server.is_answerable`, `from_json`, `json.loads`, `self.headers.get`, `gzip.decompress` (+2 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartFindingRequestHandler.log_message`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L352-L353`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L352-L353) (2 LOC)

```python
def log_message(self, message_format: str, *arguments: Any) -> None
```

**Explanation:** Overrides `BaseHTTPRequestHandler.log_message` to route HTTP request logs through the module's `logger.debug` instead of writing directly to `stderr`.

**Parameters:**
- `message_format`: `str`
- `*arguments`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartFindingRequestHandler._send_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L355-L364`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L355-L364) (10 LOC)

```python
def _send_json(self, content: Any) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `content`: `Any` — The json to answer with, with status 200.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.wfile.write`, `self.end_headers`, `self.send_header`, `str`, `len`, `self.send_response`, `json.dumps(content).encode`, `json.dumps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:326 (PartFindingRequestHandler.do_GET)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:350 (PartFindingRequestHandler.do_POST)`

#### `PartFindingRequestHandler._send_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L366-L372`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py#L366-L372) (7 LOC)

```python
def _send_empty(self, status: HTTPStatus) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `status`: `HTTPStatus` — The status to answer with, without a body.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.end_headers`, `self.send_header`, `self.send_response`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:324 (PartFindingRequestHandler.do_GET)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:334 (PartFindingRequestHandler.do_POST)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:338 (PartFindingRequestHandler.do_POST)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:345 (PartFindingRequestHandler.do_POST)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:348 (PartFindingRequestHandler.do_POST)`
