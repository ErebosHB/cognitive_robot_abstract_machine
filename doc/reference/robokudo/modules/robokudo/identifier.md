[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.identifier`

- **Source:** [`robokudo/src/robokudo/identifier.py`](../../../../../robokudo/src/robokudo/identifier.py) (45 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `BBIdentifier`, the canonical registry of `py_trees` `Blackboard` string keys shared across RoboKudo pipelines, query action servers, and process singletons (`QUERY_SERVER`, `QUERY_SERVER_IN_PIPELINE`, `QUERY_ANSWER`, `QUERY_FEEDBACK`, `QUERY_PREEMPT_REQUESTED`, `QUERY_PREEMPT_ACK`, `BLACKBOARD_EXCEPTION_NAME`, `ROBOKUDO`).

> **Module docstring:** Blackboard identifier constants for RoboKudo.

This module provides a set of constants used to identify and access data stored
in the behavior tree's blackboard. These identifiers are used consistently across
the codebase to ensure proper data access and communication between components.

## Contents

- **Classes:** [`BBIdentifier`](#class-bbidentifier) (0 methods)

## Classes

### Class `BBIdentifier`

**Source:** [`robokudo/src/robokudo/identifier.py:L10-L45`](../../../../../robokudo/src/robokudo/identifier.py#L10-L45) | **Bases:** `object` | **Class references:** 50 prod, 21 test

Constants for accessing data on the behavior tree's blackboard.

This class defines string constants that serve as keys for storing and
retrieving data from the blackboard. The constants are used primarily for:

* Action server communication
* Query handling
* Exception management

The constants ensure consistent access to blackboard data across the system.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `QUERY_SERVER` | `str` | `'query_server'` | Action server instance for handling queries |
| `QUERY_SERVER_IN_PIPELINE` | `str` | `'query_server_in_pipeline'` | Indicate that a node in the pipeline actually requires the Action Server |
| `QUERY_ANSWER` | `str` | `'query_answer'` | Result message instance from the action server (typically `robokudo_msgs.msg.QueryResult`) |
| `QUERY_FEEDBACK` | `str` | `'query_feedback'` | Feedback message for the action server |
| `QUERY_PREEMPT_REQUESTED` | `str` | `'query_preempt_requested'` | Flag indicating if preemption was requested |
| `QUERY_PREEMPT_ACK` | `str` | `'query_preempt_ack'` | Flag indicating if preemption was acknowledged |
| `BLACKBOARD_EXCEPTION_NAME` | `str` | `'exception'` | Name for storing exceptions on the blackboard |
| `ROBOKUDO` | `str` | `'robokudo'` | The `robokudo.process.RoboKudo` running in this process |

*No methods defined directly on this class (pure data/enum/marker class).*
