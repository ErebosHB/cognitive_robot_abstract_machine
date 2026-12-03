[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.reasoning.world_rdr.world_semantic_annotations_mcrdr_defs`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py) (477 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 40 top-level functions, 80 total functions/methods (0 active, 0 test-only, 80 unreferenced)

## Overview

Generated MCRDR rule definition pairs (`conditions_*` preconditions and `conclusion_*` delegations) linking `world_semantic_annotations_mcrdr.classify` to the concrete inference rules in `semantic_digital_twin.reasoning.world_rdr.rules`.

> **Module docstring:** What the world semantic-annotation classifier calls.

Each `conditions_`/`conclusion_` pair names the precondition of one rule and the rule
that runs under it. The rules themselves are in
`semantic_digital_twin.reasoning.world_rdr.rules`.

## Contents

- **Top-Level Functions:** [`conditions_111115858654502671279494400838612635168`](#conditions_111115858654502671279494400838612635168), [`conclusion_111115858654502671279494400838612635168`](#conclusion_111115858654502671279494400838612635168), [`conditions_248676565933633239858802311504377126882`](#conditions_248676565933633239858802311504377126882), [`conclusion_248676565933633239858802311504377126882`](#conclusion_248676565933633239858802311504377126882), [`conditions_317079062995625045064213599855869838805`](#conditions_317079062995625045064213599855869838805), [`conclusion_317079062995625045064213599855869838805`](#conclusion_317079062995625045064213599855869838805), [`conditions_326953014145210418398679055851359282662`](#conditions_326953014145210418398679055851359282662), [`conclusion_326953014145210418398679055851359282662`](#conclusion_326953014145210418398679055851359282662), [`conditions_218985522231414995632246132988515574217`](#conditions_218985522231414995632246132988515574217), [`conclusion_218985522231414995632246132988515574217`](#conclusion_218985522231414995632246132988515574217), [`conditions_26541319268144667585806659965812960774`](#conditions_26541319268144667585806659965812960774), [`conclusion_26541319268144667585806659965812960774`](#conclusion_26541319268144667585806659965812960774), [`conditions_158937834096912333482822714868490776940`](#conditions_158937834096912333482822714868490776940), [`conclusion_158937834096912333482822714868490776940`](#conclusion_158937834096912333482822714868490776940), [`conditions_316106723856289315485855687643584759560`](#conditions_316106723856289315485855687643584759560), [`conclusion_316106723856289315485855687643584759560`](#conclusion_316106723856289315485855687643584759560), [`conditions_273868058932563223747162125459578705794`](#conditions_273868058932563223747162125459578705794), [`conclusion_273868058932563223747162125459578705794`](#conclusion_273868058932563223747162125459578705794), [`conditions_48470732943666389031275241446759040158`](#conditions_48470732943666389031275241446759040158), [`conclusion_48470732943666389031275241446759040158`](#conclusion_48470732943666389031275241446759040158), [`conditions_30511584820652557323555645212699735534`](#conditions_30511584820652557323555645212699735534), [`conclusion_30511584820652557323555645212699735534`](#conclusion_30511584820652557323555645212699735534), [`conditions_53140626725687000784569602523600018998`](#conditions_53140626725687000784569602523600018998), [`conclusion_53140626725687000784569602523600018998`](#conclusion_53140626725687000784569602523600018998), [`conditions_91766461504596272560719260519280649820`](#conditions_91766461504596272560719260519280649820), [`conclusion_91766461504596272560719260519280649820`](#conclusion_91766461504596272560719260519280649820), [`conditions_64426787522073749385484386687820455248`](#conditions_64426787522073749385484386687820455248), [`conclusion_64426787522073749385484386687820455248`](#conclusion_64426787522073749385484386687820455248), [`conditions_127273513110689344453536255694523763442`](#conditions_127273513110689344453536255694523763442), [`conclusion_127273513110689344453536255694523763442`](#conclusion_127273513110689344453536255694523763442), [`conditions_66825188434526833455942009106856873396`](#conditions_66825188434526833455942009106856873396), [`conclusion_66825188434526833455942009106856873396`](#conclusion_66825188434526833455942009106856873396), [`conditions_129346935101384221720160031395011916810`](#conditions_129346935101384221720160031395011916810), [`conclusion_129346935101384221720160031395011916810`](#conclusion_129346935101384221720160031395011916810), [`conditions_269752152718035292505919835246449120303`](#conditions_269752152718035292505919835246449120303), [`conclusion_269752152718035292505919835246449120303`](#conclusion_269752152718035292505919835246449120303), [`conditions_206298218301184229027724450338144229416`](#conditions_206298218301184229027724450338144229416), [`conclusion_206298218301184229027724450338144229416`](#conclusion_206298218301184229027724450338144229416), [`conditions_289159079186754023252507394066467767351`](#conditions_289159079186754023252507394066467767351), [`conclusion_289159079186754023252507394066467767351`](#conclusion_289159079186754023252507394066467767351)

## Top-Level Functions

### `conditions_111115858654502671279494400838612635168`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L56-L63`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L56-L63) (8 LOC)

