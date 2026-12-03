[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.episode_segmenter`

- **Source:** [`segmind/src/segmind/episode_segmenter.py`](../../../../../segmind/src/segmind/episode_segmenter.py) (139 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (5 active, 1 test-only, 0 unreferenced)

## Overview

Bridges SegMind into `cramph`'s execution engine and offline scene replay via `EpisodeSegmentation` (a `TickingExecutorExtension`) and `EpisodeSceneLoader`. `EpisodeSegmentation` ensures `SegmindContext` is attached to `StatechartContext`, populates `segmind_context.holes` by scanning body names containing `"hole"` after statechart compilation, and starts an optional `EpisodePlayer`. `EpisodeSceneLoader` spawns episode environments from a directory of `.urdf` and `.stl` files into a `World`, honoring `ignored_objects` and `fixed_objects`.

## Contents

- **Classes:** [`EpisodeSegmentation`](#class-episodesegmentation) (3 methods), [`EpisodeSceneLoader`](#class-episodesceneloader) (3 methods)

## Classes

### Class `EpisodeSegmentation`

**Source:** [`segmind/src/segmind/episode_segmenter.py:L27-L60`](../../../../../segmind/src/segmind/episode_segmenter.py#L27-L60) | **Bases:** `TickingExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 25 test

Segments an episode into events by running detector nodes against a shared
`segmind.detectors.base.SegmindContext` while an episode player steps the
world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `player` | `EpisodePlayer \| None` | `None` | The episode player responsible for stepping the world, None if the world is stepped by someone else. |

#### `EpisodeSegmentation.extend_context`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/episode_segmenter.py:L40-L41`](../../../../../segmind/src/segmind/episode_segmenter.py#L40-L41) (2 LOC)

```python
def extend_context(self, *, context: StatechartContext) -> None
```

**Explanation (Inherited from `cramph.executor.ExecutorExtension.extend_context`):** Called once when the executor is created, before a `StatechartExecutor`
lets its pacer read the tick duration of `context`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `context`: `StatechartContext` — The context handed to every node of the executed statecharts.

**Returns:** `None`

**Implementation Details:**
- Key calls: `context.ensure_extension`, `SegmindContext`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.extend_context) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.executor.ExecutorExtension.extend_context`
- Test references: `test/segmind_test/test_detectors/test_several_watched_bodies.py:153 (test_episode_segmentation_keeps_the_segmind_context_already_there)`

#### `EpisodeSegmentation.after_compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/episode_segmenter.py:L43-L46`](../../../../../segmind/src/segmind/episode_segmenter.py#L43-L46) (4 LOC)

```python
def after_compile(self, *, executor: StatechartExecutor) -> None
```

**Explanation (Inherited from `cramph.executor.ExecutorExtension.after_compile`):** Called once the statechart is compiled, before its first tick.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.player.start`, `self.detect_holes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_compile`

#### `EpisodeSegmentation.detect_holes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_segmenter.py:L49-L60`](../../../../../segmind/src/segmind/episode_segmenter.py#L49-L60) (12 LOC)

```python
@staticmethod
def detect_holes(context: StatechartContext) -> None
```

**Explanation:** Collects the bodies of the world that have "hole" in their name as the holes of
the `segmind.detectors.base.SegmindContext`.

**Parameters:**
- `context`: `StatechartContext` — The context holding the world and the segmind context.

**Returns:** `None`

**Implementation Details:**
- Key calls: `segmind_context.holes.append`, `segmind_context.holes.clear`, `context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/episode_segmenter.py:44 (EpisodeSegmentation.after_compile)`

### Class `EpisodeSceneLoader`

**Source:** [`segmind/src/segmind/episode_segmenter.py:L64-L139`](../../../../../segmind/src/segmind/episode_segmenter.py#L64-L139) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 6 test

Loads the models of an episode's scene into a world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world the models are loaded into. |
| `ignored_objects` | `list[str]` | `field(default_factory=list)` | Names of the models that are not loaded. |
| `fixed_objects` | `list[str]` | `field(default_factory=list)` | Names of the models that are fixed to the root of the world. |

#### `EpisodeSceneLoader.spawn_scene`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/episode_segmenter.py:L84-L95`](../../../../../segmind/src/segmind/episode_segmenter.py#L84-L95) (12 LOC)

```python
def spawn_scene(self, models_dir, file_resolver: FileUriResolver | None=None)
```

**Explanation:** Spawns the scene from the given directory.

**Parameters:**
- `models_dir` — The directory containing the models to spawn.
- `file_resolver`: `FileUriResolver | None` = `None` — The file resolver to use for resolving file URIs.

**Implementation Details:**
- Key calls: `directory.glob`, `self._load_stl`, `self._load_urdf`, `Path`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/segmind_test/test_episode_replay/test_csv_player.py:38 (test_csv_player_context)`, `test/segmind_test/test_episode_replay/test_json_player.py:41 (test_json_player_context)`, `test/segmind_test/test_episode_replay/test_montesorri_demo.py:37 (test_context)`

#### `EpisodeSceneLoader._load_urdf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_segmenter.py:L97-L119`](../../../../../segmind/src/segmind/episode_segmenter.py#L97-L119) (23 LOC)

```python
def _load_urdf(self, file: Path, file_resolver: FileUriResolver | None=None)
```

**Explanation:** Loads an URDF file into the simulation world.

**Parameters:**
- `file`: `Path` — The path to the URDF file to load.
- `file_resolver`: `FileUriResolver | None` = `None` — The file resolver to use for resolving file URIs.

**Implementation Details:**
- Key calls: `self.world.modify_world`, `self.world.merge_world`, `FixedConnection`, `URDFParser.from_file(str(file), **resolver_kwargs).create_world`, `URDFParser.from_file`, `str`, `FileUriResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/episode_segmenter.py:93 (EpisodeSceneLoader.spawn_scene)`

#### `EpisodeSceneLoader._load_stl`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_segmenter.py:L121-L139`](../../../../../segmind/src/segmind/episode_segmenter.py#L121-L139) (19 LOC)

```python
def _load_stl(self, file: Path)
```

**Explanation:** Loads an STL file into the simulation world.

**Parameters:**
- `file`: `Path` — The path to the STL file to load.

**Implementation Details:**
- Key calls: `self.world.modify_world`, `Connection6DoF.create_with_dofs`, `self.world.add_connection`, `Body`, `PrefixedName`, `ShapeCollection`, `Mesh.from_file`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/episode_segmenter.py:95 (EpisodeSceneLoader.spawn_scene)`
