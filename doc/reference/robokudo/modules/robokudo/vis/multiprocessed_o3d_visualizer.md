[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.vis.multiprocessed_o3d_visualizer`

- **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py) (1605 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 21 classes, 0 top-level functions, 55 total functions/methods (50 active, 0 test-only, 5 unreferenced)

## Overview

Implements the default multiprocessed Open3D 3D visualizer (`O3DVisualizer`, `MultiprocessedViewer3D`, `MultiprocessedViewer3DClient`) backed by double-buffered POSIX shared memory (`SharedMemoryManager`) and typed memory-map codecs (`PointCloudMemoryMap`, `TriangleMeshMemoryMap`, `LineSetMemoryMap`, `OrientedBoundingBoxMemoryMap`, `MaterialRecordMemoryMap`, `HalfEdgeMemoryMap`, etc.) to stream 3D geometries to an isolated 60 Hz Open3D rendering process without OpenGL/Qt conflicts.

> **Module docstring:** Open3D-based visualization for RoboKudo pipelines.

This module provides 3D visualization capabilities for RoboKudo pipelines using Open3D.
It handles:

* 3D geometry visualization
* Point cloud rendering
* Camera control
* Coordinate frame display
* Window management

## Contents

- **Classes:** [`O3DVisualizer`](#class-o3dvisualizer) (4 methods), [`MemoryMap`](#class-memorymap) (0 methods), [`ObjectMemoryMap`](#class-objectmemorymap) (9 methods), [`ArrayMemoryMap`](#class-arraymemorymap) (1 methods), [`Geometry3DMemoryMap`](#class-geometry3dmemorymap) (5 methods), [`PointCloudMemoryMap`](#class-pointcloudmemorymap) (0 methods), [`LineSetMemoryMap`](#class-linesetmemorymap) (0 methods), [`MeshBaseMemoryMap`](#class-meshbasememorymap) (0 methods), [`TriangleMeshMemoryMap`](#class-trianglemeshmemorymap) (0 methods), [`OrientedBoundingBoxMemoryMap`](#class-orientedboundingboxmemorymap) (0 methods), [`AxisAlignedBoundingBoxMemoryMap`](#class-axisalignedboundingboxmemorymap) (0 methods), [`TetraMeshMemoryMap`](#class-tetrameshmemorymap) (0 methods), [`MaterialRecordMemoryMap`](#class-materialrecordmemorymap) (3 methods), [`HalfEdgeMemoryMap`](#class-halfedgememorymap) (3 methods), [`HalfEdgeTriangleMeshMemoryMap`](#class-halfedgetrianglemeshmemorymap) (0 methods), [`ObjectMemoryMapFactory`](#class-objectmemorymapfactory) (2 methods), [`Geometry3DMemoryMapFactory`](#class-geometry3dmemorymapfactory) (3 methods), [`MemoryMapTransport`](#class-memorymaptransport) (0 methods), [`SharedMemoryManager`](#class-sharedmemorymanager) (10 methods), [`MultiprocessedViewer3DClient`](#class-multiprocessedviewer3dclient) (6 methods), [`MultiprocessedViewer3D`](#class-multiprocessedviewer3d) (8 methods)

## Classes

### Class `O3DVisualizer`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L47-L131`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L47-L131) | **Bases:** `Visualizer`, `Visualizer.Observer` | **Class references:** 0 prod, 0 test

Open3D-based visualizer for 3D geometry data.

This class provides visualization of 3D geometry data from pipeline annotators using
Open3D windows. It supports:

* 3D geometry visualization
* Point cloud rendering
* Camera control
* Coordinate frame display
* Shared visualization state

> **Note:**
    This Visualizer works with a shared state and needs notifications

#### `O3DVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L63-L70`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L63-L70) (8 LOC)

```python
def __init__(self, *args: Any, **kwargs: Any) -> None
```

**Explanation:** Initialize the Open3D visualizer.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.viewer3d`
- Key calls: `self.shared_visualizer_state.register_observer`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.vis.visualizer.Visualizer.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.__init__`

#### `O3DVisualizer.notify`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L72-L82`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L72-L82) (11 LOC)

```python
def notify(self, *, observable: Visualizer.Observable, **kwargs: Any) -> None
```

**Explanation:** Handle notification of state changes.

**Parameters:**
- `observable`: `Visualizer.Observable` — The object that sent the notification
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.update_output`
- Raises: `Exception` (If not implemented by subclass)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.Observer.notify`

#### `O3DVisualizer.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L84-L127`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L84-L127) (44 LOC)

```python
def tick(self) -> None
```

**Explanation:** Updates the multiprocessed Open3D 3D visualization window for the currently active annotator. Lazily spawns `MultiprocessedViewer3D` on first tick, checks `update_output_flag_for_new_data()`, pushes the active annotator's `geometries` across shared memory via `self.viewer3d.update_cloud(geometries=geometries)` when updated, ticks the viewer process handle, and flags `indicate_termination_var = True` if the 3D window closes.

**Contract (Docstring):** Update the visualization display.

This method:

* Initializes viewer if needed
* Gets current annotator outputs
* Updates display if needed
* Handles viewer lifecycle

**Returns:** `None` — False if visualization should terminate, True otherwise

**Implementation Details:**
- Mutates state: `self.indicate_termination_var`, `self.update_output`, `self.viewer3d`
- Key calls: `self.viewer3d.tick`, `self.viewer3d.update_cloud`, `self.update_output_flag_for_new_data`, `self.get_visualized_annotator_outputs_for_pipeline`, `MultiprocessedViewer3D`, `self.window_title`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1360 (MultiprocessedViewer3DClient.run)`

#### `O3DVisualizer.window_title`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L129-L131`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L129-L131) (3 LOC)

```python
def window_title(self) -> str
```

**Explanation:** Get the window title for this visualizer.

**Returns:** `str` — Returns `self.identifier()`.

**Implementation Details:**
- Key calls: `self.identifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:97 (O3DVisualizer.tick)`

### Class `MemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L139-L143`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L139-L143) | **Bases:** `object` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

A base memory map for shared memory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `byte_size` | `int` | *(required)* | Size of the underlying data in bytes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L150-L389`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L150-L389) | **Bases:** `MemoryMap`, `Generic[T]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 6 prod, 0 test

A memory map for an object in shared memory.

#### `ObjectMemoryMap.get_memory_map`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L157-L174`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L157-L174) (18 LOC)

```python
@classmethod
def get_memory_map(cls, *, obj: Any) -> ArrayMemoryMap | ObjectMemoryMap
```

**Explanation:** Get the memory map for the given object.

This works for iterables that can be converted to numpy arrays, sets and objects that have a memory map
available in ObjectMemoryMapFactory. If the given object is not a set, numpy array or object for which a memory
map is available, the default behaviour will try to read it to a numpy array.

**Parameters:**
- `obj`: `Any` — The object to get the memory map for.

**Returns:** `ArrayMemoryMap | ObjectMemoryMap` — The object or array memory map.

**Implementation Details:**
- Key calls: `isinstance`, `ArrayMemoryMap.from_numpy_array`, `np.asarray`, `list`, `ObjectMemoryMapFactory.has_proxy`, `ObjectMemoryMapFactory.from_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:198 (ObjectMemoryMap.create_mapped_attributes_memory_maps)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:194 (ObjectMemoryMap.create_mapped_attributes_memory_maps)`

#### `ObjectMemoryMap.create_mapped_attributes_memory_maps`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L177-L202`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L177-L202) (26 LOC)

```python
@classmethod
def create_mapped_attributes_memory_maps(cls, *, obj: Any) -> tuple[dict[str, MemoryMap | list[MemoryMap] | None], int]
```

