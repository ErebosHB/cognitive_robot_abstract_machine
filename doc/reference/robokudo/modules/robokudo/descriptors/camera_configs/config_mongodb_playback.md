[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_mongodb_playback`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py) (74 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `MongoReplayMode` (`SENSOR_CONTEXT` vs `FULL_WORLD`) and `MongoCameraConfig` (registered as `mongodb`) for `StorageReaderInterface` playback from MongoDB (`db_name='rk_scenes'`, `loop=True`, `restore_annotations=False`).

> **Module docstring:** The camera configuration that plays back recorded data from MongoDB.

## Contents

- **Classes:** [`MongoReplayMode`](#class-mongoreplaymode) (0 methods), [`MongoCameraConfig`](#class-mongocameraconfig) (1 methods)

## Classes

### Class `MongoReplayMode`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py:L17-L30`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py#L17-L30) | **Bases:** `StrEnum` | **Class references:** 5 prod, 3 test

Choose which part of a recorded world playback restores.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MongoCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py:L34-L74`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py#L34-L74) | **Bases:** `BaseCameraConfig`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 4 prod, 9 test

Configuration class for MongoDB-based camera data playback.

This class defines the configuration parameters for reading camera data from a
MongoDB database, typically used for offline processing or testing with stored
scene data.

> **Note:**
    This configuration is used to read previously stored camera data from a
    MongoDB database, allowing for replay and analysis of recorded scenes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interface_type` | `str` | `'StorageReader'` |  |
| `loop` | `bool` | `True` | Flag to enable looping over database entries. |
| `db_name` | `str` | `'rk_scenes'` | Name of the MongoDB database to read from. |
| `restore_annotations` | `bool` | `False` | Whether to restore stored CAS annotations during playback. |
| `replay_mode` | `MongoReplayMode` | `MongoReplayMode.SENSOR_CONTEXT` | World content restored before decoding each recorded frame. |

#### `MongoCameraConfig.registry_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py:L48-L52`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_mongodb_playback.py#L48-L52) (5 LOC)

```python
@classproperty
def registry_name(cls) -> str
```

**Explanation:** Identifier selecting this camera configuration.

**Returns:** `str` — Returns `'mongo'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:70 (CollectionReaderDescriptorFactory._camera_interface_types)`
