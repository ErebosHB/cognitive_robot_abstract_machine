[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `cognitive_robot_abstract_machine.pull_request_labels`

- **Source:** [`cognitive_robot_abstract_machine/pull_request_labels.py`](../../../../../cognitive_robot_abstract_machine/pull_request_labels.py) (46 lines)
- **Package / Subpackage:** `root/cognitive_robot_abstract_machine`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Structured `StrEnum` (`ChangeKindLabel`) defining the canonical GitHub pull-request change-kind labels (`api-break`, `new-feature`, `bug-fix`, `documentation`, `dev-tools`, `maintenance`). Referenced by `agent_rules.py` (`PullRequestLabelsRules`) so generated `AGENTS.md` policy text stays strictly synchronized with the repository's GitHub label taxonomy.

> **Module docstring:** The labels of pull requests on this repository.

## Contents

- **Classes:** [`ChangeKindLabel`](#class-changekindlabel) (0 methods)

## Classes

### Class `ChangeKindLabel`

**Source:** [`cognitive_robot_abstract_machine/pull_request_labels.py:L12-L46`](../../../../../cognitive_robot_abstract_machine/pull_request_labels.py#L12-L46) | **Bases:** `StrEnum` | **Class references:** 11 prod, 0 test

A label naming a kind of change a pull request makes, whose value is the label's
text.

*No methods defined directly on this class (pure data/enum/marker class).*
