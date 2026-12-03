[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.ontology_to_python.property_type`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/property_type.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/property_type.py) (23 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `PropertyType` `StrEnum` distinguishing OWL `OBJECT_PROPERTY` (relating individuals to individuals) from `DATA_PROPERTY` (relating individuals to literal values) during ontology extraction and code generation.

> **Module docstring:** The kinds of OWL properties.

## Contents

- **Classes:** [`PropertyType`](#class-propertytype) (0 methods)

## Classes

### Class `PropertyType`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/property_type.py:L10-L23`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/property_type.py#L10-L23) | **Bases:** `StrEnum` | **Class references:** 5 prod, 8 test

The kind of an OWL property, by the kind of values it relates individuals to.

*No methods defined directly on this class (pure data/enum/marker class).*
