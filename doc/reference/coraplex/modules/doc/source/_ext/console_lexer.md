[Master Index](../../../../../README.md) / [Package Guide (`coraplex`)](../../../../README.md)

# Module `coraplex.doc.source._ext.console_lexer`

- **Source:** [`coraplex/doc/source/_ext/console_lexer.py`](../../../../../../../coraplex/doc/source/_ext/console_lexer.py) (157 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 1 top-level functions, 2 total functions/methods (1 active, 0 test-only, 1 unreferenced)

## Overview

Sphinx Pygments extension registering `BashLexerExtended` for `shell` and `console` code blocks in the `coraplex` documentation. Extends standard Bash tokenization with robotics and build-tool keywords (`rosdep`, `roslaunch`, `catkin`, `vcs`, `pip`, `python`, `apt-get`, etc.).

## Contents

- **Top-Level Functions:** [`setup`](#setup)
- **Classes:** [`BashLexerExtended`](#class-bashlexerextended) (1 methods)

## Top-Level Functions

### `setup`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/doc/source/_ext/console_lexer.py:L28-L30`](../../../../../../../coraplex/doc/source/_ext/console_lexer.py#L28-L30) (3 LOC)

```python
def setup(app)
```

**Explanation:** Sphinx extension entry point registering `BashLexerExtended` as the Pygments lexer for both `shell` and `console` code blocks.

**Parameters:**
- `app`

**Implementation Details:**
- Key calls: `app.add_lexer`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Sphinx documentation extension/config hook (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `BashLexerExtended`

**Source:** [`coraplex/doc/source/_ext/console_lexer.py:L33-L157`](../../../../../../../coraplex/doc/source/_ext/console_lexer.py#L33-L157) | **Bases:** `RegexLexer` | **Class references:** 2 prod, 0 test

Lexer for (ba|k|z|)sh shell scripts.

#### `BashLexerExtended.analyse_text`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/doc/source/_ext/console_lexer.py:L153-L157`](../../../../../../../coraplex/doc/source/_ext/console_lexer.py#L153-L157) (5 LOC)

```python
def analyse_text(text)
```

**Explanation:** Pygments auto-detection heuristic returning confidence `1` when `shebang_matches(text, r'(ba|z|)sh')` matches or `0.2` when the snippet starts with `'$ '`.

**Parameters:**
- `text`

**Implementation Details:**
- Key calls: `text.startswith`, `shebang_matches`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