```python
def conditions_111115858654502671279494400838612635168(case) -> bool
```

**Explanation:** Generated MCRDR precondition function for the `Handle` annotation rule, checking `len(case.kinematic_structure_entities) > 0` via the nested `world_holds_bodies` helper before invoking the corresponding conclusion.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_111115858654502671279494400838612635168.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L57-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L57-L61) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_111115858654502671279494400838612635168` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_111115858654502671279494400838612635168`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L66-L73`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L66-L73) (8 LOC)

```python
def conclusion_111115858654502671279494400838612635168(case) -> List[Handle]
```

**Explanation:** Generated MCRDR conclusion function for the `Handle` annotation rule that delegates to `semantic_digital_twin.reasoning.world_rdr.rules.handles(case)` to infer all `Handle` semantic annotations in the `World`.

**Parameters:**
- `case`

**Returns:** `List[Handle]`

**Implementation Details:**
- Key calls: `get_handles`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_111115858654502671279494400838612635168.<locals>.get_handles`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L67-L71`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L67-L71) (5 LOC)

```python
def get_handles(case: World) -> List[Handle]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Handle.

**Parameters:**
- `case`: `World`

**Returns:** `List[Handle]` — Returns `handles(case)`.

**Implementation Details:**
- Key calls: `handles`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_111115858654502671279494400838612635168` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_248676565933633239858802311504377126882`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L76-L93`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L76-L93) (18 LOC)

```python
def conditions_248676565933633239858802311504377126882(case) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `case`

**Returns:** `bool` — Whether anything in the world slides, which is what a drawer needs.

**Implementation Details:**
- Key calls: `world_holds_sliders`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_248676565933633239858802311504377126882.<locals>.world_holds_sliders`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L81-L91`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L81-L91) (11 LOC)

```python
def world_holds_sliders(case: World) -> bool
```

**Explanation:** Whether anything in the world slides, which is what a drawer needs.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(c, ScrewAxisConnection) and c.behaves_like_a_prismatic_connection for c in case.connections))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_248676565933633239858802311504377126882` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_248676565933633239858802311504377126882`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L96-L103`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L96-L103) (8 LOC)

```python
def conclusion_248676565933633239858802311504377126882(case) -> List[Drawer]
```

**Explanation:** Generated MCRDR conclusion function for handleless `Drawer` inference in `world_semantic_annotations_mcrdr`. It invokes `rules.drawers_without_a_handle(case)` to return all inferred `Drawer` annotations in `case`.

**Parameters:**
- `case`

**Returns:** `List[Drawer]`

**Implementation Details:**
- Key calls: `get_drawers_without_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_248676565933633239858802311504377126882.<locals>.get_drawers_without_a_handle`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L97-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L97-L101) (5 LOC)

```python
def get_drawers_without_a_handle(case: World) -> List[Drawer]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Drawer.

**Parameters:**
- `case`: `World`

**Returns:** `List[Drawer]` — Returns `drawers_without_a_handle(case)`.

**Implementation Details:**
- Key calls: `drawers_without_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_248676565933633239858802311504377126882` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_317079062995625045064213599855869838805`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L106-L123`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L106-L123) (18 LOC)