**Explanation:** Introspects an Open3D object `obj` across all `(attribute, type)` pairs declared in `cls.mapped_attributes` to build a metadata map and compute total shared-memory byte size. Handles `None` attributes, lists of sub-objects (recursively building a list of memory maps via `cls.get_memory_map`), and scalar/array/object attributes, returning `(attribute_dict, total_byte_size)`.

**Contract (Docstring):** Create memory maps for all mapped attributes using the values of an object.

**Parameters:**
- `obj`: `Any` — The object to create memory maps for.

**Returns:** `tuple[dict[str, MemoryMap | list[MemoryMap] | None], int]` — A map of attribute name to memory map and the total size of all memory maps.

**Implementation Details:**
- Key calls: `getattr`, `isinstance`, `cls.get_memory_map`, `sum`
- Raises: `AttributeError` (If a mapped attribute is not present in the given object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:461 (Geometry3DMemoryMap.from_geometry)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:854 (MaterialRecordMemoryMap.from_object)`

#### `ObjectMemoryMap._write_attribute`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L205-L238`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L205-L238) (34 LOC)

```python
@staticmethod
def _write_attribute(*, write_buf: memoryview, write_idx: int, attribute_map: ArrayMemoryMap | ObjectMemoryMap, geometry_attribute: Any) -> int
```

**Explanation:** Serializes a single geometry or material attribute into `write_buf` starting at `write_idx`. Recursively calls `attribute_map.write_object` for nested `ObjectMemoryMap` instances; for `ArrayMemoryMap` entries, creates a zero-copy NumPy view over `write_buf[write_idx : write_idx + byte_size]`, copies the data (converting `set` values to lists first), and returns the advanced byte offset.

**Contract (Docstring):** Write the given geometry attribute to the given buffer using the attribute memory map.

This works for object memory maps, sets and iterables that can be converted to numpy arrays.

**Parameters:**
- `write_buf`: `memoryview` — The buffer to write to.
- `write_idx`: `int` — The byte index to start writing at.
- `attribute_map`: `ArrayMemoryMap | ObjectMemoryMap` — The memory map of the attribute.
- `geometry_attribute`: `Any` — The attribute to write.

**Returns:** `int` — The byte index after writing.

**Implementation Details:**
- Key calls: `isinstance`, `attribute_map.write_object`, `np.ndarray`, `np.asarray`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:272 (ObjectMemoryMap.write_mapped_attributes)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:262 (ObjectMemoryMap.write_mapped_attributes)`

#### `ObjectMemoryMap.write_mapped_attributes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L240-L278`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L240-L278) (39 LOC)

```python
def write_mapped_attributes(self, *, input_obj: object, write_buf: memoryview, write_idx: int) -> int
```

**Explanation:** Sequentially writes every mapped attribute of `input_obj` into the shared-memory `write_buf` starting at `write_idx`. Skips `None`, empty lists, and zero-byte attributes, delegates list items and scalar/array/object fields to `_write_attribute`, and returns the updated cursor `write_idx`.

**Contract (Docstring):** Write the mapped attributes to a buffer using the data from the given object.

**Parameters:**
- `input_obj`: `object` — The object to write the data from to a buffer.
- `write_buf`: `memoryview` — The buffer to write to.
- `write_idx`: `int` — The byte index to start writing at.

**Returns:** `int` — The new byte index to start writing new data at.

**Implementation Details:**
- Key calls: `getattr`, `isinstance`, `len`, `enumerate`, `self._write_attribute`
- Raises: `AttributeError` (If a mapped attribute is not present in the given object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:544 (Geometry3DMemoryMap.write_geometry)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:535 (Geometry3DMemoryMap.write_geometry)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:892 (MaterialRecordMemoryMap.write_object)`

#### `ObjectMemoryMap._read_attribute`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L281-L311`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L281-L311) (31 LOC)

```python
@staticmethod
def _read_attribute(*, attribute_map: ArrayMemoryMap | ObjectMemoryMap, attribute_type: type, read_buf: memoryview, read_idx: int) -> tuple[Any, int]
```

**Explanation:** Deserializes one attribute from the shared-memory `read_buf` at `read_idx` according to `attribute_map` and `attribute_type`. Delegates nested `ObjectMemoryMap` values to `read_object`; for array maps, wraps the raw byte slice in a NumPy `ndarray` of `(shape, dtype)`, optionally converts it via `attribute_type(buf)` (e.g., `open3d.utility.Vector3dVector`), advances `read_idx`, and returns `(attribute_value, read_idx)`.

**Contract (Docstring):** Read the given attribute map from the read buffer starting from the byte index.

**Parameters:**
- `attribute_map`: `ArrayMemoryMap | ObjectMemoryMap` — The memory map of the attribute to read from the buffer.
- `attribute_type`: `type` — The type mapped out by the memory map.
- `read_buf`: `memoryview` — The buffer to read from.
- `read_idx`: `int` — The byte index to start reading at.

**Returns:** `tuple[Any, int]` — The data read from the buffer as an instance of `attribute_type` and the new read byte index.

**Implementation Details:**
- Key calls: `isinstance`, `attribute_map.read_object`, `np.ndarray`, `attribute_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:344 (ObjectMemoryMap.read_mapped_attributes_to_object)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:333 (ObjectMemoryMap.read_mapped_attributes_to_object)`

#### `ObjectMemoryMap.read_mapped_attributes_to_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L313-L351`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L313-L351) (39 LOC)

```python
def read_mapped_attributes_to_object(self, *, output_obj: object, read_buf: memoryview, read_idx: int) -> int
```

**Explanation:** Reconstructs all mapped attributes onto `output_obj` by reading sequentially from `read_buf` starting at `read_idx`. Sets `None` attributes directly, skips empty lists and zero-byte maps, reconstructs list and non-list attributes via `_read_attribute` and `setattr`, and returns the final byte offset.

**Contract (Docstring):** Read the mapped attributes from a buffer into the given object.

**Parameters:**
- `output_obj`: `object` — The object to read the data in.
- `read_buf`: `memoryview` — The buffer to read from.
- `read_idx`: `int` — The byte index to start reading at.

**Returns:** `int` — The new byte index to start reading new data at.

