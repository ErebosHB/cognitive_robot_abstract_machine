[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.engine`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py) (140 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements the core F-algebra catamorphism (`fold`, `root_context`, `_with_source`) that traverses any EQL expression or synthetic fold artifact, honors binding overrides, selects the highest-specificity `PhraseRule`, manages `query_depth_scope`, and stamps source AST provenance onto produced `VerbalizationFragment` trees.

> **Module docstring:** The fold that builds a verbalization fragment for an expression from the grammar rules.

## Contents

- **Top-Level Functions:** [`root_context`](#root_context), [`fold`](#fold), [`_with_source`](#_with_source)

## Top-Level Functions

### `root_context`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:L35-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py#L35-L62) (28 LOC)

```python
def root_context(services: MicroplanningServices, rules: Sequence[PhraseRule], options: RenderOptions | None=None) -> RuleContext
```

**Explanation:** Constructs a `RuleContext` binding the single recursive fold continuation (`recurse=lambda child_node, child_options: fold(child_node, services, rules, child_options)`) along with pass-wide `services` and node-level `RenderOptions` (defaulting to a fresh `RenderOptions()`). Shared by both `fold` and the match assembler so new render flags propagate consistently through one definition.

**Contract (Docstring):** Build the `RuleContext` for one node — the **single** definition of the fold
continuation (`recurse`), shared by `fold` and the match assembler's root context, so a
new render flag is one field on `RenderOptions` rather than two duplicated lambdas.

>>> from krrood.entity_query_language.verbalization.context import MicroplanningServices
>>> robot = variable(Robot, [])
>>> context = root_context(MicroplanningServices.from_expression(expression=robot), PhraseRuleRegistry.loaded_rules())
>>> type(context.child(node=robot)).__name__
'NounPhrase'

**Parameters:**
- `services`: `MicroplanningServices` — The pass-wide microplanning services.
- `rules`: `Sequence[PhraseRule]` — The grammar to dispatch over.
- `options`: `RenderOptions | None` = `None` — The render flags for this node (defaults to all reset).

**Returns:** `RuleContext` — The context whose `child` re-enters `fold`.

**Implementation Details:**
- Key calls: `RuleContext`, `fold`, `RenderOptions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:105 (fold)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:106 (EQLVerbalizer._match_context)`

### `fold`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:L65-L116`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py#L65-L116) (52 LOC)

```python
def fold(node: FoldNode, services: MicroplanningServices, rules: Sequence[PhraseRule] | None=None, options: RenderOptions | None=None) -> VerbalizationFragment
```

**Explanation:** Core F-algebra catamorphism over an EQL AST (or synthetic coordination artifact like `RangeFold`/`CoindexedFold`) that converts expressions into structured `VerbalizationFragment` trees. Loads `PhraseRuleRegistry.loaded_rules()` when `rules` is omitted, short-circuits immediately if `services.binding.binding_overrides` holds a prebuilt override for `node._id_`, selects the most specific rule via `select(node, rules, context)` (raising `UnverbalizableExpressionError` if none apply), enters `services.configuration.query_depth_scope()` when `rule.enters_query_scope` is set, and attaches source provenance via `_with_source`.

**Contract (Docstring):** Verbalize *node* by dispatching it to its matching grammar rule and recursing — the
single catamorphism (fold) over the EQL expression tree.

A node carrying a pre-built binding override is returned directly, before any dispatch.
When no rule covers the node, an `UnverbalizableExpressionError` is raised rather than
degrading silently to the class name.

The recursion is an F-algebra fold (catamorphism) over the EQL algebra, with the grammar as
the algebra — see `krrood.entity_query_language.verbalization.fragments.base.fold_fragment`
for the catamorphism / F-algebra definition (:cite:t:`meijer1991bananas`; :cite:t:`bird1997algebra`).

The catamorphism is observable through `krrood.entity_query_language.verbalization.pipeline.verbalize_expression`,
which runs this fold and then lowers the produced tree — a two-hop chain dispatches the
attribute rule, which recurses on its variable child:

>>> verbalize_expression(variable(Robot, []).battery)
'the battery of a Robot'

**Parameters:**
- `node`: `FoldNode` — Any EQL expression, or a synthetic coordination artifact produced by conjunct reduction (`RangeFold` / `CoindexedFold`).
- `services`: `MicroplanningServices` — The pass-wide microplanning services (and render configuration).
- `rules`: `Sequence[PhraseRule] | None` = `None` — Grammar to dispatch over; defaults to the standard rule set.
- `options`: `RenderOptions | None` = `None` — The render flags to build *node* under (defaults to all reset).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `_with_source`, `rule.build`, `services.configuration.query_depth_scope`, `UnverbalizableExpressionError`, `select`, `root_context`, `isinstance`, `services.binding.binding_overrides.get`, `PhraseRuleRegistry.loaded_rules`
- Raises: `UnverbalizableExpressionError` (when no grammar rule covers *node*.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:57 (root_context)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:86 (EQLVerbalizer.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:121 (test_fold_dispatches_to_selected_rule)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:141 (test_fold_child_re_enters_the_fold)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:152 (test_fold_binding_override_short_circuits_before_dispatch)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:159 (test_fold_raises_when_no_rule_covers_the_node)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:184 (test_enters_query_scope_wraps_build_but_not_when)`

### `_with_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:L119-L140`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py#L119-L140) (22 LOC)

```python
def _with_source(fragment: VerbalizationFragment, node: FoldNode) -> VerbalizationFragment
```

**Explanation:** Stamp *node* as the fragment's provenance, so later passes can follow it back to the read
model. The innermost producer wins: a transparent wrapper (`An(Entity)`) returns its child's
fragment, which already carries the child's (the `Entity`'s) source, and is left untouched.

>>> from krrood.entity_query_language.verbalization.fragments.base import RoleFragment
>>> robot = variable(Robot, [])
>>> _with_source(RoleFragment.for_variable(label="Robot", expression=robot), robot).source is robot
True
>>> stamped = _with_source(RoleFragment.for_variable(label="Robot", expression=robot), robot)
>>> _with_source(stamped, variable(Robot, [])).source is robot
True

**Parameters:**
- `fragment`: `VerbalizationFragment` — The fragment a rule produced for *node*.
- `node`: `FoldNode` — The EQL node dispatched.

**Returns:** `VerbalizationFragment` — *fragment* with `source` set when it was not already (a fresh copy; never mutates a possibly-shared instance).

**Implementation Details:**
- Key calls: `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:115 (fold)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:116 (fold)`