```python
def conditions_317079062995625045064213599855869838805(case) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `case`

**Returns:** `bool` — Whether anything in the world swings, which is what a door needs.

**Implementation Details:**
- Key calls: `world_holds_hinges`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_317079062995625045064213599855869838805.<locals>.world_holds_hinges`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L111-L121`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L111-L121) (11 LOC)

```python
def world_holds_hinges(case: World) -> bool
```

**Explanation:** Whether anything in the world swings, which is what a door needs.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(c, ScrewAxisConnection) and c.behaves_like_a_revolute_connection for c in case.connections))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_317079062995625045064213599855869838805` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_317079062995625045064213599855869838805`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L126-L133`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L126-L133) (8 LOC)

```python
def conclusion_317079062995625045064213599855869838805(case) -> List[Door]
```

**Explanation:** Generated MCRDR conclusion function for handleless `Door` inference in `world_semantic_annotations_mcrdr`. It delegates to `rules.doors_without_a_handle(case)` to return secondary folding-door leaves inferred as `Door` annotations.

**Parameters:**
- `case`

**Returns:** `List[Door]`

**Implementation Details:**
- Key calls: `get_doors_without_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_317079062995625045064213599855869838805.<locals>.get_doors_without_a_handle`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L127-L131`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L127-L131) (5 LOC)

```python
def get_doors_without_a_handle(case: World) -> List[Door]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Door.

**Parameters:**
- `case`: `World`

**Returns:** `List[Door]` — Returns `doors_without_a_handle(case)`.

**Implementation Details:**
- Key calls: `doors_without_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_317079062995625045064213599855869838805` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_326953014145210418398679055851359282662`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L136-L143`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L136-L143) (8 LOC)

```python
def conditions_326953014145210418398679055851359282662(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding the handle-bearing `Drawer` rule. It returns `True` when `case.semantic_annotations` already contains at least one `Handle` instance.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_handles`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_326953014145210418398679055851359282662.<locals>.world_holds_handles`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L137-L141`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L137-L141) (5 LOC)

```python
def world_holds_handles(case: World) -> bool
```

**Explanation:** Whether any handle is already known, since it takes one to say what it opens.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(a, Handle) for a in case.semantic_annotations))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_326953014145210418398679055851359282662` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_326953014145210418398679055851359282662`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L146-L153`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L146-L153) (8 LOC)

```python
def conclusion_326953014145210418398679055851359282662(case) -> List[Drawer]
```

**Explanation:** Generated MCRDR conclusion function for handle-bearing `Drawer` inference. It delegates to `rules.drawers_with_a_handle(case)` to infer `Drawer` annotations attached to known handles.

**Parameters:**
- `case`

**Returns:** `List[Drawer]`

**Implementation Details:**
- Key calls: `get_drawers_with_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_326953014145210418398679055851359282662.<locals>.get_drawers_with_a_handle`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L147-L151`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L147-L151) (5 LOC)

```python
def get_drawers_with_a_handle(case: World) -> List[Drawer]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Drawer.

**Parameters:**
- `case`: `World`

**Returns:** `List[Drawer]` — Returns `drawers_with_a_handle(case)`.

**Implementation Details:**
- Key calls: `drawers_with_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_326953014145210418398679055851359282662` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_218985522231414995632246132988515574217`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L156-L163`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L156-L163) (8 LOC)

```python
def conditions_218985522231414995632246132988515574217(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding the handle-bearing `Door` rule. It checks `any(isinstance(a, Handle) for a in case.semantic_annotations)` before running door inference.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_handles`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_218985522231414995632246132988515574217.<locals>.world_holds_handles`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L157-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L157-L161) (5 LOC)

```python
def world_holds_handles(case: World) -> bool
```

**Explanation:** Whether any handle is already known, since it takes one to say what it opens.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(a, Handle) for a in case.semantic_annotations))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_218985522231414995632246132988515574217` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_218985522231414995632246132988515574217`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L166-L173`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L166-L173) (8 LOC)

```python
def conclusion_218985522231414995632246132988515574217(case) -> List[Door]
```

**Explanation:** Generated MCRDR conclusion function for handle-bearing `Door` inference. It delegates to `rules.doors_with_a_handle(case)` to infer `Door` annotations from revolute joints carrying handles.

**Parameters:**
- `case`

**Returns:** `List[Door]`

**Implementation Details:**
- Key calls: `get_doors_with_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_218985522231414995632246132988515574217.<locals>.get_doors_with_a_handle`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L167-L171`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L167-L171) (5 LOC)