**Implementation Details:**
- Key calls: `getattr`, `setattr`, `isinstance`, `len`, `enumerate`, `self._read_attribute`, `attrs.append`
- Raises: `AttributeError` (If a mapped attribute is not present in the given object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:560 (Geometry3DMemoryMap.read_geometry)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:910 (MaterialRecordMemoryMap.read_object)`

#### `ObjectMemoryMap.from_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L354-L359`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L354-L359) (6 LOC)

```python
@classmethod
def from_object(cls, *, obj: T) -> ObjectMemoryMap[T]
```

**Explanation:** Create a new memory map for the given object.

**Parameters:**
- `obj`: `T` — The object to create the memory map from.

**Returns:** `ObjectMemoryMap[T]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `robokudo.vis.multiprocessed_o3d_visualizer.MaterialRecordMemoryMap.from_object`, `robokudo.vis.multiprocessed_o3d_visualizer.HalfEdgeMemoryMap.from_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1121 (ObjectMemoryMapFactory.from_object)`

#### `ObjectMemoryMap.write_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L361-L375`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L361-L375) (15 LOC)

```python
def write_object(self, *, write_buf: memoryview, write_idx: int, obj: T) -> int
```

**Explanation:** Write the given object to the shared memory using the memory map.

**Parameters:**
- `write_buf`: `memoryview` — The memoryview to write to.
- `write_idx`: `int` — The index to start writing at.
- `obj`: `T` — The object to write.

**Returns:** `int` — The new write index.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `robokudo.vis.multiprocessed_o3d_visualizer.MaterialRecordMemoryMap.write_object`, `robokudo.vis.multiprocessed_o3d_visualizer.HalfEdgeMemoryMap.write_object`
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:540 (Geometry3DMemoryMap.write_geometry)`

#### `ObjectMemoryMap.read_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L377-L389`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L377-L389) (13 LOC)

```python
def read_object(self, *, read_buf: memoryview, read_idx: int) -> tuple[T, int]
```

**Explanation:** Read an object from the shared memory using the memory map.

**Parameters:**
- `read_buf`: `memoryview` — The memoryview to read from.
- `read_idx`: `int` — The index to start reading at.

**Returns:** `tuple[T, int]` — The object and the new read index.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `robokudo.vis.multiprocessed_o3d_visualizer.MaterialRecordMemoryMap.read_object`, `robokudo.vis.multiprocessed_o3d_visualizer.HalfEdgeMemoryMap.read_object`
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:507 (Geometry3DMemoryMap.read_geometry_dict)`

### Class `ArrayMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L397-L413`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L397-L413) | **Bases:** `MemoryMap` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 50 prod, 0 test

A memory map for a numpy array in shared memory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shape` | `tuple` | *(required)* | Shape of the underlying array. |
| `dtype` | `str` | *(required)* | Datatype of the underlying data as a string. |

#### `ArrayMemoryMap.from_numpy_array`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L407-L413`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L407-L413) (7 LOC)

```python
@classmethod
def from_numpy_array(cls, *, array: npt.NDArray) -> Self
```

**Explanation:** Create a new memory map for the given numpy array.

**Parameters:**
- `array`: `npt.NDArray`

**Returns:** `Self` — Returns `cls(shape=array.shape, dtype=str(array.dtype), byte_size=array.size * array.dtype.itemsize)`.

**Implementation Details:**
- Key calls: `cls`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:174 (ObjectMemoryMap.get_memory_map)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:170 (ObjectMemoryMap.get_memory_map)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:168 (ObjectMemoryMap.get_memory_map)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:957 (HalfEdgeMemoryMap.from_object)`

### Class `Geometry3DMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L420-L563`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L420-L563) | **Bases:** `ObjectMemoryMap[G]`, `Generic[G]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 16 prod, 0 test

A memory map for a geometry in shared memory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Name of the underlying geometry. |
| `type` | `type` | *(required)* | Type of the underlying geometry. |
| `material` | `ObjectMemoryMap \| None` | `None` | Material property of the o3d geometry. |
| `group` | `str \| None` | `None` | Group property of the o3d geometry. |
| `time` | `float \| None` | `None` | Time property of the o3d geometry. |
| `is_visible` | `bool \| None` | `None` | IsVisible property of the o3d geometry. |

#### `Geometry3DMemoryMap.from_geometry`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L442-L478`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L442-L478) (37 LOC)

```python
@classmethod
def from_geometry(cls, *, name: str, geometry: o3d.geometry.Geometry3D, material: o3d.visualization.rendering.MaterialRecord | None=None, group: str | None=None, time: float | None=None, is_visible: bool | None=None) -> Self
```

**Explanation:** Factory classmethod that creates a complete shared-memory layout descriptor (`Geometry3DMemoryMap`) for an Open3D `Geometry3D` and its optional `MaterialRecord` and scene metadata (`name`, `group`, `time`, `is_visible`). Calls `create_mapped_attributes_memory_maps(obj=geometry)`, maps `material` via `ObjectMemoryMapFactory.from_object` if supplied, sums total `byte_size`, and instantiates the concrete memory-map subclass.

**Contract (Docstring):** Create a new memory memory map for the given geometry.

**Parameters:**
- `name`: `str` — The o3d name of the geometry.
- `geometry`: `o3d.geometry.Geometry3D` — The o3d geometry to create a memory map for.
- `material`: `o3d.visualization.rendering.MaterialRecord | None` = `None` — The o3d material property of the geometry.
- `group`: `str | None` = `None` — The o3d group property of the geometry.
- `time`: `float | None` = `None` — The o3d time property of the geometry.
- `is_visible`: `bool | None` = `None` — The o3d is_visible property of the geometry.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `type`, `ObjectMemoryMapFactory.from_object`, `cls.create_mapped_attributes_memory_maps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:487 (Geometry3DMemoryMap.from_geometry_dict)`

#### `Geometry3DMemoryMap.from_geometry_dict`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L481-L488`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L481-L488) (8 LOC)

```python
@classmethod
def from_geometry_dict(cls, *, geometry: dict[str, Any]) -> Geometry3DMemoryMap
```

**Explanation:** Create a new memory map from a geometry dictionary.

**Parameters:**
- `geometry`: `dict[str, Any]` — The geometry dictionary to create a memory map from.

**Returns:** `Geometry3DMemoryMap` — The memory map created from the geometry dictionary.

**Implementation Details:**
- Key calls: `cls.from_geometry`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Geometry3DMemoryMap.read_geometry_dict`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L490-L517`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L490-L517) (28 LOC)

```python
def read_geometry_dict(self, *, read_buf: memoryview, read_idx: int) -> tuple[dict, int]
```

**Explanation:** Reconstructs an Open3D `draw()`-compatible geometry dictionary from shared memory `read_buf` starting at `read_idx`. Calls `self.read_geometry(...)` for the core `Geometry3D` instance, populates `"name"` and `"geometry"`, optionally deserializes `self.material` via `self.material.read_object(...)`, attaches any non-`None` `group`, `time`, and `is_visible` metadata, and returns `(geometry_dict, read_idx)`.

**Contract (Docstring):** Create an open3d geometry dict from the memory map.

**Parameters:**
- `read_buf`: `memoryview` — The memory buffer to read from.
- `read_idx`: `int` — The byte index to start reading from.

**Returns:** `tuple[dict, int]` — The geometry dictionary and the byte index after reading.

**Implementation Details:**
- Key calls: `self.material.read_object`, `self.read_geometry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1279 (SharedMemoryManager.read_geometries)`

#### `Geometry3DMemoryMap.write_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L519-L548`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L519-L548) (30 LOC)

```python
def write_geometry(self, *, write_buf: memoryview, write_idx: int, geometry: o3d.geometry.Geometry3D | dict) -> int
```

**Explanation:** Serializes either a plain Open3D `Geometry3D` or a geometry metadata `dict` into the shared-memory `write_buf` starting at `write_idx`. When passed a `dict`, writes `geometry["geometry"]` through `write_mapped_attributes` and, if `self.material` is mapped, writes `geometry["material"]` via `self.material.write_object`; for plain geometry objects, writes their mapped attributes directly and returns the updated byte cursor.

**Contract (Docstring):** Write the given geometry to the shared memory using the memory map.

**Parameters:**
- `write_buf`: `memoryview` — The shared memory to write to.
- `write_idx`: `int` — The byte index to start writing at.
- `geometry`: `o3d.geometry.Geometry3D | dict` — The geometry to write.

**Returns:** `int` — The byte index after writing.

**Implementation Details:**
- Key calls: `isinstance`, `self.write_mapped_attributes`, `self.material.write_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1264 (SharedMemoryManager.write_geometry)`

#### `Geometry3DMemoryMap.read_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L550-L563`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L550-L563) (14 LOC)

```python
def read_geometry(self, *, read_buf: memoryview, read_idx: int) -> tuple[o3d.geometry.PointCloud, int]
```

**Explanation:** Read the geometry from the shared memory using the memory map.

**Parameters:**
- `read_buf`: `memoryview` — The shared memory to read from.
- `read_idx`: `int` — The byte index to start reading from.

