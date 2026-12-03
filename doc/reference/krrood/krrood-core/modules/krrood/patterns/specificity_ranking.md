[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.specificity_ranking`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py) (192 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 4 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Provides domain-agnostic specificity-ranked selection primitives (`maxima`, `sole_maximum`, `mro_depth`, `concrete_subclasses`) and the abstract rule-family base classes `SpecificityRankedAlternative` and `SpecificityRule`. Discovers all concrete subclasses via `recursive_subclasses`, evaluates each candidate's `guard`/`applies` predicate, and selects the unique highest-specificity winner (raising `AmbiguousRuleError` on ties); underpins `krrood-code-generation`'s `SourceEmitter`, `krrood-ormatic` storage rules, and EQL verbalization grammars.

> **Module docstring:** Generic specificity-ranked selection: pick the single most-specific candidate from a
set, with class-hierarchy depth as the usual ranking key.

These are domain-agnostic. `SpecificityRule` builds a family of guarded
alternatives on them; the verbalization grammar and ORMatic's field storage rules are
such families, and the verbalization `PhraseRule` registry ranks its rules with the
same functions.

## Contents

- **Top-Level Functions:** [`maxima`](#maxima), [`sole_maximum`](#sole_maximum), [`mro_depth`](#mro_depth), [`concrete_subclasses`](#concrete_subclasses)
- **Classes:** [`SpecificityRankedAlternative`](#class-specificityrankedalternative) (4 methods), [`SpecificityRule`](#class-specificityrule) (2 methods)

## Top-Level Functions

### `maxima`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L27-L44`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L27-L44) (18 LOC)

```python
def maxima(candidates: Sequence[_T], key: Callable[[_T], Any]) -> list[_T]
```

**Explanation:** >>> maxima(["a", "abc", "ab"], key=len)
['abc']
>>> maxima(["ab", "cd", "a"], key=len)
['ab', 'cd']
>>> maxima([], key=len)
[]

**Parameters:**
- `candidates`: `Sequence[_T]` — Items already filtered to those that apply.
- `key`: `Callable[[_T], Any]` — Specificity key; the highest value wins.

**Returns:** `list[_T]` — Every candidate sharing the maximum *key* (more than one ⇒ a tie); empty when there are no candidates.

**Implementation Details:**
- Key calls: `key`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:65 (sole_maximum)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:147 (test_maxima_returns_all_co_maximal_candidates)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:148 (test_maxima_returns_all_co_maximal_candidates)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:149 (test_maxima_returns_all_co_maximal_candidates)`

### `sole_maximum`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L47-L68`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L47-L68) (22 LOC)

```python
def sole_maximum(candidates: Sequence[_T], key: Callable[[_T], Any], collision_error: Callable[[list[_T]], Exception]) -> _T | None
```

**Explanation:** Selects the unique highest-ranked element from `candidates` using `maxima(candidates, key)`. Returns `None` when `candidates` is empty, returns `winners[0]` when exactly one candidate achieves the maximum specificity, and raises `collision_error(winners)` when two or more candidates tie, keeping tie-error construction decoupled from the ranking engine.

**Contract (Docstring):** >>> sole_maximum(["a", "abc", "ab"], key=len, collision_error=AssertionError)
'abc'
>>> sole_maximum([], key=len, collision_error=AssertionError) is None
True

**Parameters:**
- `candidates`: `Sequence[_T]` — Items already filtered to those that apply.
- `key`: `Callable[[_T], Any]` — Specificity key; the highest value wins.
- `collision_error`: `Callable[[list[_T]], Exception]` — Builds the exception to raise when several candidates tie, given the tied candidates. Injected so this stays decoupled from any one caller's exception type.

**Returns:** `_T | None` — The single most-specific candidate by *key*, or `None` when empty.

**Implementation Details:**
- Key calls: `len`, `collision_error`, `maxima`
- Raises: `Exception` (The *collision_error* result when two or more candidates are equally specific.); `collision_error`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 2)
- Cross-package callers: `cramph/src/cramph/composites.py:1046 (ChildChooserAccess.chooser_for)`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:164 (SpecificityRankedAlternative.most_applicable)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:115 (SelectorBranchSemantics.most_specific_for)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:247 (select)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:156 (test_sole_maximum_raises_supplied_error_on_tie)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:158 (test_sole_maximum_raises_supplied_error_on_tie)`

### `mro_depth`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L71-L82`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L71-L82) (12 LOC)