```python
def get_doors_with_a_handle(case: World) -> List[Door]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Door.

**Parameters:**
- `case`: `World`

**Returns:** `List[Door]` — Returns `doors_with_a_handle(case)`.

**Implementation Details:**
- Key calls: `doors_with_a_handle`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_218985522231414995632246132988515574217` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_26541319268144667585806659965812960774`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L176-L184`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L176-L184) (9 LOC)

```python
def conditions_26541319268144667585806659965812960774(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Wardrobe` inference. It returns `True` only when `case.semantic_annotations` already contains at least one `Door` or `Drawer` openable part.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_openable_parts`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_26541319268144667585806659965812960774.<locals>.world_holds_openable_parts`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L177-L182`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L177-L182) (6 LOC)

```python
def world_holds_openable_parts(case: World) -> bool
```

**Explanation:** Whether any door or drawer is already known, since a container is recognised by
what opens out of it.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(a, (Door, Drawer)) for a in case.semantic_annotations))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_26541319268144667585806659965812960774` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_26541319268144667585806659965812960774`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L187-L194`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L187-L194) (8 LOC)

```python
def conclusion_26541319268144667585806659965812960774(case) -> List[Wardrobe]
```

**Explanation:** Generated MCRDR conclusion function for `Wardrobe` inference. It delegates to `rules.wardrobes(case)` to return all inferred `Wardrobe` container annotations.

**Parameters:**
- `case`

**Returns:** `List[Wardrobe]`

**Implementation Details:**
- Key calls: `get_wardrobes`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_26541319268144667585806659965812960774.<locals>.get_wardrobes`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L188-L192`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L188-L192) (5 LOC)

```python
def get_wardrobes(case: World) -> List[Wardrobe]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Wardrobe.

**Parameters:**
- `case`: `World`

**Returns:** `List[Wardrobe]` — Returns `wardrobes(case)`.

**Implementation Details:**
- Key calls: `wardrobes`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_26541319268144667585806659965812960774` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_158937834096912333482822714868490776940`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L197-L205`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L197-L205) (9 LOC)

```python
def conditions_158937834096912333482822714868490776940(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Dishwasher` inference. It checks that `case.semantic_annotations` already contains at least one `Door` or `Drawer` annotation.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_openable_parts`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_158937834096912333482822714868490776940.<locals>.world_holds_openable_parts`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L198-L203`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L198-L203) (6 LOC)

```python
def world_holds_openable_parts(case: World) -> bool
```

**Explanation:** Whether any door or drawer is already known, since a container is recognised by
what opens out of it.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(a, (Door, Drawer)) for a in case.semantic_annotations))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_158937834096912333482822714868490776940` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_158937834096912333482822714868490776940`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L208-L215`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L208-L215) (8 LOC)

```python
def conclusion_158937834096912333482822714868490776940(case) -> List[Dishwasher]
```

**Explanation:** Generated MCRDR conclusion function for `Dishwasher` inference. It delegates to `rules.dishwashers(case)` to return all inferred `Dishwasher` container annotations.

**Parameters:**
- `case`

**Returns:** `List[Dishwasher]`

**Implementation Details:**
- Key calls: `get_dishwashers`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_158937834096912333482822714868490776940.<locals>.get_dishwashers`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L209-L213`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L209-L213) (5 LOC)

```python
def get_dishwashers(case: World) -> List[Dishwasher]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Dishwasher.

**Parameters:**
- `case`: `World`

**Returns:** `List[Dishwasher]` — Returns `dishwashers(case)`.

**Implementation Details:**
- Key calls: `dishwashers`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_158937834096912333482822714868490776940` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_316106723856289315485855687643584759560`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L218-L226`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L218-L226) (9 LOC)

