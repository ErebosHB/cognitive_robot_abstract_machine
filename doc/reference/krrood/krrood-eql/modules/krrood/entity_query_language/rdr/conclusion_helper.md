[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.conclusion_helper`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py) (69 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 2 total functions/methods (0 active, 0 test-only, 2 unreferenced)

## Overview

Defines optional expert-assistance mixins (`ConclusionHelper`, `ConclusionSupportPresenter`, `ConclusionSuggester`) injectable into interactive EQL-RDR rule acquisition sessions to present supporting evidence or suggest candidate labels without coupling core RDR logic to UI or ML models.

> **Module docstring:** Optional, task-specific help for the expert while labelling a case.

A `ConclusionHelper` is an injectable collaborator the RDR consults during the
no-ground-truth fit (`ask_for_rule`). Each kind of help is its own mixin declaring the
one method it supplies, so a helper offers only what it implements and a consumer narrows
to the helpers offering what it needs:

* `ConclusionSupportPresenter` renders supporting material (e.g. show the image for
  an MNIST digit, a scene screenshot for a manipulation task, a plot of similar cases).
* `ConclusionSuggester` proposes a candidate conclusion the expert can accept or
  overwrite.

A helper may be both -- a model or an LLM explaining its reasoning as it presents and
proposing a label as it suggests.

## Contents

- **Classes:** [`ConclusionHelper`](#class-conclusionhelper) (0 methods), [`ConclusionSupportPresenter`](#class-conclusionsupportpresenter) (1 methods), [`ConclusionSuggester`](#class-conclusionsuggester) (1 methods)

## Classes

### Class `ConclusionHelper`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L28-L34`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py#L28-L34) | **Bases:** `ABC` | **Class references:** 2 prod, 0 test

A collaborator the expert may consult while labelling a case.

Declares no method of its own: what a helper offers is declared by the mixin it
inherits, so a consumer selects the helpers offering what it needs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConclusionSupportPresenter`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L37-L51`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py#L37-L51) | **Bases:** `ConclusionHelper` | **Class references:** 0 prod, 0 test

A helper that supplies supporting material for the case being labelled.

#### `ConclusionSupportPresenter.present`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L43-L51`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py#L43-L51) (9 LOC)

```python
@abstractmethod
def present(self, *, context: CaseContext) -> str | None
```

**Explanation:** Render supporting material for the case.

**Parameters:**
- `context`: `CaseContext` — Everything known about the case being labelled (the concrete instance, the shared variable, the current/target conclusion, the classification trace, and the resolved conclusion domain).

**Returns:** `str | None` — Text to show the expert, or `None` to contribute nothing.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ConclusionSuggester`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L54-L69`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py#L54-L69) | **Bases:** `ConclusionHelper` | **Class references:** 0 prod, 0 test

A helper that proposes a conclusion for the case being labelled.

#### `ConclusionSuggester.suggest`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L60-L69`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py#L60-L69) (10 LOC)

```python
@abstractmethod
def suggest(self, *, context: CaseContext) -> Any | None
```

**Explanation:** Propose a candidate conclusion for the case.

**Parameters:**
- `context`: `CaseContext` — Everything known about the case being labelled (see `ConclusionSupportPresenter.present`).

**Returns:** `Any | None` — A suggested conclusion value, or `None` for no suggestion. The value is validated against the conclusion domain before it is offered to the expert.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
