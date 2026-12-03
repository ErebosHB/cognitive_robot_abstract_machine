[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.scripts.parse_procthor_files_and_save_to_database`

- **Source:** [`semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py`](../../../../../semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py) (208 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 4 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Batch ingestion script that scans local AI2-THOR/ProcTHOR `*_grp.fbx` asset files, cleans and centers geometry, splits grouped children into individual `World` instances, replaces dresser meshes with semantic factories, resolves annotations via `ProcthorResolver`, and persists deduplicated `WorldMappingDAO` records to the database.

> **Module docstring:** Parses the ProcTHOR scene files into worlds and saves them to the database.

## Contents

- **Top-Level Functions:** [`remove_root_and_move_children_into_new_worlds`](#remove_root_and_move_children_into_new_worlds), [`replace_dresser_meshes_with_factories`](#replace_dresser_meshes_with_factories), [`parse_fbx_file_to_world_mapping_daos`](#parse_fbx_file_to_world_mapping_daos), [`parse_procthor_files_and_save_to_database`](#parse_procthor_files_and_save_to_database)

## Top-Level Functions

### `remove_root_and_move_children_into_new_worlds`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:L45-L72`](../../../../../semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py#L45-L72) (28 LOC)

```python
def remove_root_and_move_children_into_new_worlds(world: World) -> list[World]
```

**Explanation:** Splits a grouped ProcTHOR `World` by selecting every kinematic structure entity whose parent name contains `"grp"` while its own name does not. Inside `world.modify_world()`, moves each child branch into a standalone `World` via `move_branch_to_new_world`, names each new world after its root entity, and returns the list (leaving the source world consumed).

**Contract (Docstring):** Remove the root of the given world and move its children into new worlds.

Each child that has a parent with "grp" in its name and does not have "grp" in its
own name will be moved to a new world, (sometimes groups are nested). The new
world's name will be set to the child's name.

**Parameters:**
- `world`: `World` — The World object to process. This world will be unusable after this operation.

**Returns:** `list[World]` — List of new World objects created from the root's children.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.move_branch_to_new_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:122 (parse_fbx_file_to_world_mapping_daos)`

### `replace_dresser_meshes_with_factories`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:L75-L101`](../../../../../semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py#L75-L101) (27 LOC)

```python
def replace_dresser_meshes_with_factories(worlds: list[World], dresser_pattern: re.Pattern[str]) -> list[World]
```

**Explanation:** Applies a `Pipeline` containing `BodyFactoryReplace` to every world in `worlds`, matching bodies whose name satisfies `dresser_pattern.fullmatch` while excluding names containing `"drawer"` or `"door"`. Matching bodies are replaced by articulated dresser annotations built with `dresser_from_body_in_world`, returning the updated worlds list.

**Contract (Docstring):** Replace dresser meshes in the given worlds with dresser factories.

A dresser is identified by its name matching the given dresser_pattern regex.

**Parameters:**
- `worlds`: `list[World]` — List of World objects to process.
- `dresser_pattern`: `re.Pattern[str]` — A compiled regex pattern to identify dresser bodies.

**Returns:** `list[World]` — List of World objects with dresser meshes replaced by factories.

**Implementation Details:**
- Key calls: `procthor_replace_pipeline.apply`, `Pipeline`, `BodyFactoryReplace`, `bool`, `dresser_pattern.fullmatch`, `b.name.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:124 (parse_fbx_file_to_world_mapping_daos)`

### `parse_fbx_file_to_world_mapping_daos`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:L104-L132`](../../../../../semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py#L104-L132) (29 LOC)

```python
def parse_fbx_file_to_world_mapping_daos(fbx_file_path: str) -> list[WorldMappingDAO]
```

**Explanation:** Parses a single ProcTHOR FBX file with `FBXParser`, applies a cleanup `Pipeline` (`CenterLocalGeometryAndPreserveWorldPose` and `BodyFilter` rules excluding `PS_` prefixes and `slice` suffixes), splits grouped children into per-object worlds, and replaces dresser meshes with factories. Resolves `HasRootBody` semantic annotations via `ProcthorResolver`, attaches them to each world, and returns `[to_dao(world) ...]`.

**Contract (Docstring):** Parse a Procthor FBX file path and return a list of WorldMappingDAO objects.

**Parameters:**
- `fbx_file_path`: `str`

**Returns:** `list[WorldMappingDAO]`

**Implementation Details:**
- Key calls: `to_dao`, `resolver.resolve`, `world.modify_world`, `world.add_semantic_annotation`, `resolved`, `ProcthorResolver`, `recursive_subclasses`, `replace_dresser_meshes_with_factories`, `remove_root_and_move_children_into_new_worlds`, `pipeline.apply` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:193 (parse_procthor_files_and_save_to_database)`

### `parse_procthor_files_and_save_to_database`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:L135-L204`](../../../../../semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py#L135-L204) (70 LOC)

```python
def parse_procthor_files_and_save_to_database(fbx_file_pattern: re.Pattern[str]=re.compile('.*_grp\\.fbx$', re.IGNORECASE), drop_existing_database: bool=True)
```

**Explanation:** Entry point that walks the local `~/work/ai2thor` directory for FBX files matching `fbx_file_pattern` (excluding test/character/shard paths), connects to `SEMANTIC_DIGITAL_TWIN_DATABASE_URI`, and optionally drops and recreates the schema. Converts each FBX file via `parse_fbx_file_to_world_mapping_daos`, deduplicates DAOs by `dao.name`, commits them in bulk, and prints elapsed time.

**Contract (Docstring):** Parse all Procthor FBX files and store the resulting WorldMappingDAO objects in a
database.

Currently, only grp files are parsed, and some files and names are excluded.
TODO: Ensure all relevant files, even those not inside a grp, are parsed.

**Parameters:**
- `fbx_file_pattern`: `re.Pattern[str]` = `re.compile('.*_grp\\.fbx$', re.IGNORECASE)`
- `drop_existing_database`: `bool` = `True`

**Implementation Details:**
- Key calls: `print`, `len`, `time.time_ns`, `session.commit`, `session.add_all`, `tqdm.tqdm`, `enumerate`, `parse_fbx_file_to_world_mapping_daos`, `dao_names.append`, `daos.append` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:208 (<module>)`