```python
def conditions_316106723856289315485855687643584759560(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Fridge` inference. It verifies via `world_holds_openable_parts` that `case.semantic_annotations` contains at least one `Door` or `Drawer`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_openable_parts`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_316106723856289315485855687643584759560.<locals>.world_holds_openable_parts`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L219-L224`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L219-L224) (6 LOC)

```python
def world_holds_openable_parts(case: World) -> bool
```

**Explanation:** Whether any door or drawer is already known, since a container is recognised by
what opens out of it.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(a, (Door, Drawer)) for a in case.semantic_annotations))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_316106723856289315485855687643584759560` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_316106723856289315485855687643584759560`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L229-L236`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L229-L236) (8 LOC)

```python
def conclusion_316106723856289315485855687643584759560(case) -> List[Fridge]
```

**Explanation:** Generated MCRDR conclusion function for `Fridge` inference. It delegates to `rules.fridges(case)` to return all inferred `Fridge` container annotations.

**Parameters:**
- `case`

**Returns:** `List[Fridge]`

**Implementation Details:**
- Key calls: `get_fridges`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_316106723856289315485855687643584759560.<locals>.get_fridges`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L230-L234`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L230-L234) (5 LOC)

```python
def get_fridges(case: World) -> List[Fridge]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Fridge.

**Parameters:**
- `case`: `World`

**Returns:** `List[Fridge]` — Returns `fridges(case)`.

**Implementation Details:**
- Key calls: `fridges`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_316106723856289315485855687643584759560` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_273868058932563223747162125459578705794`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L239-L247`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L239-L247) (9 LOC)

```python
def conditions_273868058932563223747162125459578705794(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding generic `Cabinet` inference. It checks that `case.semantic_annotations` contains at least one `Door` or `Drawer` openable part.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_openable_parts`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_273868058932563223747162125459578705794.<locals>.world_holds_openable_parts`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L240-L245`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L240-L245) (6 LOC)

```python
def world_holds_openable_parts(case: World) -> bool
```

**Explanation:** Whether any door or drawer is already known, since a container is recognised by
what opens out of it.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `any((isinstance(a, (Door, Drawer)) for a in case.semantic_annotations))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_273868058932563223747162125459578705794` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_273868058932563223747162125459578705794`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L250-L257`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L250-L257) (8 LOC)

```python
def conclusion_273868058932563223747162125459578705794(case) -> List[Cabinet]
```

**Explanation:** Generated MCRDR conclusion function for generic `Cabinet` inference. It delegates to `rules.cabinets(case)` to return all inferred `Cabinet` container annotations.

**Parameters:**
- `case`

**Returns:** `List[Cabinet]`

**Implementation Details:**
- Key calls: `get_cabinets`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_273868058932563223747162125459578705794.<locals>.get_cabinets`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L251-L255`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L251-L255) (5 LOC)

```python
def get_cabinets(case: World) -> List[Cabinet]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Cabinet.

**Parameters:**
- `case`: `World`

**Returns:** `List[Cabinet]` — Returns `cabinets(case)`.

**Implementation Details:**
- Key calls: `cabinets`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_273868058932563223747162125459578705794` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_48470732943666389031275241446759040158`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L260-L267`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L260-L267) (8 LOC)

```python
def conditions_48470732943666389031275241446759040158(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Oven` inference. It checks `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies` to ensure the world has bodies to classify.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_48470732943666389031275241446759040158.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L261-L265`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L261-L265) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_48470732943666389031275241446759040158` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_48470732943666389031275241446759040158`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L270-L277`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L270-L277) (8 LOC)

```python
def conclusion_48470732943666389031275241446759040158(case) -> List[Oven]
```

**Explanation:** Generated MCRDR conclusion function for `Oven` inference. It delegates to `rules.ovens(case)` to return all inferred `Oven` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[Oven]`

**Implementation Details:**
- Key calls: `get_ovens`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_48470732943666389031275241446759040158.<locals>.get_ovens`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L271-L275`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L271-L275) (5 LOC)

```python
def get_ovens(case: World) -> List[Oven]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Oven.

**Parameters:**
- `case`: `World`

**Returns:** `List[Oven]` — Returns `ovens(case)`.