**Returns:** `tuple[o3d.geometry.PointCloud, int]` — The geometry read from the shared memory and the byte index after reading.

**Implementation Details:**
- Key calls: `self.read_mapped_attributes_to_object`, `self.type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:499 (Geometry3DMemoryMap.read_geometry_dict)`

### Class `PointCloudMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L571-L593`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L571-L593) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.PointCloud]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D point cloud: its points, normals, colors and covariances.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `points` | `ArrayMemoryMap` | *(required)* | Memory map of the point clouds points. |
| `normals` | `ArrayMemoryMap` | *(required)* | Memory map of the point clouds point normals. |
| `colors` | `ArrayMemoryMap` | *(required)* | Memory map of the point clouds point colors. |
| `covariances` | `ArrayMemoryMap` | *(required)* | Memory map of the point clouds point covariances. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LineSetMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L597-L615`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L597-L615) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.LineSet]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D line set: its points, lines and colors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `colors` | `ArrayMemoryMap` | *(required)* | Memory map of the line set colors. |
| `lines` | `ArrayMemoryMap` | *(required)* | Memory map of the line set lines. |
| `points` | `ArrayMemoryMap` | *(required)* | Memory map of the line set points. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeshBaseMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L623-L641`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L623-L641) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.MeshBase]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares the vertices, vertex normals and vertex colors of an Open3D mesh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vertices` | `ArrayMemoryMap` | *(required)* | Memory map of the mesh vertices. |
| `vertex_normals` | `ArrayMemoryMap` | *(required)* | Memory map of the vertex normals. |
| `vertex_colors` | `ArrayMemoryMap` | *(required)* | Memory map of the vertex colors. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TriangleMeshMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L649-L693`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L649-L693) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.TriangleMesh]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D triangle mesh: its vertices and triangles with their normals,
colors,
texture coordinates and material ids.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vertices` | `ArrayMemoryMap` | *(required)* | Memory map of the mesh vertices. |
| `vertex_normals` | `ArrayMemoryMap` | *(required)* | Memory map of the vertex normals. |
| `vertex_colors` | `ArrayMemoryMap` | *(required)* | Memory map of the vertex colors. |
| `triangles` | `ArrayMemoryMap` | *(required)* | Memory map of the mesh triangles. |
| `triangle_normals` | `ArrayMemoryMap` | *(required)* | Memory map of the mesh triangle normals. |
| `triangle_uvs` | `ArrayMemoryMap` | *(required)* | Memory map of the mesh triangle uvs. |
| `triangle_material_ids` | `ArrayMemoryMap` | *(required)* | Memory map of the mesh triangle material ids. |
| `textures` | `list[ArrayMemoryMap]` | *(required)* | Memory map of the mesh textures. |
| `adjacency_list` | `list[ArrayMemoryMap]` | *(required)* | Memory map of the mesh adjacency list. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OrientedBoundingBoxMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L701-L725`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L701-L725) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.OrientedBoundingBox]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D oriented bounding box: its center, extent, rotation and color.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `center` | `ArrayMemoryMap` | *(required)* | Memory map of the oriented bounding box center. |
| `color` | `ArrayMemoryMap` | *(required)* | Memory map of the oriented bounding box color. |
| `extent` | `ArrayMemoryMap` | *(required)* | Memory map of the oriented bounding box extent. |
| `R` | `ArrayMemoryMap` | *(required)* | Memory map of the oriented bounding box extent. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AxisAlignedBoundingBoxMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L733-L753`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L733-L753) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.AxisAlignedBoundingBox]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D axis-aligned bounding box: its bounds and color.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `ArrayMemoryMap` | *(required)* | Memory map of the axis aligned bounding box color. |
| `max_bound` | `ArrayMemoryMap` | *(required)* | Memory map of the axis aligned bounding box maximum bound. |
| `min_bound` | `ArrayMemoryMap` | *(required)* | Memory map of the axis aligned bounding box maximum bound. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TetraMeshMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L757-L781`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L757-L781) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.TetraMesh]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D tetrahedral mesh: its vertices with their normals and colors, and
its
tetrahedra.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tetras` | `ArrayMemoryMap` | *(required)* | Memory map of the tetra mesh tetras. |
| `vertex_colors` | `ArrayMemoryMap` | *(required)* | Memory map of the tetra mesh vertex colors. |
| `vertex_normals` | `ArrayMemoryMap` | *(required)* | Memory map of the tetra mesh vertex normals. |
| `vertices` | `ArrayMemoryMap` | *(required)* | Memory map of the tetra mesh vertices. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MaterialRecordMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L785-L934`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L785-L934) | **Bases:** `ObjectMemoryMap[o3d.visualization.rendering.MaterialRecord]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares the rendering settings of an Open3D material record: colors and images as
memory maps, scalar settings as plain values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `absorption_color` | `ArrayMemoryMap` | *(required)* |  |
| `absorption_distance` | `float` | *(required)* |  |
| `albedo_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `anisotropy_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `ao_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `ao_rough_metal_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `aspect_ratio` | `float` | *(required)* |  |
| `base_anisotropy` | `float` | *(required)* |  |
| `base_clearcoat` | `float` | *(required)* |  |
| `base_clearcoat_roughness` | `float` | *(required)* |  |
| `base_color` | `ArrayMemoryMap` | *(required)* |  |
| `base_metallic` | `float` | *(required)* |  |
| `base_reflectance` | `float` | *(required)* |  |
| `base_roughness` | `float` | *(required)* |  |
| `clearcoat_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `clearcoat_roughness_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `emissive_color` | `ArrayMemoryMap` | *(required)* |  |
| `ground_plane_axis` | `float` | *(required)* |  |
| `has_alpha` | `bool` | *(required)* |  |
| `metallic_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `normal_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `point_size` | `float` | *(required)* |  |
| `reflectance_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `roughness_img` | `ArrayMemoryMap \| None` | *(required)* |  |
| `sRGB_color` | `bool` | *(required)* |  |
| `scalar_max` | `float` | *(required)* |  |
| `scalar_min` | `float` | *(required)* |  |
| `shader` | `str` | *(required)* |  |
| `thickness` | `float` | *(required)* |  |
| `transmission` | `float` | *(required)* |  |

#### `MaterialRecordMemoryMap.from_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L849-L875`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L849-L875) (27 LOC)

```python
@override
@classmethod
def from_object(cls, *, obj: o3d.visualization.rendering.MaterialRecord) -> Self
```

**Explanation:** Factory classmethod creating a shared-memory descriptor for an Open3D `MaterialRecord`. Maps array/texture attributes via `create_mapped_attributes_memory_maps(obj=obj)` and snapshots all scalar shader/PBR properties (`absorption_distance`, `aspect_ratio`, `base_anisotropy`, `base_clearcoat`, `base_metallic`, `base_roughness`, `point_size`, `sRGB_color`, `shader`, `thickness`, `transmission`, etc.) directly onto the lightweight picklable map object.

**Contract (Docstring):** Create the memory map of a material record; see
`ObjectMemoryMap.from_object`.

**Parameters:**
- `obj`: `o3d.visualization.rendering.MaterialRecord` — The object to create the memory map from.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `cls.create_mapped_attributes_memory_maps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.multiprocessed_o3d_visualizer.ObjectMemoryMap.from_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1121 (ObjectMemoryMapFactory.from_object)`

#### `MaterialRecordMemoryMap.write_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L878-L894`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L878-L894) (17 LOC)

```python
@override
def write_object(self, *, write_buf: memoryview, write_idx: int, obj: o3d.visualization.rendering.MaterialRecord) -> int
```