```python
def mro_depth(cls: type) -> int
```

**Explanation:** Computes a class's specificity score as `len(cls.__mro__)`. Because every subclass adds at least one class to its method resolution order, more-derived subclasses strictly outrank the base rules or emitters they refine across `SpecificityRankedAlternative`, `SourceEmitter`, ORMatic storage rules, and EQL verbalization rules.

**Contract (Docstring):** >>> mro_depth(object)
1
>>> mro_depth(bool) > mro_depth(int)
True

**Returns:** `int` — Its specificity — deeper in the hierarchy ⇒ more specific (a subclass outranks the alternative it refines).

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 1)
- Cross-package callers: `cramph/src/cramph/composites.py:1052 (ChildChooserAccess.chooser_for)`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:92 (SourceEmitter.specificity)`, `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:139 (SpecificityRankedAlternative.specificity)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:117 (SelectorBranchSemantics.most_specific_for)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:252 (select)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:250 (select)`
- Test references: `test/krrood_test/test_patterns/test_specificity_rule.py:134 (TypeHandlingAlternative.specificity)`

### `concrete_subclasses`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L85-L108`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L85-L108) (24 LOC)

```python
def concrete_subclasses(base: type[_T]) -> list[type[_T]]
```

**Explanation:** Discovers every instantiable transitive subclass of `base` by filtering `recursive_subclasses(base)` through `not inspect.isabstract(subclass)`. Serves as the single subclass-discovery primitive for rule and emitter families across `krrood-core`, `krrood-code-generation`, `krrood-ormatic`, and `krrood-eql`.

**Contract (Docstring):** Every concrete (instantiable) transitive subclass of *base*, abstract intermediates
excluded — the single subclass-discovery primitive.

>>> from abc import ABC, abstractmethod
>>> class Shape(ABC):
...     @abstractmethod
...     def area(self): ...
>>> class Polygon(Shape, ABC):  # still abstract
...     pass
>>> class Square(Polygon):
...     def area(self): return 1
>>> [cls.__name__ for cls in concrete_subclasses(Shape)]
['Square']

**Parameters:**
- `base`: `type[_T]` — The family / rule base class.

**Returns:** `list[type[_T]]` — Its concrete transitive subclasses.

**Implementation Details:**
- Key calls: `recursive_subclasses`, `inspect.isabstract`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 4)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:360 (CameraDistortion.get_type_for_model)`
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:78 (SourceEmitter.alternatives)`, `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:147 (SpecificityRankedAlternative.alternatives)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:112 (SelectorBranchSemantics.most_specific_for)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py:54 (PhraseRuleRegistry.loaded_rules)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:162 (_concrete_type_alternatives)`
- Test references: `test/krrood_test/test_eql/test_core/test_condition_source_emission.py:83 (test_every_conclusion_selector_has_a_branch_emitter)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:37 (_discovered_grammar_rule_types)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:56 (test_concrete_subclasses_excludes_abstract_bases)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_registry.py:98 (test_registry_excludes_a_rule_that_opts_out_of_the_grammar)`

## Classes

### Class `SpecificityRankedAlternative`

**Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L114-L170`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L114-L170) | **Bases:** `ABC` | **Class references:** 5 prod, 2 test

An alternative of its family: its `guard` decides whether it applies to a
subject and its `specificity` ranks it; equally specific alternatives that
both apply raise `krrood.patterns.exceptions.AmbiguousRuleError`.

.. seealso:: Production-rule selection; the systemic-functional "most delicate system
    wins" principle (:cite:t:`halliday2014functional`).

#### `SpecificityRankedAlternative.guard`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L126-L130`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L126-L130) (5 LOC)

```python
@classproperty
@abstractmethod
def guard(cls) -> Callable[..., bool]
```

**Explanation:** The test that is true when this alternative decides for a subject; it takes the
subject as the keyword arguments given to `most_applicable`.

