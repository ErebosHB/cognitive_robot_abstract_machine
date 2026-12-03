[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.enums`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/enums.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/enums.py) (9 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `PythonBuiltinParameterNames` `StrEnum` containing `SELF` (`"self"`) and `CLS` (`"cls"`). Referenced by `imports.validate_annotations` and `function_case.FunctionMetaData.from_function` to exclude implicit receiver parameters when inspecting callable signatures.

## Contents

- **Classes:** [`PythonBuiltinParameterNames`](#class-pythonbuiltinparameternames) (0 methods)

## Classes

### Class `PythonBuiltinParameterNames`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/enums.py:L4-L9`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/enums.py#L4-L9) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

Names of built-in Python parameters.

*No methods defined directly on this class (pure data/enum/marker class).*
