[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.part_finding.protocol`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py) (127 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the HTTP wire protocol enums (`PartFindingRoute`, `EnvironmentVariable`, `HeaderName`, `ContentType`, `ContentEncoding`) and `PartFindingAnswer` response dataclass shared by `PartFindingServer` and `RemotePartLocator`.

> **Module docstring:** What a part finding server and its clients say to each other over http.

## Contents

- **Classes:** [`PartFindingRoute`](#class-partfindingroute) (0 methods), [`EnvironmentVariable`](#class-environmentvariable) (0 methods), [`HeaderName`](#class-headername) (0 methods), [`ContentType`](#class-contenttype) (0 methods), [`ContentEncoding`](#class-contentencoding) (0 methods), [`PartFindingAnswer`](#class-partfindinganswer) (0 methods), [`PartFindingServerStatus`](#class-partfindingserverstatus) (0 methods)

## Classes

### Class `PartFindingRoute`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L14-L29`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L14-L29) | **Bases:** `StrEnum` | **Class references:** 7 prod, 0 test

The paths a part finding server answers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EnvironmentVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L32-L40`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L32-L40) | **Bases:** `StrEnum` | **Class references:** 3 prod, 3 test

The environment variables clients of a part finding server read.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HeaderName`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L43-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L43-L61) | **Bases:** `StrEnum` | **Class references:** 9 prod, 0 test

The http headers the server and its clients read or write.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContentType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L64-L72`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L64-L72) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The content types the server and its clients send.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContentEncoding`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L75-L83`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L75-L83) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The encodings a query may be sent in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartFindingAnswer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L87-L110`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L87-L110) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

What the server answers a query with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parts` | `list[LocatedPart]` | *(required)* | The parts found. |
| `locator` | `str` | *(required)* | The settings of the locator that found them, as json. |
| `duration` | `timedelta` | *(required)* | How long finding them took, or reading them from the cache. |
| `from_cache` | `bool` | *(required)* | Whether the parts were found for the same query before. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartFindingServerStatus`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py:L114-L127`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/protocol.py#L114-L127) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

What the server answers a status request with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `locator` | `str` | *(required)* | The settings of the locator the server finds parts with, as json. |
| `waiting_queries` | `int` | *(required)* | How many queries are waiting for the locator, the one it is working on included. |

*No methods defined directly on this class (pure data/enum/marker class).*