**Explanation:** Write the given geometry to the shared memory using the memory map.

**Parameters:**
- `write_buf`: `memoryview` — The memory buffer to write to.
- `write_idx`: `int` — The byte index to start writing at.
- `obj`: `o3d.visualization.rendering.MaterialRecord` — The geometry to write.

**Returns:** `int` — The byte index after writing.

**Implementation Details:**
- Key calls: `self.write_mapped_attributes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.multiprocessed_o3d_visualizer.ObjectMemoryMap.write_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:223 (ObjectMemoryMap._write_attribute)`

#### `MaterialRecordMemoryMap.read_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L897-L934`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L897-L934) (38 LOC)

```python
@override
def read_object(self, *, read_buf: memoryview, read_idx: int) -> tuple[o3d.visualization.rendering.MaterialRecord, int]
```

**Explanation:** Reconstructs an Open3D `MaterialRecord` inside the child visualizer process from shared memory `read_buf` at `read_idx`. Instantiates a blank `MaterialRecord()`, restores its array/texture attributes via `read_mapped_attributes_to_object`, copies all 17 scalar PBR/shader properties back onto the material via `setattr`, and returns `(material_record, read_idx)`.

**Contract (Docstring):** Read the geometry from the shared memory using the memory map.

**Parameters:**
- `read_buf`: `memoryview` — The memory buffer to read from.
- `read_idx`: `int` — The byte index to start reading from.

**Returns:** `tuple[o3d.visualization.rendering.MaterialRecord, int]` — The geometry read from the shared memory and the byte index after reading.

**Implementation Details:**
- Key calls: `setattr`, `getattr`, `self.read_mapped_attributes_to_object`, `o3d.visualization.rendering.MaterialRecord`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.multiprocessed_o3d_visualizer.ObjectMemoryMap.read_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:297 (ObjectMemoryMap._read_attribute)`

### Class `HalfEdgeMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L938-L1019`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L938-L1019) | **Bases:** `ObjectMemoryMap[o3d.geometry.HalfEdge]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Shares one half edge of an Open3D half-edge mesh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `ArrayMemoryMap` | *(required)* | Memory map containing next, triangle_index, twin and vertex_indices. |

#### `HalfEdgeMemoryMap.from_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L948-L964`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L948-L964) (17 LOC)

```python
@override
@classmethod
def from_object(cls, *, obj: o3d.geometry.HalfEdge) -> Self
```

**Explanation:** Create a HalfEdgeMemoryMap from a HalfEdge object.

**Parameters:**
- `obj`: `o3d.geometry.HalfEdge` — The HalfEdge object to create a HalfEdgeMemoryMap from.

**Returns:** `Self` — The HalfEdgeMemoryMap created from the HalfEdge object.

**Implementation Details:**
- Key calls: `cls`, `ArrayMemoryMap.from_numpy_array`, `np.array`, `data_list.extend`, `obj.vertex_indices.tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.multiprocessed_o3d_visualizer.ObjectMemoryMap.from_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1121 (ObjectMemoryMapFactory.from_object)`

#### `HalfEdgeMemoryMap.write_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L967-L992`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L967-L992) (26 LOC)

```python
@override
def write_object(self, *, write_buf: memoryview, write_idx: int, obj: o3d.geometry.HalfEdge) -> int
```

**Explanation:** Packs an Open3D `HalfEdge` mesh topology record (`next`, `triangle_index`, `twin`, plus `vertex_indices`) into a fixed-layout `int32` NumPy view inside `write_buf[write_idx : write_idx + self.data.byte_size]`. Advances and returns `write_idx + self.byte_size`.

**Contract (Docstring):** Write the given HalfEdge object to the given buffer using the memory map.

**Parameters:**
- `write_buf`: `memoryview` — The buffer to write to.
- `write_idx`: `int` — The byte index to start writing at.
- `obj`: `o3d.geometry.HalfEdge` — The HalfEdge object to write.

**Returns:** `int` — The byte index after writing.

**Implementation Details:**
- Key calls: `np.array`, `data_list.extend`, `obj.vertex_indices.tolist`, `np.ndarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.multiprocessed_o3d_visualizer.ObjectMemoryMap.write_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:223 (ObjectMemoryMap._write_attribute)`

#### `HalfEdgeMemoryMap.read_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L995-L1019`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L995-L1019) (25 LOC)

```python
@override
def read_object(self, *, read_buf: memoryview, read_idx: int) -> tuple[o3d.geometry.HalfEdge, int]
```

**Explanation:** Unpacks a serialized `HalfEdge` from `read_buf` at `read_idx` by viewing the byte range as an `int32` NumPy array matching `self.data.shape`. Populates `next`, `triangle_index`, `twin`, and `vertex_indices` on a new `open3d.geometry.HalfEdge()` instance and returns `(half_edge, read_idx + self.byte_size)`.

**Contract (Docstring):** Read the given buffer from the given byte index as a HalfEdge object using the memory map.

**Parameters:**
- `read_buf`: `memoryview` — The buffer to read from.
- `read_idx`: `int` — The byte index to start reading from.

**Returns:** `tuple[o3d.geometry.HalfEdge, int]` — The HalfEdge object read from the buffer and the byte index after reading.

**Implementation Details:**
- Key calls: `buf[3:].tolist`, `o3d.geometry.HalfEdge`, `np.ndarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.multiprocessed_o3d_visualizer.ObjectMemoryMap.read_object`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:297 (ObjectMemoryMap._read_attribute)`

### Class `HalfEdgeTriangleMeshMemoryMap`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1023-L1059`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1023-L1059) | **Bases:** `Geometry3DMemoryMap[o3d.geometry.HalfEdgeTriangleMesh]` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Shares an Open3D half-edge triangle mesh: its vertices, triangles and half edges.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `half_edges` | `list[HalfEdgeMemoryMap]` | *(required)* | Memory map of the half edge mesh half edges. |
| `ordered_half_edge_from_vertex` | `list[ArrayMemoryMap]` | *(required)* | Memory map of the half edge mesh ordered half edge from vertex. |
| `triangle_normals` | `ArrayMemoryMap` | *(required)* | Memory map of the half edge mesh triangle normals. |
| `triangles` | `ArrayMemoryMap` | *(required)* | Memory map of the half edge mesh triangles. |
| `vertex_colors` | `ArrayMemoryMap` | *(required)* | Memory map of the half edge mesh vertex colors. |
| `vertex_normals` | `ArrayMemoryMap` | *(required)* | Memory map of the half edge mesh vertex normals. |
| `vertices` | `ArrayMemoryMap` | *(required)* | Memory map of the half edge mesh vertices. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectMemoryMapFactory`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1096-L1121`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1096-L1121) | **Class references:** 3 prod, 0 test

A factory class for creating geometry memory maps from open3d geometry objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `proxies` | `dict[type, type[ObjectMemoryMap]]` | `{o3d.geometry.HalfEdge: HalfEdgeMemoryMap, o3d.visualization.rendering.MaterialRecord: MaterialRecordMemoryMap}` | Map of open3d geometry types to their corresponding memory map types. |

#### `ObjectMemoryMapFactory.has_proxy`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1106-L1112`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1106-L1112) (7 LOC)

```python
@classmethod
def has_proxy(cls, *, obj: Any) -> bool
```

**Explanation:** Check whether the factory has a proxy for the given object class.

**Parameters:**
- `obj`: `Any` — The object to check.