**Implementation Details:**
- Key calls: `ovens`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_48470732943666389031275241446759040158` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_30511584820652557323555645212699735534`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L280-L287`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L280-L287) (8 LOC)

```python
def conditions_30511584820652557323555645212699735534(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Sink` inference. It checks `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies` before running sink detection.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_30511584820652557323555645212699735534.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L281-L285`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L281-L285) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_30511584820652557323555645212699735534` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_30511584820652557323555645212699735534`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L290-L297`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L290-L297) (8 LOC)

```python
def conclusion_30511584820652557323555645212699735534(case) -> List[Sink]
```

**Explanation:** Generated MCRDR conclusion function for `Sink` inference. It delegates to `rules.sinks(case)` to return all inferred `Sink` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[Sink]`

**Implementation Details:**
- Key calls: `get_sinks`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_30511584820652557323555645212699735534.<locals>.get_sinks`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L291-L295`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L291-L295) (5 LOC)

```python
def get_sinks(case: World) -> List[Sink]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Sink.

**Parameters:**
- `case`: `World`

**Returns:** `List[Sink]` — Returns `sinks(case)`.

**Implementation Details:**
- Key calls: `sinks`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_30511584820652557323555645212699735534` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_53140626725687000784569602523600018998`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L300-L307`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L300-L307) (8 LOC)

```python
def conditions_53140626725687000784569602523600018998(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Cooktop` inference. It checks `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_53140626725687000784569602523600018998.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L301-L305`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L301-L305) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_53140626725687000784569602523600018998` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_53140626725687000784569602523600018998`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L310-L317`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L310-L317) (8 LOC)

```python
def conclusion_53140626725687000784569602523600018998(case) -> List[Cooktop]
```

**Explanation:** Generated MCRDR conclusion function for `Cooktop` inference. It delegates to `rules.cooktops(case)` to return all inferred `Cooktop` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[Cooktop]`

**Implementation Details:**
- Key calls: `get_cooktops`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_53140626725687000784569602523600018998.<locals>.get_cooktops`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L311-L315`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L311-L315) (5 LOC)

```python
def get_cooktops(case: World) -> List[Cooktop]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Cooktop.

**Parameters:**
- `case`: `World`

**Returns:** `List[Cooktop]` — Returns `cooktops(case)`.

**Implementation Details:**
- Key calls: `cooktops`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_53140626725687000784569602523600018998` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_91766461504596272560719260519280649820`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L320-L327`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L320-L327) (8 LOC)

```python
def conditions_91766461504596272560719260519280649820(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `CounterTop` inference. It verifies `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_91766461504596272560719260519280649820.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L321-L325`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L321-L325) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_91766461504596272560719260519280649820` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_91766461504596272560719260519280649820`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L330-L337`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L330-L337) (8 LOC)

```python
def conclusion_91766461504596272560719260519280649820(case) -> List[CounterTop]
```

**Explanation:** Generated MCRDR conclusion function for `CounterTop` inference. It delegates to `rules.counter_tops(case)` to return all inferred `CounterTop` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[CounterTop]`

**Implementation Details:**
- Key calls: `get_counter_tops`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_91766461504596272560719260519280649820.<locals>.get_counter_tops`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L331-L335`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L331-L335) (5 LOC)

```python
def get_counter_tops(case: World) -> List[CounterTop]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type CounterTop.

**Parameters:**
- `case`: `World`

**Returns:** `List[CounterTop]` — Returns `counter_tops(case)`.

**Implementation Details:**
- Key calls: `counter_tops`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_91766461504596272560719260519280649820` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_64426787522073749385484386687820455248`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L340-L347`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L340-L347) (8 LOC)

```python
def conditions_64426787522073749385484386687820455248(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Sofa` inference. It verifies `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_64426787522073749385484386687820455248.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L341-L345`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L341-L345) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_64426787522073749385484386687820455248` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_64426787522073749385484386687820455248`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L350-L357`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L350-L357) (8 LOC)

```python
def conclusion_64426787522073749385484386687820455248(case) -> List[Sofa]
```