**Returns:** `Callable[..., bool]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.code_generation.source_emission.SourceEmitter.guard`, `krrood.patterns.specificity_ranking.SpecificityRule.guard`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.guard`
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:162 (SpecificityRankedAlternative.most_applicable)`

#### `SpecificityRankedAlternative.specificity`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L133-L139`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L133-L139) (7 LOC)

```python
@classproperty
def specificity(cls) -> int
```

**Explanation:** The rank of this alternative among those that apply; the highest wins.

A more-derived alternative outranks the alternative it refines.

**Returns:** `int` — Returns `mro_depth(cls)`.

**Implementation Details:**
- Key calls: `mro_depth`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.code_generation.source_emission.SourceEmitter.specificity`
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:166 (SpecificityRankedAlternative.most_applicable)`

#### `SpecificityRankedAlternative.alternatives`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L142-L147`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L142-L147) (6 LOC)

```python
@classmethod
def alternatives(cls) -> list[type[SpecificityRankedAlternative]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type[SpecificityRankedAlternative]]` — The concrete alternative subclasses of this family, transitively, with abstract family bases excluded.

**Implementation Details:**
- Key calls: `concrete_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.code_generation.source_emission.SourceEmitter.alternatives`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:161 (SpecificityRankedAlternative.most_applicable)`
- Test references: `test/krrood_test/test_patterns/test_specificity_rule.py:175 (test_alternatives_are_the_concrete_rules_of_the_family)`

#### `SpecificityRankedAlternative.most_applicable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L150-L170`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L150-L170) (21 LOC)

```python
@classmethod
def most_applicable(cls, **subject: Any) -> type[SpecificityRankedAlternative] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `**subject`: `Any` — Forwarded to each alternative's `guard`.

**Returns:** `type[SpecificityRankedAlternative] | None` — The most specific alternative whose guard holds for `subject`, or `None`.

**Implementation Details:**
- Key calls: `sole_maximum`, `AmbiguousRuleError`, `cls.alternatives`, `alternative.guard`
- Raises: `AmbiguousRuleError` (When several alternatives are equally specific.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 13)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py:124 (SourceEmitter.emit_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:86 (ConditionAssembler.predicate)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:477 (place)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:150 (restriction_subject)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:300 (ranking_surface)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:219 (DiscourseModel.from_expression)` (+3 more)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_leaf_realization.py:62 (test_each_kind_of_leaf_selects_its_realization)`, `test/krrood_test/test_eql/test_verbalization/test_leaf_realization.py:72 (test_a_leaf_no_realization_applies_to_stays_as_it_is)`, `test/krrood_test/test_eql/test_verbalization/test_limit_verbalization.py:254 (test_ranking_form_selection)`, `test/krrood_test/test_eql/test_verbalization/test_restriction_placement.py:51 (test_attribute_predicate_selects_the_whose_form)`, `test/krrood_test/test_eql/test_verbalization/test_restriction_placement.py:65 (test_range_fold_selects_the_whose_range_form)` (+8 more)

### Class `SpecificityRule`

**Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L173-L192`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L173-L192) | **Bases:** `SpecificityRankedAlternative`, `ABC` | **Class references:** 13 prod, 4 test

A specificity-ranked alternative whose guard is `applies`, ranked by class
depth: an alternative that subclasses another and refines its guard outranks it.

#### `SpecificityRule.guard`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L180-L184`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L180-L184) (5 LOC)

```python
@classproperty
def guard(cls) -> Callable[..., bool]
```

**Explanation:** `applies`.

**Returns:** `Callable[..., bool]` — Returns `cls.applies`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRankedAlternative.guard) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRankedAlternative.guard`

#### `SpecificityRule.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:L188-L192`](../../../../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py#L188-L192) (5 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, **subject: Any) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `**subject`: `Any` — The subject, keyed by the parameters of the family's guard.

**Returns:** `bool` — True when this alternative decides for the given subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.SuperlativeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhoseRangeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.AbsenceForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.RelationalBindingForm.applies` (+26 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/specificity_ranking.py:184 (SpecificityRule.guard)`
