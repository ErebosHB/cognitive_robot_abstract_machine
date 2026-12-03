[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.datastructures.enums`

- **Source:** [`segmind/src/segmind/datastructures/enums.py`](../../../../../../segmind/src/segmind/datastructures/enums.py) (23 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `PlayerStatus` enum (`CREATED`, `PLAYING`, `PAUSED`, `STOPPED`) that tracks the execution lifecycle of `EpisodePlayer` and its data-playback subclasses (`DataPlayer`, `FilePlayer`, `CSVEpisodePlayer`, `JSONPlayer`). Used across `episode_player.py` and `players/data_player.py` to gate pause/resume decorators, busy-wait pauses, and termination.

## Contents

- **Classes:** [`PlayerStatus`](#class-playerstatus) (0 methods)

## Classes

### Class `PlayerStatus`

**Source:** [`segmind/src/segmind/datastructures/enums.py:L4-L23`](../../../../../../segmind/src/segmind/datastructures/enums.py#L4-L23) | **Bases:** `Enum` | **Class references:** 12 prod, 0 test

Represents the state of the episode player.

*No methods defined directly on this class (pure data/enum/marker class).*