**Returns:** `bool` — True if there is a proxy available for the given object class, False otherwise.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:171 (ObjectMemoryMap.get_memory_map)`

#### `ObjectMemoryMapFactory.from_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1115-L1121`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1115-L1121) (7 LOC)

```python
@classmethod
def from_object(cls, *, obj: Any) -> ObjectMemoryMap
```

**Explanation:** Create a geometry proxy from a Geometry3D object.

**Parameters:**
- `obj`: `Any` — The object to create a proxy for.

**Returns:** `ObjectMemoryMap` — Returns `cls.proxies[type(obj)].from_object(obj=obj)`.

**Implementation Details:**
- Key calls: `cls.proxies[type(obj)].from_object`, `type`
- Raises: `KeyError` (If the factory has no proxy for the geometry type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:172 (ObjectMemoryMap.get_memory_map)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:464 (Geometry3DMemoryMap.from_geometry)`

### Class `Geometry3DMemoryMapFactory`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1124-L1168`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1124-L1168) | **Class references:** 1 prod, 10 test

A factory class for creating geometry memory maps from open3d geometry3d objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `proxies` | `dict[type, type[Geometry3DMemoryMap]]` | `{o3d.geometry.PointCloud: PointCloudMemoryMap, o3d.geometry.MeshBase: MeshBaseMemoryMap, o3d.geometry.TetraMesh: TetraMeshMemoryMap, o3d.geometry.TriangleMesh: TriangleMeshMemoryMap, o3d.geometry.HalfEdgeTriangleMesh: HalfEdgeTriangleMeshMemoryMap, o3d.geometry.OrientedBoundingBox: OrientedBoundingBoxMemoryMap, o3d.geometry.AxisAlignedBoundingBox: AxisAlignedBoundingBoxMemoryMap, o3d.geometry.LineSet: LineSetMemoryMap}` | Map of open3d geometry types to their corresponding memory map types. |

#### `Geometry3DMemoryMapFactory.has_proxy`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1140-L1146`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1140-L1146) (7 LOC)

```python
@classmethod
def has_proxy(cls, *, obj: Any) -> bool
```

**Explanation:** Check whether the factory has a proxy for the given object class.

**Parameters:**
- `obj`: `Any` — The object to check.

**Returns:** `bool` — True if there is a proxy available for the given object class, False otherwise.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Geometry3DMemoryMapFactory.from_geometry`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1149-L1158`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1149-L1158) (10 LOC)

```python
@classmethod
def from_geometry(cls, *, name: str, geometry: o3d.geometry.Geometry3D) -> Geometry3DMemoryMap
```

**Explanation:** Create a geometry proxy from a Geometry3D object.

**Parameters:**
- `name`: `str` — The name of the geometry used to add the geometry to the O3DVisualizer.
- `geometry`: `o3d.geometry.Geometry3D` — The geometry object to create a proxy for.

**Returns:** `Geometry3DMemoryMap` — Returns `cls.proxies[type(geometry)].from_geometry(name=name, geometry=geometry)`.