**Explanation:** Generated MCRDR conclusion function for `Sofa` inference. It delegates to `rules.sofas(case)` to return all inferred `Sofa` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[Sofa]`

**Implementation Details:**
- Key calls: `get_sofas`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_64426787522073749385484386687820455248.<locals>.get_sofas`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L351-L355`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L351-L355) (5 LOC)

```python
def get_sofas(case: World) -> List[Sofa]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Sofa.

**Parameters:**
- `case`: `World`

**Returns:** `List[Sofa]` — Returns `sofas(case)`.

**Implementation Details:**
- Key calls: `sofas`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_64426787522073749385484386687820455248` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_127273513110689344453536255694523763442`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L360-L367`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L360-L367) (8 LOC)

```python
def conditions_127273513110689344453536255694523763442(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `Wall` inference. It verifies `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_127273513110689344453536255694523763442.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L361-L365`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L361-L365) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_127273513110689344453536255694523763442` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_127273513110689344453536255694523763442`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L370-L377`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L370-L377) (8 LOC)

```python
def conclusion_127273513110689344453536255694523763442(case) -> List[Wall]
```

**Explanation:** Generated MCRDR conclusion function for `Wall` inference. It delegates to `rules.walls(case)` to return all inferred `Wall` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[Wall]`

**Implementation Details:**
- Key calls: `get_walls`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_127273513110689344453536255694523763442.<locals>.get_walls`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L371-L375`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L371-L375) (5 LOC)

```python
def get_walls(case: World) -> List[Wall]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Wall.

**Parameters:**
- `case`: `World`

**Returns:** `List[Wall]` — Returns `walls(case)`.

**Implementation Details:**
- Key calls: `walls`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_127273513110689344453536255694523763442` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_66825188434526833455942009106856873396`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L380-L387`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L380-L387) (8 LOC)

```python
def conditions_66825188434526833455942009106856873396(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `ShelfLayer` inference. It verifies `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_66825188434526833455942009106856873396.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L381-L385`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L381-L385) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_66825188434526833455942009106856873396` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_66825188434526833455942009106856873396`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L390-L397`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L390-L397) (8 LOC)

```python
def conclusion_66825188434526833455942009106856873396(case) -> List[ShelfLayer]
```

**Explanation:** Generated MCRDR conclusion function for `ShelfLayer` inference. It delegates to `rules.shelf_layers(case)` to return all inferred `ShelfLayer` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[ShelfLayer]`

**Implementation Details:**
- Key calls: `get_shelf_layers`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_66825188434526833455942009106856873396.<locals>.get_shelf_layers`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L391-L395`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L391-L395) (5 LOC)

```python
def get_shelf_layers(case: World) -> List[ShelfLayer]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type ShelfLayer.

**Parameters:**
- `case`: `World`

**Returns:** `List[ShelfLayer]` — Returns `shelf_layers(case)`.

**Implementation Details:**
- Key calls: `shelf_layers`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_66825188434526833455942009106856873396` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_129346935101384221720160031395011916810`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L400-L407`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L400-L407) (8 LOC)

```python
def conditions_129346935101384221720160031395011916810(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `CoffeeMachine` inference. It verifies `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_129346935101384221720160031395011916810.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L401-L405`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L401-L405) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_129346935101384221720160031395011916810` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_129346935101384221720160031395011916810`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L410-L417`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L410-L417) (8 LOC)

```python
def conclusion_129346935101384221720160031395011916810(case) -> List[CoffeeMachine]
```

**Explanation:** Generated MCRDR conclusion function for `CoffeeMachine` inference. It delegates to `rules.coffee_machines(case)` to return all inferred `CoffeeMachine` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[CoffeeMachine]`

**Implementation Details:**
- Key calls: `get_coffee_machines`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_129346935101384221720160031395011916810.<locals>.get_coffee_machines`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L411-L415`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L411-L415) (5 LOC)

```python
def get_coffee_machines(case: World) -> List[CoffeeMachine]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type CoffeeMachine.

**Parameters:**
- `case`: `World`

**Returns:** `List[CoffeeMachine]` — Returns `coffee_machines(case)`.

**Implementation Details:**
- Key calls: `coffee_machines`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_129346935101384221720160031395011916810` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_269752152718035292505919835246449120303`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L420-L427`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L420-L427) (8 LOC)

