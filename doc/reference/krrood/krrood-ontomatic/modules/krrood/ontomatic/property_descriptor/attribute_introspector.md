[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../../README.md)

# Module `krrood.ontomatic.property_descriptor.attribute_introspector`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py) (53 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `DescriptorAwareIntrospector`, an `AttributeIntrospector` implementation that discovers both public dataclass fields and `PropertyDescriptor`-backed attributes on `Symbol` classes. Maps each discovered descriptor attribute to its backing `WrappedField.field` under the public attribute name so `ClassDiagram` construction captures ontomatic relations.

## Contents

- **Classes:** [`DescriptorAwareIntrospector`](#class-descriptorawareintrospector) (1 methods)

## Classes

### Class `DescriptorAwareIntrospector`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py:L14-L53`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py#L14-L53) | **Bases:** `AttributeIntrospector` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Discover dataclass fields plus EQL descriptor-backed attributes.

Public attributes that implement the descriptor protocol (`__get__` and `__set__`)
and expose an `attr_name` are mapped to their hidden backing dataclass field, but
are presented under the public attribute name.

#### `DescriptorAwareIntrospector.discover`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py:L23-L53`](../../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/attribute_introspector.py#L23-L53) (31 LOC)

```python
def discover(self, *, owner_cls: type) -> list[DiscoveredAttribute]
```

**Explanation:** Overrides `AttributeIntrospector.discover` to inspect `owner_cls` for both regular public dataclass fields and `PropertyDescriptor`-backed attributes. First indexes `dataclasses.fields(owner_cls)` and emits `DiscoveredAttribute` entries for every non-underscore field, then scans `dir(owner_cls)` for public attributes whose class attribute is a `PropertyDescriptor` instance and exposes each with its `wrapped_field.field` and descriptor reference so `ClassDiagram` captures ontomatic relations.

**Inherited Contract (`krrood.class_diagrams.attribute_introspector.AttributeIntrospector.discover`):** Return discovered attributes for `owner_cls`.

The `field` of each result must be a dataclass `Field` belonging to `owner_cls`,
while `public_name` is how it should be addressed and displayed.

**Parameters:**
- `owner_cls`: `type`

**Returns:** `list[DiscoveredAttribute]`

**Implementation Details:**
- Key calls: `dir`, `public_name.startswith`, `getattr`, `isinstance`, `discovered.append`, `DiscoveredAttribute`, `all_dc_fields.values`, `f.name.startswith`, `dc_fields`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.class_diagrams.attribute_introspector.AttributeIntrospector.discover) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.attribute_introspector.AttributeIntrospector.discover`