**Implementation Details:**
- Key calls: `cls.proxies[type(geometry)].from_geometry`, `type`
- Raises: `KeyError` (If the factory has no proxy for the geometry type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1168 (Geometry3DMemoryMapFactory.from_geometry_dict)`
- Test references: `test/robokudo_test/test_vis_geometry_maps.py:161 (TestVisGeometryMaps.test_point_cloud_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:203 (TestVisGeometryMaps.test_mesh_base_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:241 (TestVisGeometryMaps.test_triangle_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:278 (TestVisGeometryMaps.test_tetra_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:328 (TestVisGeometryMaps.test_half_edge_mesh_maps)` (+3 more)

#### `Geometry3DMemoryMapFactory.from_geometry_dict`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1161-L1168`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1161-L1168) (8 LOC)

```python
@classmethod
def from_geometry_dict(cls, *, geometry: dict) -> Geometry3DMemoryMap
```

**Explanation:** Create a geometry proxy from a Geometry3D object.

**Parameters:**
- `geometry`: `dict` — The geometry dictionary to create a proxy for.

**Returns:** `Geometry3DMemoryMap` — The geometry proxy created from the geometry dictionary.

**Implementation Details:**
- Key calls: `cls.proxies[type(geometry['geometry'])].from_geometry`, `type`
- Raises: `KeyError` (If the factory has no proxy for the geometry type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1563 (MultiprocessedViewer3D.update_cloud.add)`
- Test references: `test/robokudo_test/test_vis_geometry_maps.py:557 (TestVisGeometryMaps.test_maps_from_geometry_dict)`

### Class `MemoryMapTransport`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1172-L1179`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1172-L1179) | **Bases:** `object` | **Decorators:** `@dataclass(slots=True, frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

A message containing geometry data for visualization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shm_name` | `str` | *(required)* | The shared memory to read from. |
| `memory_maps` | `list[Geometry3DMemoryMap]` | `field(default_factory=list)` | The memory mappings for the geometries. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SharedMemoryManager`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1183-L1298`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1183-L1298) | **Bases:** `object` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 6 prod, 10 test

A manager for geometries in shared memory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_shm` | `shared_memory.SharedMemory` | *(required)* | The shared memory managed by the instance. |
| `memory_maps` | `list[Geometry3DMemoryMap]` | `field(default_factory=list)` | A list of all memory maps managed by this object. |
| `memory_maps_size` | `int` | `0` | The total size of all memory maps managed by this object. |
| `write_cursor` | `int` | `0` | The current end byte index of the shared memory (sum of all memory map sizes). |

#### `SharedMemoryManager.create_shared_memory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1199-L1205`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1199-L1205) (7 LOC)

```python
@classmethod
def create_shared_memory(cls, *, size: int) -> Self
```

**Explanation:** Create a SharedMemoryManager with a newly created shared memory of the given size.

**Parameters:**
- `size`: `int` — The size of the shared memory to create.

**Returns:** `Self` — A SharedMemoryManager instance with the newly created shared memory.

**Implementation Details:**
- Key calls: `cls`, `shared_memory.SharedMemory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1452 (MultiprocessedViewer3D.__init__)`
- Test references: `test/robokudo_test/test_vis_geometry_maps.py:146 (TestVisGeometryMaps.test_point_cloud_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:195 (TestVisGeometryMaps.test_mesh_base_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:233 (TestVisGeometryMaps.test_triangle_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:270 (TestVisGeometryMaps.test_tetra_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:308 (TestVisGeometryMaps.test_half_edge_mesh_maps)` (+4 more)

#### `SharedMemoryManager.attach_to_shared_memory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1208-L1214`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1208-L1214) (7 LOC)

```python
@classmethod
def attach_to_shared_memory(cls, *, name: str) -> Self
```

**Explanation:** Create a SharedMemoryManager for an existing shared memory with the given name.

**Parameters:**
- `name`: `str` — The name of the shared memory to use.

**Returns:** `Self` — A SharedMemoryManager instance for the existing shared memory.

**Implementation Details:**
- Key calls: `cls`, `shared_memory.SharedMemory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1337 (MultiprocessedViewer3DClient.get_shm_manager)`

#### `SharedMemoryManager.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1217-L1219`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1217-L1219) (3 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** The name of the shared memory managed by the instance.

**Returns:** `str` — Returns `self._shm.name`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1585 (MultiprocessedViewer3D.update_cloud)`

#### `SharedMemoryManager.append`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1221-L1232`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1221-L1232) (12 LOC)

```python
def append(self, *, memory_map: Geometry3DMemoryMap) -> None
```

**Explanation:** Add a memory map to the shared memory manager.

**Parameters:**
- `memory_map`: `Geometry3DMemoryMap` — MemoryMap to add to the shared memory manager.

**Returns:** `None` — The byte index to start writing to for the appended memory map

**Implementation Details:**
- Mutates state: `self.memory_maps_size`
- Key calls: `RuntimeError`, `self.memory_maps.append`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1263 (SharedMemoryManager.write_geometry)`

#### `SharedMemoryManager.extend`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1234-L1246`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1234-L1246) (13 LOC)

```python
def extend(self, *, memory_maps: list[Geometry3DMemoryMap]) -> None
```

**Explanation:** Add a list of memory maps to the shared memory manager.

**Parameters:**
- `memory_maps`: `list[Geometry3DMemoryMap]`

**Returns:** `None` — The byte indices to start writing to for each of the appended memory maps

**Implementation Details:**
- Mutates state: `self.memory_maps_size`
- Key calls: `RuntimeError`, `self.memory_maps.extend`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SharedMemoryManager.write_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1248-L1267`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1248-L1267) (20 LOC)

```python
def write_geometry(self, *, geometry_dict: dict | o3d.geometry.Geometry3D, memory_map: Geometry3DMemoryMap) -> None
```

**Explanation:** Write a geometry to the shared memory using the given memory map.

**Parameters:**
- `geometry_dict`: `dict | o3d.geometry.Geometry3D` — The geometry dictionary to write to the shared memory.
- `memory_map`: `Geometry3DMemoryMap` — The memory map to use for writing the geometry.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.write_cursor`
- Key calls: `memory_map.write_geometry`, `self.append`, `RuntimeError`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1570 (MultiprocessedViewer3D.update_cloud.add)`
- Test references: `test/robokudo_test/test_vis_geometry_maps.py:164 (TestVisGeometryMaps.test_point_cloud_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:206 (TestVisGeometryMaps.test_mesh_base_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:244 (TestVisGeometryMaps.test_triangle_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:281 (TestVisGeometryMaps.test_tetra_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:331 (TestVisGeometryMaps.test_half_edge_mesh_maps)` (+4 more)

#### `SharedMemoryManager.read_geometries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1269-L1283`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1269-L1283) (15 LOC)

```python
def read_geometries(self) -> Iterator[dict]
```

**Explanation:** Read all memory maps from the shared memory manager.

**Returns:** `Iterator[dict]` — An iterator over the geometries read from the shared memory.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `memory_map.read_geometry_dict`, `RuntimeError`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1417 (MultiprocessedViewer3DClient.listen)`
- Test references: `test/robokudo_test/test_vis_geometry_maps.py:168 (TestVisGeometryMaps.test_point_cloud_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:212 (TestVisGeometryMaps.test_mesh_base_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:250 (TestVisGeometryMaps.test_triangle_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:287 (TestVisGeometryMaps.test_tetra_mesh_maps)`, `test/robokudo_test/test_vis_geometry_maps.py:337 (TestVisGeometryMaps.test_half_edge_mesh_maps)` (+4 more)

#### `SharedMemoryManager.reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1285-L1289`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1285-L1289) (5 LOC)

```python
def reset(self) -> None
```

**Explanation:** Reset the shared memory manager to its initial state.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.memory_maps_size`, `self.write_cursor`
- Key calls: `self.memory_maps.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1574 (MultiprocessedViewer3D.update_cloud)`

#### `SharedMemoryManager.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1291-L1293`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1291-L1293) (3 LOC)

```python
def close(self) -> None
```

**Explanation:** Close the underlying shared memory.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._shm.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1298 (SharedMemoryManager.unlink_and_close)`

#### `SharedMemoryManager.unlink_and_close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1295-L1298`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1295-L1298) (4 LOC)

```python
def unlink_and_close(self) -> None
```

**Explanation:** Unlink and close the underlying shared memory.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.close`, `self._shm.unlink`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1602 (MultiprocessedViewer3D.close)`

### Class `MultiprocessedViewer3DClient`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1301-L1426`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1301-L1426) | **Bases:** `object` | **Class references:** 1 prod, 0 test

A client for the MultiprocessedViewer3D server.

#### `MultiprocessedViewer3DClient.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1304-L1327`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1304-L1327) (24 LOC)

```python
def __init__(self, title: str, cmd_conn: Connection, tick_return: mp.Event) -> None
```

**Explanation:** Initializes the child-process Open3D visualization worker (`MultiprocessedViewer3DClient`). Creates the local `Viewer3D(title)` GUI window, stores the IPC pipe `cmd_conn` and shutdown `mp.Event` `tick_return`, initializes shared-memory manager cache (`name_to_shm_manager`) and thread-safe `geometries` state guarded by `geometries_lock`, and constructs the daemon `receiver_thread` targeting `self.listen`.

**Parameters:**
- `title`: `str`
- `cmd_conn`: `Connection`
- `tick_return`: `mp.Event`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cmd_conn`, `self.geometries`, `self.geometries_lock`, `self.name_to_shm_manager`, `self.receiver_thread`, `self.tick_return`, `self.viewer3d`, `self.visualized_geometries`
- Key calls: `Thread`, `Lock`, `Viewer3D`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiprocessedViewer3DClient.get_shm_manager`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1329-L1339`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1329-L1339) (11 LOC)

```python
def get_shm_manager(self, *, shm_name: str) -> SharedMemoryManager
```

**Explanation:** Get the current shared memory manager.

**Parameters:**
- `shm_name`: `str` — The name of the shared memory to get the manager for.

**Returns:** `SharedMemoryManager` — The shared memory manager for the given shared memory name.

**Implementation Details:**
- Key calls: `SharedMemoryManager.attach_to_shared_memory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1410 (MultiprocessedViewer3DClient.listen)`

#### `MultiprocessedViewer3DClient.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1341-L1372`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1341-L1372) (32 LOC)

```python
def run(self) -> None
```

**Explanation:** Runs the 60 Hz Open3D GUI event loop inside the dedicated visualizer child process. Starts `self.receiver_thread`, adds a 1 cm `"dummy"` coordinate frame that is removed and re-added every frame to force Open3D GUI redraws, calls `self.viewer3d.tick()` until the window closes (`tick_return` becomes `False`) or `KeyboardInterrupt` occurs, sets `self.tick_return`, and guarantees resource cleanup via `self.close()` in `finally`.

**Contract (Docstring):** Run the visualization client.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.tick_return.is_set`, `time.monotonic`, `self.viewer3d.main_vis.remove_geometry`, `self.viewer3d.main_vis.add_geometry`, `self.viewer3d.tick`, `logger.debug`, `self.tick_return.set`, `time.sleep`, `self.close`, `o3d.geometry.TriangleMesh.create_coordinate_frame` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1494 (MultiprocessedViewer3D.run_visualizer)`

#### `MultiprocessedViewer3DClient.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1374-L1382`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1374-L1382) (9 LOC)

```python
def close(self) -> None
```

**Explanation:** Close the visualization client and clean up resources.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`, `self.name_to_shm_manager.values`, `manager.close`, `self.receiver_thread.is_alive`, `self.receiver_thread.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1372 (MultiprocessedViewer3DClient.run)`

#### `MultiprocessedViewer3DClient.update_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1384-L1389`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1384-L1389) (6 LOC)

```python
def update_geometry(self) -> None
```

**Explanation:** Update the geometry in the viewer.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`, `time.perf_counter`, `self.viewer3d.update_cloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1421 (MultiprocessedViewer3DClient.listen)`

#### `MultiprocessedViewer3DClient.listen`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1391-L1426`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1391-L1426) (36 LOC)

```python
def listen(self) -> None
```

**Explanation:** Daemon receiver loop running inside the visualizer child process that blocks on `self.cmd_conn.recv()` for `MemoryMapTransport` IPC messages (setting `tick_return` on `EOFError` if the parent closes the pipe). Attaches or reuses the named shared-memory buffer via `get_shm_manager`, populates it with `cmd.memory_maps`, reconstructs Open3D geometries under `geometries_lock`, and schedules `self.update_geometry` on Open3D's GUI main thread via `Application.instance.post_to_main_thread`.

**Contract (Docstring):** Listen for commands from the main process and handle them accordingly.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.geometries`
- Key calls: `self.tick_return.is_set`, `self.cmd_conn.recv`, `logger.error`, `self.tick_return.set`, `isinstance`, `logger.debug`, `time.perf_counter`, `self.get_shm_manager`, `shm_manager.reset`, `shm_manager.extend` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1326 (MultiprocessedViewer3DClient.__init__)`

### Class `MultiprocessedViewer3D`

**Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1429-L1605`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1429-L1605) | **Bases:** `object` | **Class references:** 2 prod, 0 test

A wrapper class for the Viewer3D class to run it in a separate process.

#### `MultiprocessedViewer3D.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1432-L1481`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1432-L1481) (50 LOC)

```python
def __init__(self, title: str, shm_size: int=5000000000) -> None
```

**Explanation:** Parent-process façade that spawns the isolated Open3D visualizer process to avoid OpenGL/Qt conflicts and main-thread blocking. Allocates a double-buffered pair (`buffer_count = 2`) of shared-memory segments (`shm_size = 5_000_000_000` bytes by default) via `SharedMemoryManager.create_shared_memory`, opens a duplex `mp.Pipe()`, launches daemon process `robokudo_visualizer` targeting `self.run_visualizer`, and registers `self.close` with `atexit`.

**Contract (Docstring):** Initialize the 3D viewer.

**Parameters:**
- `title`: `str` — Window title for the viewer
- `shm_size`: `int` = `5000000000` — Size of the shared memory to use for communication

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.buffer_count`, `self.buffer_read_cursor`, `self.buffer_write_cursor`, `self.child_cmd_conn`, `self.memory_manager`, `self.parent_cmd_conn`, `self.tick_return`, `self.visualizer_process`
- Key calls: `logger.debug`, `atexit.register`, `self.visualizer_process.start`, `mp.Process`, `mp.Pipe`, `SharedMemoryManager.create_shared_memory`, `range`, `mp.Event`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiprocessedViewer3D.run_visualizer`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1484-L1494`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1484-L1494) (11 LOC)

```python
@staticmethod
def run_visualizer(*, title: str, cmd_conn: Connection, tick_return: mp.Event) -> None
```

**Explanation:** Run the viewer3d instance in a separate process.

**Parameters:**
- `title`: `str` — Window title for the viewer.
- `cmd_conn`: `Connection` — Connection for sending and receiving commands from the main process.
- `tick_return`: `mp.Event` — Event indicating that the o3d visualizer shut down to the main process.

**Returns:** `None`

**Implementation Details:**
- Key calls: `client.run`, `MultiprocessedViewer3DClient`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1466 (MultiprocessedViewer3D.__init__)`

#### `MultiprocessedViewer3D._read_manager`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1497-L1499`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1497-L1499) (3 LOC)

```python
@property
def _read_manager(self) -> SharedMemoryManager
```

**Explanation:** The manager for the shared memory that is currently readable.

**Returns:** `SharedMemoryManager` — Returns `self.memory_manager[self.buffer_read_cursor]`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiprocessedViewer3D._write_manager`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1502-L1504`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1502-L1504) (3 LOC)

```python
@property
def _write_manager(self) -> SharedMemoryManager
```

**Explanation:** The manager for the shared memory that is currently writeable.

**Returns:** `SharedMemoryManager` — Returns `self.memory_manager[self.buffer_write_cursor]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1541 (MultiprocessedViewer3D.update_cloud)`

#### `MultiprocessedViewer3D._swap_buffers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1506-L1513`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1506-L1513) (8 LOC)

```python
def _swap_buffers(self) -> tuple[int, int]
```

**Explanation:** Rotate the read and write buffers.

**Returns:** `tuple[int, int]` — The indices of the new buffers in format (read_buffer, write_buffer)

**Implementation Details:**
- Mutates state: `self.buffer_read_cursor`, `self.buffer_write_cursor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1592 (MultiprocessedViewer3D.update_cloud)`

#### `MultiprocessedViewer3D.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1515-L1520`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1515-L1520) (6 LOC)

```python
def tick(self) -> bool
```

**Explanation:** Dummy tick method indicating whether the visualizer has shut down.

**Returns:** `bool` — True if the visualizer has shut down, False otherwise.

**Implementation Details:**
- Key calls: `self.tick_return.is_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:123 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1360 (MultiprocessedViewer3DClient.run)`

#### `MultiprocessedViewer3D.update_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1522-L1592`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1522-L1592) (71 LOC)

```python
def update_cloud(self, *, geometries: o3d.geometry.Geometry | dict | list | None) -> None
```

**Explanation:** Serializes an annotator's 3D `geometries` (single geometry, dict, or list) into the currently active shared-memory write buffer and notifies the child visualizer process. Resets `_write_manager`, writes each geometry via the nested `add` helper, sends a `MemoryMapTransport(shm_name, memory_maps)` descriptor over `parent_cmd_conn` if the child process is still alive, and swaps read/write buffer cursors via `self._swap_buffers()`.

**Contract (Docstring):** Update the displayed geometries.

This method updates the Open3D visualizer based on the outputs of the annotators.
For the first update, it also sets up the camera and coordinate frame.

> **Note:**
    The dict format follows Open3D's draw() convention. See:
    https://github.com/isl-org/Open3D/blob/master/examples/python/visualization/draw.py

**Parameters:**
- `geometries`: `o3d.geometry.Geometry | dict | list | None` — Geometries to display. Can be:

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._swap_buffers`, `self.visualizer_process.is_alive`, `self.tick_return.is_set`, `self.parent_cmd_conn.send`, `MemoryMapTransport`, `isinstance`, `add`, `write_manager.reset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:120 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1388 (MultiprocessedViewer3DClient.update_geometry)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:104 (O3DVisualizer.tick)`

##### `MultiprocessedViewer3D.update_cloud.<locals>.add`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1545-L1572`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1545-L1572) (28 LOC)

```python
def add(g: o3d.geometry.PointCloud | dict | o3d.geometry.Geometry, n: int) -> None
```

**Explanation:** Nested helper inside `MultiprocessedViewer3D.update_cloud` that skips empty `PointCloud` objects, normalizes plain geometries into `{"name": f"Object {n}", "geometry": g}` dictionaries, creates a `Geometry3DMemoryMap` via `Geometry3DMemoryMapFactory.from_geometry_dict` (logging a warning on unsupported `KeyError`), and writes the payload into `write_manager`.

**Contract (Docstring):** Write one geometry, or a geometry dictionary, into the shared memory.

**Parameters:**
- `g`: `o3d.geometry.PointCloud | dict | o3d.geometry.Geometry` — The geometry, or a dictionary holding it under its name
- `n`: `int` — Number in the name given to a plain geometry

**Returns:** `None`

**Implementation Details:**
- Key calls: `write_manager.write_geometry`, `isinstance`, `str`, `Geometry3DMemoryMapFactory.from_geometry_dict`, `logger.warning`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `update_cloud` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiprocessedViewer3D.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1594-L1605`](../../../../../../robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py#L1594-L1605) (12 LOC)

```python
def close(self) -> None
```

**Explanation:** Clean up shared memory and process resources.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.child_cmd_conn.close`, `self.parent_cmd_conn.close`, `manager.unlink_and_close`, `self.visualizer_process.is_alive`, `self.visualizer_process.join`, `self.visualizer_process.terminate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1479 (MultiprocessedViewer3D.__init__)`