```python
def conditions_269752152718035292505919835246449120303(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `CoffeeTable` inference. It checks `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_269752152718035292505919835246449120303.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L421-L425`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L421-L425) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_269752152718035292505919835246449120303` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_269752152718035292505919835246449120303`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L430-L437`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L430-L437) (8 LOC)

```python
def conclusion_269752152718035292505919835246449120303(case) -> List[CoffeeTable]
```

**Explanation:** Generated MCRDR conclusion function for `CoffeeTable` inference. It delegates to `rules.coffee_tables(case)` to return all inferred `CoffeeTable` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[CoffeeTable]`

**Implementation Details:**
- Key calls: `get_coffee_tables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_269752152718035292505919835246449120303.<locals>.get_coffee_tables`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L431-L435`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L431-L435) (5 LOC)

```python
def get_coffee_tables(case: World) -> List[CoffeeTable]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type CoffeeTable.

**Parameters:**
- `case`: `World`

**Returns:** `List[CoffeeTable]` — Returns `coffee_tables(case)`.

**Implementation Details:**
- Key calls: `coffee_tables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_269752152718035292505919835246449120303` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_206298218301184229027724450338144229416`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L440-L447`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L440-L447) (8 LOC)

```python
def conditions_206298218301184229027724450338144229416(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding `SideTable` inference. It checks `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_206298218301184229027724450338144229416.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L441-L445`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L441-L445) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_206298218301184229027724450338144229416` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_206298218301184229027724450338144229416`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L450-L457`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L450-L457) (8 LOC)

```python
def conclusion_206298218301184229027724450338144229416(case) -> List[SideTable]
```

**Explanation:** Generated MCRDR conclusion function for `SideTable` inference. It delegates to `rules.side_tables(case)` to return all inferred `SideTable` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[SideTable]`

**Implementation Details:**
- Key calls: `get_side_tables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_206298218301184229027724450338144229416.<locals>.get_side_tables`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L451-L455`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L451-L455) (5 LOC)

```python
def get_side_tables(case: World) -> List[SideTable]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type SideTable.

**Parameters:**
- `case`: `World`

**Returns:** `List[SideTable]` — Returns `side_tables(case)`.

**Implementation Details:**
- Key calls: `side_tables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_206298218301184229027724450338144229416` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conditions_289159079186754023252507394066467767351`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L460-L467`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L460-L467) (8 LOC)

```python
def conditions_289159079186754023252507394066467767351(case) -> bool
```

**Explanation:** Generated MCRDR precondition function guarding generic `Table` inference. It checks `len(case.kinematic_structure_entities) > 0` via `world_holds_bodies`.

**Parameters:**
- `case`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `world_holds_bodies`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conditions_289159079186754023252507394066467767351.<locals>.world_holds_bodies`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L461-L465`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L461-L465) (5 LOC)

```python
def world_holds_bodies(case: World) -> bool
```

**Explanation:** Whether the world holds anything that could be named.

**Parameters:**
- `case`: `World`

**Returns:** `bool` — Returns `len(case.kinematic_structure_entities) > 0`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conditions_289159079186754023252507394066467767351` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `conclusion_289159079186754023252507394066467767351`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L470-L477`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L470-L477) (8 LOC)

```python
def conclusion_289159079186754023252507394066467767351(case) -> List[Table]
```

**Explanation:** Generated MCRDR conclusion function for generic `Table` inference. It delegates to `rules.tables(case)` to return all inferred `Table` semantic annotations.

**Parameters:**
- `case`

**Returns:** `List[Table]`

**Implementation Details:**
- Key calls: `get_tables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `conclusion_289159079186754023252507394066467767351.<locals>.get_tables`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L471-L475`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py#L471-L475) (5 LOC)

```python
def get_tables(case: World) -> List[Table]
```

**Explanation:** Get possible value(s) for World.semantic_annotations of type Table.

**Parameters:**
- `case`: `World`

**Returns:** `List[Table]` — Returns `tables(case)`.

**Implementation Details:**
- Key calls: `tables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `conclusion_289159079186754023252507394066467767351` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
