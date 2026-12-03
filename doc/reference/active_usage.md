[Master Index](README.md)

# Repository-Wide Active Usage Map

This report maps **what is currently used** across all production Python code in `cognitive_robot_abstract_machine` (excluding `test/`, while cross-referencing all 1,382 test files to distinguish production usage from test-only usage).

## 1. Global Usage Classification Summary

Across **1463 production Python files**, **5248 classes**, and **15847 functions/methods**, **14895 (94.0%)** are actively used in production execution paths (direct calls, entry points, polymorphic overrides, or active framework hooks).

| Usage Category | Count | Share | Meaning |
|---|---:|---:|---|
| 🟢 Active (Cross-Package) | 1201 | 7.6% | Called or accessed directly from other workspace packages (backbone public APIs). |
| 🟢 Active (Intra-Package) | 8427 | 53.2% | Called or accessed within its own package's production code. |
| 🟢 Active (Entry Point) | 93 | 0.6% | CLI script (`pyproject.toml`), `__main__` script, demo/benchmark runner, or Sphinx hook. |
| 🔵 Active (Polymorphic Override) | 4421 | 27.9% | Concrete subclass override of an actively-called base/abstract method. |
| 🔵 Active (Framework Hook) | 753 | 4.8% | Python dunder/data-model method, `DataclassException` hook, JSON serializer, visitor, or lifecycle hook on an active class. |
| 🟡 Test-Only | 439 | 2.8% | Referenced in `test/` but no static production call sites found. |
| ⚫ Inactive Hook (Unreferenced Class) | 37 | 0.2% | Dunder or framework hook defined on a class with no static production references. |
| ⚫ Unreferenced (Static) | 476 | 3.0% | No static production or test references found (may still be invoked dynamically via reflection, ROS, or external notebooks). |
| **Total** | **15847** | **100.0%** | All non-test functions, methods, properties, and nested helpers |

## 2. Active Usage by Package & Subpackage

| Package / Subpackage | Files | Callables | Cross-Pkg | Intra-Pkg | Entry | Override/Hook | Test-Only | Unref |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [`.claude`](root/README.md) | 3 | 32 | 0 | 27 | 2 | 2 | 0 | 1 |
| [`coraplex`](coraplex/README.md) | 76 | 664 | 15 | 331 | 13 | 285 | 9 | 11 |
| [`cramph`](cramph/README.md) | 36 | 941 | 138 | 447 | 1 | 318 | 26 | 11 |
| [`domain_models/krrood_compute_resources`](domain_models/krrood_compute_resources/README.md) | 9 | 36 | 13 | 6 | 0 | 13 | 1 | 3 |
| [`domain_models/krrood_spatial_math`](domain_models/krrood_spatial_math/README.md) | 7 | 275 | 138 | 49 | 0 | 74 | 12 | 2 |
| [`domain_models/krrood_synchronization`](domain_models/krrood_synchronization/README.md) | 8 | 33 | 13 | 14 | 0 | 4 | 1 | 1 |
| [`experiments`](experiments/README.md) | 102 | 826 | 5 | 605 | 34 | 155 | 21 | 6 |
| [`giskardpy`](giskardpy/README.md) | 140 | 1026 | 32 | 559 | 22 | 384 | 6 | 23 |
| [`krrood/krrood`](krrood/krrood/README.md) | 2 | 4 | 0 | 1 | 1 | 1 | 0 | 1 |
| [`krrood/krrood-code-generation`](krrood/krrood-code-generation/README.md) | 15 | 64 | 0 | 46 | 0 | 12 | 3 | 3 |
| [`krrood/krrood-core`](krrood/krrood-core/README.md) | 46 | 441 | 38 | 258 | 0 | 110 | 5 | 30 |
| [`krrood/krrood-development-tools`](krrood/krrood-development-tools/README.md) | 41 | 195 | 12 | 127 | 1 | 44 | 3 | 8 |
| [`krrood/krrood-eql`](krrood/krrood-eql/README.md) | 157 | 1717 | 100 | 993 | 0 | 534 | 64 | 26 |
| [`krrood/krrood-ontomatic`](krrood/krrood-ontomatic/README.md) | 14 | 155 | 1 | 88 | 0 | 49 | 5 | 12 |
| [`krrood/krrood-ormatic`](krrood/krrood-ormatic/README.md) | 35 | 487 | 18 | 362 | 0 | 76 | 1 | 30 |
| [`krrood/krrood-planning`](krrood/krrood-planning/README.md) | 7 | 60 | 0 | 22 | 0 | 32 | 4 | 2 |
| [`krrood/krrood-probabilistic`](krrood/krrood-probabilistic/README.md) | 24 | 227 | 8 | 132 | 0 | 75 | 12 | 0 |
| [`krrood/krrood-probabilistic-models`](krrood/krrood-probabilistic-models/README.md) | 170 | 2128 | 85 | 1363 | 1 | 553 | 70 | 56 |
| [`krrood/krrood-random-events`](krrood/krrood-random-events/README.md) | 11 | 186 | 52 | 89 | 0 | 40 | 3 | 2 |
| [`krrood/krrood-rdr`](krrood/krrood-rdr/README.md) | 20 | 427 | 6 | 263 | 0 | 99 | 6 | 53 |
| [`krrood/krrood-rustworkx-utils`](krrood/krrood-rustworkx-utils/README.md) | 12 | 99 | 3 | 79 | 0 | 11 | 1 | 5 |
| [`krrood/krrood-serialization`](krrood/krrood-serialization/README.md) | 9 | 82 | 18 | 43 | 0 | 19 | 1 | 1 |
| [`krrood/krrood-symbolic-math`](krrood/krrood-symbolic-math/README.md) | 5 | 269 | 78 | 51 | 0 | 114 | 11 | 15 |
| [`physics_simulators`](physics_simulators/README.md) | 4 | 99 | 15 | 47 | 0 | 35 | 2 | 0 |
| [`robokudo`](robokudo/README.md) | 212 | 1329 | 0 | 743 | 2 | 480 | 49 | 55 |
| [`root/cognitive_robot_abstract_machine`](root/README.md) | 8 | 45 | 5 | 21 | 1 | 15 | 2 | 1 |
| [`root/scripts`](root/README.md) | 16 | 86 | 13 | 42 | 9 | 22 | 0 | 0 |
| [`root/top_level`](root/README.md) | 2 | 5 | 0 | 0 | 0 | 4 | 0 | 1 |
| [`segmind`](segmind/README.md) | 29 | 180 | 1 | 100 | 0 | 51 | 18 | 10 |
| [`semantic_digital_twin`](semantic_digital_twin/README.md) | 243 | 3729 | 394 | 1519 | 6 | 1563 | 103 | 144 |

## 3. Cross-Package Dependency & Call Matrix

Empirical inter-package coupling measured across production files (excluding tests). Each edge shows `(importing files / exact cross-package calls)`.

```mermaid
flowchart TD
    experiments["experiments (Demos & Benchmarks)"]
    coraplex["coraplex (CRAM Plan Language)"]
    giskardpy["giskardpy (QP Motion Control)"]
    robokudo["robokudo (Perception Pipelines)"]
    segmind["segmind (Event Detection)"]
    cramph["cramph (Generic Statecharts)"]
    semantic_digital_twin["semantic_digital_twin (World & Robot Model)"]
    domain_models["domain_models (Spatial Math, Sync, Compute)"]
    krrood["krrood (Knowledge, EQL, ORM, Prob Models)"]
    physics_simulators["physics_simulators (MuJoCo)"]
    root["root & scripts (ORM Gen, CI, Dev Tools)"]
    coraplex -->|"46 files / 308 calls"| semantic_digital_twin
    coraplex -->|"42 files / 237 calls"| cramph
    coraplex -->|"30 files / 183 calls"| domain_models
    coraplex -->|"28 files / 202 calls"| krrood
    coraplex -->|"28 files / 18 calls"| giskardpy
    coraplex -->|"1 files / 1 calls"| segmind
    cramph -->|"20 files / 204 calls"| krrood
    cramph -->|"20 files / 30 calls"| semantic_digital_twin
    cramph -->|"1 files / 3 calls"| domain_models
    domain_models -->|"12 files / 286 calls"| krrood
    experiments -->|"50 files / 632 calls"| krrood
    experiments -->|"28 files / 303 calls"| semantic_digital_twin
    experiments -->|"23 files / 184 calls"| domain_models
    experiments -->|"15 files / 45 calls"| coraplex
    experiments -->|"15 files / 48 calls"| cramph
    experiments -->|"2 files / 13 calls"| giskardpy
    giskardpy -->|"72 files / 355 calls"| semantic_digital_twin
    giskardpy -->|"53 files / 231 calls"| krrood
    giskardpy -->|"41 files / 310 calls"| cramph
    giskardpy -->|"27 files / 111 calls"| domain_models
    krrood -->|"7 files / 9 calls"| domain_models
    robokudo -->|"54 files / 202 calls"| semantic_digital_twin
    robokudo -->|"31 files / 51 calls"| krrood
    robokudo -->|"19 files / 54 calls"| domain_models
    robokudo -->|"2 files / 5 calls"| cramph
    root -->|"10 files / 15 calls"| krrood
    segmind -->|"16 files / 36 calls"| semantic_digital_twin
    segmind -->|"5 files / 4 calls"| krrood
    segmind -->|"5 files / 22 calls"| cramph
    segmind -->|"5 files / 10 calls"| domain_models
    semantic_digital_twin -->|"116 files / 861 calls"| krrood
    semantic_digital_twin -->|"83 files / 565 calls"| domain_models
    semantic_digital_twin -->|"1 files / 25 calls"| physics_simulators
```

| Calling Package | Target Package | Importing Files | Exact Cross-Pkg Calls |
|---|---|---:|---:|
| `semantic_digital_twin` | `krrood` | 116 | 861 |
| `experiments` | `krrood` | 50 | 632 |
| `semantic_digital_twin` | `domain_models` | 83 | 565 |
| `giskardpy` | `semantic_digital_twin` | 72 | 355 |
| `giskardpy` | `cramph` | 41 | 310 |
| `coraplex` | `semantic_digital_twin` | 46 | 308 |
| `experiments` | `semantic_digital_twin` | 28 | 303 |
| `domain_models` | `krrood` | 12 | 286 |
| `coraplex` | `cramph` | 42 | 237 |
| `giskardpy` | `krrood` | 53 | 231 |
| `cramph` | `krrood` | 20 | 204 |
| `robokudo` | `semantic_digital_twin` | 54 | 202 |
| `coraplex` | `krrood` | 28 | 202 |
| `experiments` | `domain_models` | 23 | 184 |
| `coraplex` | `domain_models` | 30 | 183 |
| `giskardpy` | `domain_models` | 27 | 111 |
| `robokudo` | `domain_models` | 19 | 54 |
| `robokudo` | `krrood` | 31 | 51 |
| `experiments` | `cramph` | 15 | 48 |
| `experiments` | `coraplex` | 15 | 45 |
| `segmind` | `semantic_digital_twin` | 16 | 36 |
| `cramph` | `semantic_digital_twin` | 20 | 30 |
| `semantic_digital_twin` | `physics_simulators` | 1 | 25 |
| `segmind` | `cramph` | 5 | 22 |
| `coraplex` | `giskardpy` | 28 | 18 |
| `root` | `krrood` | 10 | 15 |
| `experiments` | `giskardpy` | 2 | 13 |
| `segmind` | `domain_models` | 5 | 10 |
| `krrood` | `domain_models` | 7 | 9 |
| `.claude` | `experiments` | 2 | 5 |
| `robokudo` | `cramph` | 2 | 5 |
| `segmind` | `krrood` | 5 | 4 |
| `.claude` | `semantic_digital_twin` | 1 | 4 |
| `.claude` | `coraplex` | 1 | 3 |
| `cramph` | `domain_models` | 1 | 3 |
| `.claude` | `cramph` | 1 | 2 |
| `.claude` | `krrood` | 1 | 1 |
| `coraplex` | `segmind` | 1 | 1 |

## 4. Active Entry Points (CLI Scripts, Demos, Benchmarks, Tools)

### Installed Console Scripts (`pyproject.toml`)

| Command | Target |
|---|---|
| `krrood` | `krrood.development_tools.command_line:CommandLine.main` |
| `semantic-digital-twin-part-finding-server` | `semantic_digital_twin.adapters.part_finding.command_line:PartFindingCommandLine.run` |

### All 93 Executable Entry Points

| Subpackage | Entry Point | Source | Reason |
|---|---|---|---|
| `.claude` | [`main`](root/modules/claude_skills/skills/cram-live-session/scripts/live_kernel.md#main) | `.claude/skills/cram-live-session/scripts/live_kernel.py:L680` | Invoked from module __main__ block |
| `.claude` | [`main`](root/modules/claude_skills/skills/cram-live-session/scripts/perform_cells.md#main) | `.claude/skills/cram-live-session/scripts/perform_cells.py:L178` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_bullet_world_demo/demo.md#main) | `coraplex/demos/coraplex_bullet_world_demo/demo.py:L381` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_bullet_world_demo/test_demo.md#main) | `coraplex/demos/coraplex_bullet_world_demo/test_demo.py:L5` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_failure_handling_demo/demo.md#main) | `coraplex/demos/coraplex_failure_handling_demo/demo.py:L519` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_failure_handling_demo/test_demo.md#main) | `coraplex/demos/coraplex_failure_handling_demo/test_demo.py:L5` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_garmi_clean_up_demo/demo.md#main) | `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L628` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_garmi_clean_up_demo/test_demo.md#main) | `coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py:L5` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_hsr_mujoco_demo/demo.md#main) | `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:L306` | Invoked from module __main__ block |
| `coraplex` | [`main`](coraplex/modules/demos/coraplex_hsr_mujoco_demo/test_demo.md#main) | `coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py:L5` | Invoked from module __main__ block |
| `coraplex` | [`MujocoRunner.run`](coraplex/modules/demos/coraplex_tracy_montessori_demo/mujoco_demo.md#mujocorunnerrun) | `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:L72` | Invoked from module __main__ block |
| `coraplex` | [`RealRunner.run`](coraplex/modules/demos/coraplex_tracy_montessori_demo/real_demo.md#realrunnerrun) | `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:L94` | Invoked from module __main__ block |
| `coraplex` | [`RvizRunner.run`](coraplex/modules/demos/coraplex_tracy_montessori_demo/rviz_demo.md#rvizrunnerrun) | `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:L42` | Invoked from module __main__ block |
| `coraplex` | [`setup`](coraplex/modules/doc/source/_ext/console_lexer.md#setup) | `coraplex/doc/source/_ext/console_lexer.py:L28` | Sphinx documentation extension/config hook |
| `coraplex` | [`setup`](coraplex/modules/doc/source/_ext/parameter_mixin_map/__init__.md#setup) | `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L541` | Sphinx documentation extension/config hook |
| `cramph` | [`main`](cramph/modules/cramph/plotters/statechart_inspector.md#main) | `cramph/src/cramph/plotters/statechart_inspector.py:L414` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/circuit_learning/runner.md#main) | `experiments/src/experiments/circuit_learning/runner.py:L585` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/control_loop_experiments/benchmark.md#main) | `experiments/src/experiments/control_loop_experiments/benchmark.py:L474` | Invoked from module __main__ block |
| `experiments` | [`run_from_command_line`](experiments/modules/experiments/daisy_gripper_demo/demo.md#run_from_command_line) | `experiments/src/experiments/daisy_gripper_demo/demo.py:L219` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/daisy_gripper_demo/test_demo.md#main) | `experiments/src/experiments/daisy_gripper_demo/test_demo.py:L5` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/eql_experiments/monitoring_profile.md#main) | `experiments/src/experiments/eql_experiments/monitoring_profile.py:L502` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/graph_of_convex_sets_experiments.md#main) | `experiments/src/experiments/graph_of_convex_sets_experiments.py:L704` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/ormatic_experiments/maintainability.md#main) | `experiments/src/experiments/ormatic_experiments/maintainability.py:L174` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/ormatic_experiments/reliability.md#main) | `experiments/src/experiments/ormatic_experiments/reliability.py:L359` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/ormatic_experiments/scalability.md#main) | `experiments/src/experiments/ormatic_experiments/scalability.py:L384` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.md#main) | `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L319` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/probabilistic_model_experiments/expectation_maximization_speed.md#main) | `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L244` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/probabilistic_model_experiments/gaussian_mixture_speed.md#main) | `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L447` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/probabilistic_model_experiments/layered_circuit_speed.md#main) | `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L603` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/querying.md#main) | `experiments/src/experiments/querying.py:L583` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/random_events_experiments/complement_worst_case_experiment.md#main) | `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L185` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/random_events_experiments/curved_region_approximation.md#main) | `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:L279` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/random_events_experiments/polytope_approximation_benchmark.md#main) | `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L188` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/random_events_experiments/robocasa_set_export.md#main) | `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L796` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/random_events_experiments/scalability_experiment.md#main) | `experiments/src/experiments/random_events_experiments/scalability_experiment.py:L677` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/random_events_experiments/task_condition_survey/set_kind_survey.md#main) | `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L459` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/real_stretch_apartment_demo/demo.md#main) | `experiments/src/experiments/real_stretch_apartment_demo/demo.py:L286` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/real_stretch_apartment_demo/test_demo.md#main) | `experiments/src/experiments/real_stretch_apartment_demo/test_demo.py:L5` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/robocasa_kitchen_demo.md#main) | `experiments/src/experiments/robocasa_kitchen_demo.py:L458` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/sage_10k/create_sage10k_scene_in_database.md#main) | `experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:L17` | Invoked from module __main__ block |
| `experiments` | [`run_demo`](experiments/modules/experiments/sage_10k/sage10k_demo.md#run_demo) | `experiments/src/experiments/sage_10k/sage10k_demo.py:L36` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.md#main) | `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L1138` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/demo_cutting.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:L42` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/demo_mixing.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:L37` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/demo_pouring.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:L38` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/demo_wiping.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:L32` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/test_demo_cutting.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py:L5` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/test_demo_mixing.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_mixing.py:L5` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/test_demo_pouring.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_pouring.py:L5` | Invoked from module __main__ block |
| `experiments` | [`main`](experiments/modules/experiments/tool_based_actions/simple_demo/test_demo_wiping.md#main) | `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_wiping.py:L5` | Invoked from module __main__ block |
| `giskardpy` | [`handle_sigint`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#handle_sigint) | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L931` | Invoked from module __main__ block |
| `giskardpy` | [`announce_ready`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#announce_ready) | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L949` | Invoked from module __main__ block |
| `giskardpy` | [`quit_when_requested`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#quit_when_requested) | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L956` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/scripts/ros2-tools/force_torque_filter_node.md#main) | `giskardpy/scripts/ros2-tools/force_torque_filter_node.py:L9` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:L48` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_velocity.py:L41` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:L27` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:L41` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/pr2/pr2_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/pr2/pr2_standalone.py:L27` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/stretch/stretch_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/stretch_standalone.py:L33` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/stretch/stretch_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/stretch_velocity.py:L41` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:L34` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py:L42` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py:L26` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_velocity.py:L41` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py:L18` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:L52` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/tools/interactive_marker.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:L508` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:L67` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:L24` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.md#main) | `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:L49` | Invoked from module __main__ block |
| `giskardpy` | [`main`](giskardpy/modules/giskardpy/ros2_tools/force_torque_filter_node.md#main) | `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L593` | Invoked from module __main__ block |
| `krrood/krrood` | [`demo`](krrood/krrood/modules/pycharm/pyroles-pycharm/sample/roles_demo.md#demo) | `krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L64` | Invoked from module __main__ block |
| `krrood/krrood-development-tools` | [`CommandLine.main`](krrood/krrood-development-tools/modules/krrood/development_tools/command_line.md#commandlinemain) | `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L105` | CLI entry point in pyproject.toml; Invoked from module __main__ block |
| `krrood/krrood-probabilistic-models` | [`main`](krrood/krrood-probabilistic-models/modules/scripts/start_gui.md#main) | `krrood/krrood-probabilistic-models/scripts/start_gui.py:L19` | Invoked from module __main__ block |
| `robokudo` | [`main`](robokudo/modules/robokudo/scripts/main.md#main) | `robokudo/src/robokudo/scripts/main.py:L40` | Invoked from module __main__ block |
| `robokudo` | [`main_cli`](robokudo/modules/robokudo/scripts/query_test_client.md#main_cli) | `robokudo/src/robokudo/scripts/query_test_client.py:L274` | Invoked from module __main__ block |
| `root/cognitive_robot_abstract_machine` | [`main`](root/modules/cognitive_robot_abstract_machine/orm_generation.md#main) | `cognitive_robot_abstract_machine/orm_generation.py:L103` | Invoked from module __main__ block |
| `root/scripts` | [`Installation.from_arguments`](root/modules/scripts/cramployer/installation.md#installationfrom_arguments) | `scripts/cramployer/installation.py:L70` | Invoked from module __main__ block |
| `root/scripts` | [`Installation.install`](root/modules/scripts/cramployer/installation.md#installationinstall) | `scripts/cramployer/installation.py:L132` | Invoked from module __main__ block |
| `root/scripts` | [`DeploymentLauncher.run`](root/modules/scripts/cramployer/launch.md#deploymentlauncherrun) | `scripts/cramployer/launch.py:L72` | Invoked from module __main__ block; Repository utility script entry point |
| `root/scripts` | [`DeploymentSettings.run`](root/modules/scripts/cramployer/settings.md#deploymentsettingsrun) | `scripts/cramployer/settings.py:L141` | Repository utility script entry point |
| `root/scripts` | [`main`](root/modules/scripts/import_distribution_modules.md#main) | `scripts/import_distribution_modules.py:L55` | Invoked from module __main__ block; Repository utility script entry point |
| `root/scripts` | [`main`](root/modules/scripts/regenerate_all_orm.md#main) | `scripts/regenerate_all_orm.py:L15` | Invoked from module __main__ block; Repository utility script entry point |
| `root/scripts` | [`main`](root/modules/scripts/run_library_tests.md#main) | `scripts/run_library_tests.py:L20` | Invoked from module __main__ block; Repository utility script entry point |
| `root/scripts` | [`main`](root/modules/scripts/select_continuous_integration_jobs.md#main) | `scripts/select_continuous_integration_jobs.py:L26` | Invoked from module __main__ block; Repository utility script entry point |
| `root/scripts` | [`main`](root/modules/scripts/sync_version.md#main) | `scripts/sync_version.py:L495` | Invoked from module __main__ block; Repository utility script entry point |
| `semantic_digital_twin` | [`main`](semantic_digital_twin/modules/scripts/benchmark_mesh_decomposers.md#main) | `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:L49` | Invoked from module __main__ block |
| `semantic_digital_twin` | [`save_fetched_world`](semantic_digital_twin/modules/scripts/fetch_and_safe_to_db.md#save_fetched_world) | `semantic_digital_twin/scripts/fetch_and_safe_to_db.py:L19` | Invoked from module __main__ block |
| `semantic_digital_twin` | [`generate_orm`](semantic_digital_twin/modules/scripts/generate_orm.md#generate_orm) | `semantic_digital_twin/scripts/generate_orm.py:L70` | Invoked from module __main__ block |
| `semantic_digital_twin` | [`parse_procthor_files_and_save_to_database`](semantic_digital_twin/modules/scripts/parse_procthor_files_and_save_to_database.md#parse_procthor_files_and_save_to_database) | `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:L135` | Invoked from module __main__ block |
| `semantic_digital_twin` | [`parse_procthor_worlds_and_calculate_containment_ratio`](semantic_digital_twin/modules/scripts/parse_procthor_worlds_and_calculate_containment_ratio.md#parse_procthor_worlds_and_calculate_containment_ratio) | `semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py:L28` | Invoked from module __main__ block |
| `semantic_digital_twin` | [`PartFindingCommandLine.run`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/command_line.md#partfindingcommandlinerun) | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:L97` | CLI entry point in pyproject.toml |

## 5. Top 60 Most-Called Cross-Package APIs (CRAM Backbone)

Deduplicated by `(rel_path, qualname)` (collapsing `@overload` stubs into their runtime definition).

| Rank | Callable | Subpackage | Cross-Pkg | Intra-Pkg | Tests |
|---:|---|---|---:|---:|---:|
| 1 | [`krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix.from_xyz_rpy`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#homogeneoustransformationmatrixfrom_xyz_rpy) | `domain_models/krrood_spatial_math` | 224 | 0 | 578 |
| 2 | [`cramph.node.StatechartNode.context`](cramph/modules/cramph/node.md#statechartnodecontext) | `cramph` | 165 | 10 | 642 |
| 3 | [`semantic_digital_twin.world.World.root`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldroot) | `semantic_digital_twin` | 154 | 110 | 1501 |
| 4 | [`krrood.adapters.json_serializer.from_json`](krrood/krrood-serialization/modules/krrood/adapters/json_serializer.md#from_json) | `krrood/krrood-serialization` | 96 | 29 | 166 |
| 5 | [`krrood.patterns.field_metadata.FieldMetadata.as_dict`](krrood/krrood-core/modules/krrood/patterns/field_metadata.md#fieldmetadataas_dict) | `krrood/krrood-core` | 96 | 5 | 19 |
| 6 | [`krrood.symbolic_math.symbolic_math.SymbolicMathType.to_np`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypeto_np) | `krrood/krrood-symbolic-math` | 90 | 5 | 691 |
| 7 | [`krrood.adapters.json_serializer.to_json`](krrood/krrood-serialization/modules/krrood/adapters/json_serializer.md#to_json) | `krrood/krrood-serialization` | 89 | 27 | 177 |
| 8 | [`krrood.entity_query_language.factories.variable`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#variable) | `krrood/krrood-eql` | 71 | 22 | 1270 |
| 9 | [`semantic_digital_twin.adapters.ros.background_node.get_node`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/background_node.md#get_node) | `semantic_digital_twin` | 60 | 0 | 49 |
| 10 | [`krrood.entity_query_language.factories.a`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#a) | `krrood/krrood-eql` | 55 | 2 | 599 |
| 11 | [`semantic_digital_twin.world.World.modify_world`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldmodify_world) | `semantic_digital_twin` | 49 | 92 | 892 |
| 12 | [`semantic_digital_twin.world.World.get_semantic_annotations_by_type`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_semantic_annotations_by_type) | `semantic_digital_twin` | 47 | 10 | 444 |
| 13 | [`krrood.symbolic_math.symbolic_math.SymbolicMathType.shape`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypeshape) | `krrood/krrood-symbolic-math` | 46 | 28 | 13 |
| 14 | [`krrood.patterns.called_positionally.called_positionally`](krrood/krrood-core/modules/krrood/patterns/called_positionally.md#called_positionally) | `krrood/krrood-core` | 46 | 12 | 37 |
| 15 | [`krrood_spatial_math.spatial_types.Pose.from_xyz_rpy`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#posefrom_xyz_rpy) | `domain_models/krrood_spatial_math` | 45 | 1 | 209 |
| 16 | [`krrood.entity_query_language.factories.entity`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#entity) | `krrood/krrood-eql` | 43 | 13 | 596 |
| 17 | [`krrood_spatial_math.spatial_types.Vector3.Z`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#vector3z) | `domain_models/krrood_spatial_math` | 43 | 3 | 137 |
| 18 | [`krrood.symbolic_math.symbolic_math.SymbolicMathType.casadi_sx`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypecasadi_sx) | `krrood/krrood-symbolic-math` | 40 | 77 | 15 |
| 19 | [`krrood.symbolic_math.symbolic_math.SymbolicMathType.casadi_sx[setter]`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypecasadi_sxsetter) | `krrood/krrood-symbolic-math` | 40 | 77 | 15 |
| 20 | [`cramph.statechart.Statechart.add_node`](cramph/modules/cramph/statechart.md#statechartadd_node) | `cramph` | 40 | 2 | 950 |
| 21 | [`semantic_digital_twin.world.World.transform`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldtransform) | `semantic_digital_twin` | 39 | 23 | 82 |
| 22 | [`krrood.symbolic_math.symbolic_math.if_greater_zero`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#if_greater_zero) | `krrood/krrood-symbolic-math` | 38 | 0 | 3 |
| 23 | [`semantic_digital_twin.world_description.geometry.Color.from_rgba`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#colorfrom_rgba) | `semantic_digital_twin` | 35 | 26 | 42 |
| 24 | [`krrood_spatial_math.spatial_types.Vector3.X`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#vector3x) | `domain_models/krrood_spatial_math` | 35 | 1 | 88 |
| 25 | [`krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`](krrood/krrood-serialization/modules/krrood/adapters/json_serializer.md#subclassjsonserializerto_json) | `krrood/krrood-serialization` | 34 | 14 | 26 |
| 26 | [`krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix.position`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#homogeneoustransformationmatrixposition) | `domain_models/krrood_spatial_math` | 34 | 2 | 397 |
| 27 | [`cramph.context.StatechartContext.require_extension`](cramph/modules/cramph/context.md#statechartcontextrequire_extension) | `cramph` | 34 | 2 | 47 |
| 28 | [`krrood.patterns.caching.memoize`](krrood/krrood-core/modules/krrood/patterns/caching.md#memoize) | `krrood/krrood-core` | 31 | 18 | 12 |
| 29 | [`semantic_digital_twin.world.World.compose_forward_kinematics_expression`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldcompose_forward_kinematics_expression) | `semantic_digital_twin` | 31 | 2 | 13 |
| 30 | [`cramph.node.StatechartNode.world`](cramph/modules/cramph/node.md#statechartnodeworld) | `cramph` | 30 | 0 | 56 |
| 31 | [`semantic_digital_twin.world.World.get_body_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_body_by_name) | `semantic_digital_twin` | 28 | 11 | 269 |
| 32 | [`krrood.symbolic_math.symbolic_math.logic_or`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#logic_or) | `krrood/krrood-symbolic-math` | 28 | 0 | 6 |
| 33 | [`krrood.random_events.interval.SimpleInterval.from_data`](krrood/krrood-random-events/modules/krrood/random_events/interval.md#simpleintervalfrom_data) | `krrood/krrood-random-events` | 27 | 17 | 172 |
| 34 | [`krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix.from_point_rotation_matrix`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#homogeneoustransformationmatrixfrom_point_rotation_matrix) | `domain_models/krrood_spatial_math` | 27 | 4 | 15 |
| 35 | [`krrood_spatial_math.spatial_types.Pose.position`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#poseposition) | `domain_models/krrood_spatial_math` | 27 | 3 | 195 |
| 36 | [`krrood_spatial_math.spatial_types.Pose.homogeneous_matrix`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#posehomogeneous_matrix) | `domain_models/krrood_spatial_math` | 27 | 1 | 12 |
| 37 | [`krrood_spatial_math.spatial_types.Point.x`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#pointx) | `domain_models/krrood_spatial_math` | 26 | 3 | 27 |
| 38 | [`krrood_spatial_math.spatial_types.Point.x[setter]`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#pointxsetter) | `domain_models/krrood_spatial_math` | 26 | 3 | 27 |
| 39 | [`krrood_spatial_math.spatial_types.Point.y`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#pointy) | `domain_models/krrood_spatial_math` | 26 | 3 | 26 |
| 40 | [`krrood_spatial_math.spatial_types.Point.y[setter]`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#pointysetter) | `domain_models/krrood_spatial_math` | 26 | 3 | 26 |
| 41 | [`krrood.symbolic_math.symbolic_math.logic_and`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#logic_and) | `krrood/krrood-symbolic-math` | 26 | 0 | 22 |
| 42 | [`semantic_digital_twin.robots.robot_parts.AbstractRobot.all_arms`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotall_arms) | `semantic_digital_twin` | 25 | 1 | 109 |
| 43 | [`krrood.entity_query_language.query.query.Query.where`](krrood/krrood-eql/modules/krrood/entity_query_language/query/query.md#querywhere) | `krrood/krrood-eql` | 24 | 13 | 515 |
| 44 | [`krrood.symbolic_math.symbolic_math.SymbolicMathType.evaluate`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypeevaluate) | `krrood/krrood-symbolic-math` | 24 | 0 | 37 |
| 45 | [`krrood.entity_query_language.factories.and_`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#and_) | `krrood/krrood-eql` | 23 | 5 | 99 |
| 46 | [`krrood.entity_query_language.factories.not_`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#not_) | `krrood/krrood-eql` | 23 | 2 | 60 |
| 47 | [`krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix.from_xyz_quaternion`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#homogeneoustransformationmatrixfrom_xyz_quaternion) | `domain_models/krrood_spatial_math` | 23 | 1 | 31 |
| 48 | [`krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker.get`](krrood/krrood-serialization/modules/krrood/adapters/deserialized_object_tracker.md#deserializedobjecttrackerget) | `krrood/krrood-serialization` | 23 | 1 | 2 |
| 49 | [`krrood.symbolic_math.symbolic_math.to_sx`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#to_sx) | `krrood/krrood-symbolic-math` | 22 | 84 | 12 |
| 50 | [`krrood.random_events.interval.closed`](krrood/krrood-random-events/modules/krrood/random_events/interval.md#closed) | `krrood/krrood-random-events` | 21 | 8 | 253 |
| 51 | [`krrood.symbolic_math.symbolic_math.Scalar.const_true`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#scalarconst_true) | `krrood/krrood-symbolic-math` | 21 | 3 | 12 |
| 52 | [`krrood.ripple_down_rules.utils.make_set`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#make_set) | `krrood/krrood-rdr` | 20 | 28 | 20 |
| 53 | [`krrood.symbolic_math.symbolic_math.Scalar.const_false`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#scalarconst_false) | `krrood/krrood-symbolic-math` | 20 | 3 | 10 |
| 54 | [`krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker.from_kwargs`](krrood/krrood-serialization/modules/krrood/adapters/deserialized_object_tracker.md#deserializedobjecttrackerfrom_kwargs) | `krrood/krrood-serialization` | 20 | 2 | 9 |
| 55 | [`krrood.random_events.product_algebra.SimpleEvent.from_data`](krrood/krrood-random-events/modules/krrood/random_events/product_algebra.md#simpleeventfrom_data) | `krrood/krrood-random-events` | 19 | 41 | 432 |
| 56 | [`krrood.entity_query_language.factories.an`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#an) | `krrood/krrood-eql` | 19 | 3 | 424 |
| 57 | [`krrood_spatial_math.spatial_types.Vector3.Y`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#vector3y) | `domain_models/krrood_spatial_math` | 19 | 1 | 32 |
| 58 | [`krrood.adapters.keyword_argument.SerializationKeywordArgument.create_kwargs`](krrood/krrood-serialization/modules/krrood/adapters/keyword_argument.md#serializationkeywordargumentcreate_kwargs) | `krrood/krrood-serialization` | 19 | 0 | 82 |
| 59 | [`krrood.entity_query_language.factories.variable_from`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#variable_from) | `krrood/krrood-eql` | 18 | 9 | 194 |
| 60 | [`krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix.rotation_matrix`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#homogeneoustransformationmatrixrotation_matrix) | `domain_models/krrood_spatial_math` | 18 | 2 | 31 |

## 6. Test-Only Functions & Methods (439 total)

These callables are exercised by `test/` but have no static production callers outside their own definition (useful for identifying test-only utilities, legacy helpers, or public library APIs currently only called by tests).

### `coraplex` (9)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`FailureDiagnoser.from_statechart`](coraplex/modules/coraplex/plans/failure_diagnosis/diagnosis.md#failurediagnoserfrom_statechart) | `classmethod` | `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L116` | 14 |
| [`PickUpAction.from_above`](coraplex/modules/coraplex/robot_plans/actions/core/pick_up.md#pickupactionfrom_above) | `classmethod` | `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L141` | 7 |
| [`SearchAction.looking_around`](coraplex/modules/coraplex/robot_plans/actions/composite/searching.md#searchactionlooking_around) | `classmethod` | `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:L74` | 4 |
| [`RobotDemonstrationRosSession.fetch_world`](coraplex/modules/coraplex/demonstrations.md#robotdemonstrationrossessionfetch_world) | `method` | `coraplex/src/coraplex/demonstrations.py:L115` | 3 |
| [`MoveAndOpenAction.from_standing_position`](coraplex/modules/coraplex/robot_plans/actions/composite/transporting.md#moveandopenactionfrom_standing_position) | `classmethod` | `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L335` | 2 |
| [`Location.ground`](coraplex/modules/coraplex/locations/base.md#locationground) | `method` | `coraplex/src/coraplex/locations/base.py:L35` | 1 |
| [`FailureDiagnoser.diagnose_node`](coraplex/modules/coraplex/plans/failure_diagnosis/diagnosis.md#failurediagnoserdiagnose_node) | `method` | `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L239` | 1 |
| [`_make_sine_scan_poses`](coraplex/modules/coraplex/testing.md#_make_sine_scan_poses) | `function` | `coraplex/src/coraplex/testing.py:L144` | 1 |
| [`TrainingEnvironment.generate_episodes`](coraplex/modules/coraplex/training_environments/training_environment.md#trainingenvironmentgenerate_episodes) | `method` | `coraplex/src/coraplex/training_environments/training_environment.py:L121` | 1 |

### `cramph` (26)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`Executor.require_extension`](cramph/modules/cramph/executor.md#executorrequire_extension) | `method` | `cramph/src/cramph/executor.py:L354` | 36 |
| [`StateHistory.get_observation_history_of_node`](cramph/modules/cramph/state_history.md#statehistoryget_observation_history_of_node) | `method` | `cramph/src/cramph/state_history.py:L354` | 25 |
| [`StateHistory.add_observer`](cramph/modules/cramph/state_history.md#statehistoryadd_observer) | `method` | `cramph/src/cramph/state_history.py:L238` | 17 |
| [`CancelStatechart.when_true`](cramph/modules/cramph/node.md#cancelstatechartwhen_true) | `classmethod` | `cramph/src/cramph/node.py:L3293` | 16 |
| [`StatechartNode.is_running`](cramph/modules/cramph/node.md#statechartnodeis_running) | `property` | `cramph/src/cramph/node.py:L2220` | 10 |
| [`EndStatechart.when_failed`](cramph/modules/cramph/node.md#endstatechartwhen_failed) | `classmethod` | `cramph/src/cramph/node.py:L3161` | 10 |
| [`NodeRecordingItsCallbacks.take_callbacks`](cramph/modules/cramph/nodes_for_testing.md#noderecordingitscallbackstake_callbacks) | `method` | `cramph/src/cramph/nodes_for_testing.py:L783` | 8 |
| [`Statechart.get_preceding_node_by_type`](cramph/modules/cramph/statechart.md#statechartget_preceding_node_by_type) | `method` | `cramph/src/cramph/statechart.py:L949` | 7 |
| [`StatechartNode.siblings`](cramph/modules/cramph/node.md#statechartnodesiblings) | `property` | `cramph/src/cramph/node.py:L1219` | 5 |
| [`ControlStructureNode.closest_above`](cramph/modules/cramph/composites.md#controlstructurenodeclosest_above) | `staticmethod` | `cramph/src/cramph/composites.py:L187` | 4 |
| [`EndStatechart.when_false`](cramph/modules/cramph/node.md#endstatechartwhen_false) | `classmethod` | `cramph/src/cramph/node.py:L3174` | 4 |
| [`ThreadPayloadMonitor.compute_observation`](cramph/modules/cramph/node.md#threadpayloadmonitorcompute_observation) | `method` | `cramph/src/cramph/node.py:L3055` | 3 |
| [`StateHistory.remove_observer`](cramph/modules/cramph/state_history.md#statehistoryremove_observer) | `method` | `cramph/src/cramph/state_history.py:L248` | 3 |
| [`StateHistory.nodes_ended_in_latest_item`](cramph/modules/cramph/state_history.md#statehistorynodes_ended_in_latest_item) | `method` | `cramph/src/cramph/state_history.py:L303` | 3 |
| [`StatechartNode.is_leaf`](cramph/modules/cramph/node.md#statechartnodeis_leaf) | `property` | `cramph/src/cramph/node.py:L1212` | 2 |
| [`StatechartNode.left_neighbour`](cramph/modules/cramph/node.md#statechartnodeleft_neighbour) | `property` | `cramph/src/cramph/node.py:L1242` | 2 |
| [`StatechartNode.right_neighbour`](cramph/modules/cramph/node.md#statechartnoderight_neighbour) | `property` | `cramph/src/cramph/node.py:L1251` | 2 |
| [`StatechartNode.is_paused`](cramph/modules/cramph/node.md#statechartnodeis_paused) | `property` | `cramph/src/cramph/node.py:L2227` | 2 |
| [`CompositeNode.remove_child`](cramph/modules/cramph/node.md#compositenoderemove_child) | `method` | `cramph/src/cramph/node.py:L2743` | 2 |
| [`CancelStatechart.when_failed`](cramph/modules/cramph/node.md#cancelstatechartwhen_failed) | `classmethod` | `cramph/src/cramph/node.py:L3311` | 2 |
| [`Statechart.layers`](cramph/modules/cramph/statechart.md#statechartlayers) | `property` | `cramph/src/cramph/statechart.py:L1055` | 2 |
| [`CancelStatechart.when_all_true`](cramph/modules/cramph/node.md#cancelstatechartwhen_all_true) | `classmethod` | `cramph/src/cramph/node.py:L3329` | 1 |
| [`CancelStatechart.when_any_true`](cramph/modules/cramph/node.md#cancelstatechartwhen_any_true) | `classmethod` | `cramph/src/cramph/node.py:L3347` | 1 |
| [`CompositeNodeCuttingOffItsGrandchild.grandchild`](cramph/modules/cramph/nodes_for_testing.md#compositenodecuttingoffitsgrandchildgrandchild) | `property` | `cramph/src/cramph/nodes_for_testing.py:L723` | 1 |
| [`StateHistory.nodes_started_in_latest_item`](cramph/modules/cramph/state_history.md#statehistorynodes_started_in_latest_item) | `method` | `cramph/src/cramph/state_history.py:L292` | 1 |
| [`Statechart.unique_edges`](cramph/modules/cramph/statechart.md#statechartunique_edges) | `property` | `cramph/src/cramph/statechart.py:L422` | 1 |

### `domain_models/krrood_compute_resources` (1)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`PeakTrackingMemory.reset_peak`](domain_models/krrood_compute_resources/modules/krrood_compute_resources/memory.md#peaktrackingmemoryreset_peak) | `abstractmethod` | `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L93` | 1 |

### `domain_models/krrood_spatial_math` (12)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`Vector3.unit_vector`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#vector3unit_vector) | `classmethod` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1737` | 14 |
| [`assert_same_orientation`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/testing/orientation_comparison.md#assert_same_orientation) | `function` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:L51` | 9 |
| [`ScrewAxis.to_displacement`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#screwaxisto_displacement) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3020` | 7 |
| [`assert_same_axis_angle`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/testing/orientation_comparison.md#assert_same_axis_angle) | `function` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:L70` | 6 |
| [`RotationMatrix.z_vector`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#rotationmatrixz_vector) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L865` | 4 |
| [`OrthogonalProjection.projection_line`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#orthogonalprojectionprojection_line) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1597` | 2 |
| [`ScrewAxis.to_twist`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#screwaxisto_twist) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3008` | 2 |
| [`SpatialType.transform`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#spatialtypetransform) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L100` | 1 |
| [`Point3.project_to_plane`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#point3project_to_plane) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1292` | 1 |
| [`Vector3.project_to_cone`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#vector3project_to_cone) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1903` | 1 |
| [`Quaternion.slerp`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#quaternionslerp) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2295` | 1 |
| [`Twist.to_displacement`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#twistto_displacement) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2843` | 1 |

### `domain_models/krrood_synchronization` (1)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`StreamReceiver.forget_divergence_from`](domain_models/krrood_synchronization/modules/krrood_synchronization/stream_participants.md#streamreceiverforget_divergence_from) | `method` | `domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L242` | 2 |

### `experiments` (21)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`ConfidenceModel.fit_from_instances`](experiments/modules/experiments/confidence_aware_eql/confidence_model.md#confidencemodelfit_from_instances) | `classmethod` | `experiments/src/experiments/confidence_aware_eql/confidence_model.py:L196` | 5 |
| [`RelationalCircuitExperimentShelf.parent`](experiments/modules/experiments/shelf_generation_experiments/shelf_schema.md#relationalcircuitexperimentshelfparent) | `property` | `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L471` | 5 |
| [`ConfidenceModel.is_familiar`](experiments/modules/experiments/confidence_aware_eql/confidence_model.md#confidencemodelis_familiar) | `method` | `experiments/src/experiments/confidence_aware_eql/confidence_model.py:L259` | 4 |
| [`generate_familiar_objects`](experiments/modules/experiments/confidence_aware_eql/data_generation.md#generate_familiar_objects) | `function` | `experiments/src/experiments/confidence_aware_eql/data_generation.py:L71` | 4 |
| [`LargeMessageReceiver.check_messages_can_arrive`](experiments/modules/experiments/network_limits.md#largemessagereceivercheck_messages_can_arrive) | `method` | `experiments/src/experiments/network_limits.py:L227` | 4 |
| [`synthetic_mutagenesis_molecules`](experiments/modules/experiments/causal_reasoning/mutagenesis/dataset.md#synthetic_mutagenesis_molecules) | `function` | `experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L153` | 3 |
| [`MutagenesisDoQuery.run`](experiments/modules/experiments/causal_reasoning/mutagenesis/do_query.md#mutagenesisdoqueryrun) | `method` | `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L483` | 3 |
| [`DoQueryAnswer.largest_shift_from_adjusting`](experiments/modules/experiments/causal_reasoning/do_query.md#doqueryanswerlargest_shift_from_adjusting) | `property` | `experiments/src/experiments/causal_reasoning/do_query.py:L71` | 2 |
| [`BranchingAtomCountCausalQuery.run`](experiments/modules/experiments/causal_reasoning/mutagenesis/causal_query.md#branchingatomcountcausalqueryrun) | `method` | `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L150` | 2 |
| [`BranchingAtomCountCausalQuery.classify_by_branching_atom_count_and_indicator_1`](experiments/modules/experiments/causal_reasoning/mutagenesis/causal_query.md#branchingatomcountcausalqueryclassify_by_branching_atom_count_and_indicator_1) | `staticmethod` | `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L275` | 2 |
| [`is_mutagenesis_dataset_reachable`](experiments/modules/experiments/causal_reasoning/mutagenesis/dataset.md#is_mutagenesis_dataset_reachable) | `function` | `experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L72` | 2 |
| [`fetch_mutagenesis_molecules`](experiments/modules/experiments/causal_reasoning/mutagenesis/dataset.md#fetch_mutagenesis_molecules) | `function` | `experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py:L91` | 2 |
| [`question_catalogue`](experiments/modules/experiments/causal_reasoning/mutagenesis/do_query.md#question_catalogue) | `function` | `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:L433` | 2 |
| [`evaluate_with_confidence_guard`](experiments/modules/experiments/confidence_aware_eql/confidence_guard.md#evaluate_with_confidence_guard) | `function` | `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L90` | 2 |
| [`LiveSession.restore_snapshot`](experiments/modules/experiments/live_session/session.md#livesessionrestore_snapshot) | `method` | `experiments/src/experiments/live_session/session.py:L158` | 2 |
| [`LiveSession.replay`](experiments/modules/experiments/live_session/session.md#livesessionreplay) | `method` | `experiments/src/experiments/live_session/session.py:L198` | 2 |
| [`ConfusionMatrix.accuracy`](experiments/modules/experiments/causal_reasoning/mutagenesis/causal_query.md#confusionmatrixaccuracy) | `property` | `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:L103` | 1 |
| [`extract_feature_dataframe`](experiments/modules/experiments/confidence_aware_eql/feature_pipeline.md#extract_feature_dataframe) | `function` | `experiments/src/experiments/confidence_aware_eql/feature_pipeline.py:L51` | 1 |
| [`LiveSession.revert_last_cell`](experiments/modules/experiments/live_session/session.md#livesessionrevert_last_cell) | `method` | `experiments/src/experiments/live_session/session.py:L186` | 1 |
| [`RelationalCircuitExperimentShelfLayerAggregations.total_count`](experiments/modules/experiments/shelf_generation_experiments/shelf_schema_aggregations.md#relationalcircuitexperimentshelflayeraggregationstotal_count) | `method` | `experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:L29` | 1 |
| [`RelationalCircuitExperimentShelfAggregations.layer_count`](experiments/modules/experiments/shelf_generation_experiments/shelf_schema_aggregations.md#relationalcircuitexperimentshelfaggregationslayer_count) | `method` | `experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py:L57` | 1 |

### `giskardpy` (6)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`QPDataExplicit.dense_neq_matrix`](giskardpy/modules/giskardpy/qp/qp_data.md#qpdataexplicitdense_neq_matrix) | `property` | `giskardpy/src/giskardpy/qp/qp_data.py:L120` | 5 |
| [`GiskardClientExecutor.get_result`](giskardpy/modules/giskardpy/middleware/ros2/giskard_client_executor.md#giskardclientexecutorget_result) | `async_method` | `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L338` | 4 |
| [`QPDataExplicit.dense_eq_matrix`](giskardpy/modules/giskardpy/qp/qp_data.md#qpdataexplicitdense_eq_matrix) | `property` | `giskardpy/src/giskardpy/qp/qp_data.py:L113` | 4 |
| [`JointGroupVelocityCommandPublisher.stop`](giskardpy/modules/giskardpy/middleware/ros2/command_publishing.md#jointgroupvelocitycommandpublisherstop) | `method` | `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L486` | 1 |
| [`ClosedLoopRobotInterfaceConfig.sync_robot_part`](giskardpy/modules/giskardpy/middleware/ros2/robot_interface_config.md#closedlooprobotinterfaceconfigsync_robot_part) | `method` | `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L220` | 1 |
| [`ConvergingTask.normalized_error`](giskardpy/modules/giskardpy/motion_statechart/graph_node.md#convergingtasknormalized_error) | `property` | `giskardpy/src/giskardpy/motion_statechart/graph_node.py:L387` | 1 |

### `krrood/krrood-code-generation` (3)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`FunctionCaseGenerator.generate`](krrood/krrood-code-generation/modules/krrood/code_generation/function_case.md#functioncasegeneratorgenerate) | `method` | `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L138` | 9 |
| [`ModuleRenderer.from_dataclasses`](krrood/krrood-code-generation/modules/krrood/code_generation/module_generation.md#modulerendererfrom_dataclasses) | `classmethod` | `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L88` | 1 |
| [`ModuleRenderer.write_to_file`](krrood/krrood-code-generation/modules/krrood/code_generation/module_generation.md#modulerendererwrite_to_file) | `method` | `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L98` | 1 |

### `krrood/krrood-core` (5)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`extract_imports_from`](krrood/krrood-core/modules/krrood/source_analysis/source_extraction.md#extract_imports_from) | `function` | `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L105` | 14 |
| [`Role.has_role`](krrood/krrood-core/modules/krrood/patterns/role.md#rolehas_role) | `classmethod` | `krrood/krrood-core/src/krrood/patterns/role.py:L226` | 9 |
| [`WrappedClass.factory_methods`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#wrappedclassfactory_methods) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L411` | 3 |
| [`SubClassSafeGeneric._substitutions_bind_a_concrete_type`](krrood/krrood-core/modules/krrood/patterns/subclass_safe_generic.md#subclasssafegeneric_substitutions_bind_a_concrete_type) | `staticmethod` | `krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py:L175` | 3 |
| [`factory_method`](krrood/krrood-core/modules/krrood/class_diagrams/method_classifier.md#factory_method) | `function` | `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L68` | 2 |

### `krrood/krrood-development-tools` (3)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`ClassNamedDeclaration.source_path`](krrood/krrood-development-tools/modules/krrood/development_tools/agents/rule.md#classnameddeclarationsource_path) | `classproperty` | `krrood/krrood-development-tools/src/krrood/development_tools/agents/rule.py:L126` | 4 |
| [`CoreBoundary.core_modules`](krrood/krrood-development-tools/modules/krrood/development_tools/agents/core_boundary.md#coreboundarycore_modules) | `cached_property` | `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L212` | 3 |
| [`LibraryTests.run`](krrood/krrood-development-tools/modules/krrood/development_tools/continuous_integration_jobs.md#librarytestsrun) | `method` | `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L292` | 2 |

### `krrood/krrood-eql` (64)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`Match.from_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#matchfrom_) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L841` | 114 |
| [`the[overload]`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#theoverload) | `overload` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L520` | 53 |
| [`the[overload]`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#theoverload) | `overload` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L528` | 53 |
| [`the[overload]`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#theoverload) | `overload` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L536` | 53 |
| [`the[overload]`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#theoverload) | `overload` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L544` | 53 |
| [`the`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#the) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L551` | 53 |
| [`flat_variable`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#flat_variable) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L249` | 50 |
| [`average`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#average) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L775` | 41 |
| [`explain_inference`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#explain_inference) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L727` | 39 |
| [`deduced_variable`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#deduced_variable) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L175` | 37 |
| [`sum`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#sum) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L752` | 35 |
| [`probability_of`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#probability_of) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1222` | 25 |
| [`SufficientConditionSet.evaluate_against`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/backward_inference.md#sufficientconditionsetevaluate_against) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L53` | 23 |
| [`get_conclusion_sufficient_conditions_from_a_rule_tree`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/backward_inference.md#get_conclusion_sufficient_conditions_from_a_rule_tree) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L274` | 19 |
| [`VerbalizationPipeline.html`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/pipeline.md#verbalizationpipelinehtml) | `classmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L263` | 15 |
| [`Match._find_assigned_variable_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#match_find_assigned_variable_) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L557` | 13 |
| [`AutoAPIResolver.resolve`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/source_link_resolver.md#autoapiresolverresolve) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L51` | 12 |
| [`InferenceExplanation.condition_graph`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationcondition_graph) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L389` | 11 |
| [`InferenceExplanation.as_string`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationas_string) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L407` | 9 |
| [`get_false_statements`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#get_false_statements) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L861` | 9 |
| [`get_true_statements`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#get_true_statements) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L876` | 9 |
| [`distribution_of`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#distribution_of) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L1197` | 9 |
| [`ConclusionSufficientConditionSets.is_satisfiable`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/backward_inference.md#conclusionsufficientconditionsetsis_satisfiable) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L95` | 8 |
| [`QueryGraph.visualize`](krrood/krrood-eql/modules/krrood/entity_query_language/query_graph.md#querygraphvisualize) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:L148` | 7 |
| [`InferenceExplanation.get_conditions_that_relate_variables_of_types`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationget_conditions_that_relate_variables_of_types) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L626` | 5 |
| [`evaluate_condition`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#evaluate_condition) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L891` | 5 |
| [`CornerCaseStore.get_corner_case_for_node`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/corner_case.md#cornercasestoreget_corner_case_for_node) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L54` | 5 |
| [`get_definition_scope`](krrood/krrood-eql/modules/krrood/entity_query_language/scope.md#get_definition_scope) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L148` | 5 |
| [`first_order_form`](krrood/krrood-eql/modules/krrood/entity_query_language/testing/result_verification.md#first_order_form) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L49` | 5 |
| [`AutoAPIResolver.for_in_site_docs`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/source_link_resolver.md#autoapiresolverfor_in_site_docs) | `classmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L89` | 5 |
| [`InferenceExplanation.get_conditions_that_relate_the_variables_of_type`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationget_conditions_that_relate_the_variables_of_type) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L592` | 4 |
| [`case_when`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#case_when) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L644` | 4 |
| [`Query._result_stages_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/query.md#query_result_stages_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L808` | 4 |
| [`CornerCaseKnowledgeResolver.resolve`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/condition_resolver.md#cornercaseknowledgeresolverresolve) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L170` | 4 |
| [`CornerCaseStore.record_corner_case`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/corner_case.md#cornercasestorerecord_corner_case) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L45` | 4 |
| [`has_pair`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/microplanning/coordination.md#has_pair) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L440` | 4 |
| [`VerbalizationPipeline.display`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/pipeline.md#verbalizationpipelinedisplay) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L181` | 4 |
| [`VerbalizationPipeline.ansi`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/pipeline.md#verbalizationpipelineansi) | `classmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:L230` | 4 |
| [`InferenceExplanation.get_satisfied_conditions_as_string`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationget_satisfied_conditions_as_string) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L346` | 3 |
| [`InferenceExplanation.frame_count`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationframe_count) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L447` | 3 |
| [`InferenceExplanation.root_frame_in`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationroot_frame_in) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L488` | 3 |
| [`TargetSufficientConditionsBasedResolver.resolve`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/condition_resolver.md#targetsufficientconditionsbasedresolverresolve) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L107` | 3 |
| [`ChainConditionResolver.resolve`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/condition_resolver.md#chainconditionresolverresolve) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L213` | 3 |
| [`attach_definition_scope`](krrood/krrood-eql/modules/krrood/entity_query_language/scope.md#attach_definition_scope) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L129` | 3 |
| [`realize_subtree`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/realization.md#realize_subtree) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:L88` | 3 |
| [`AutoAPIResolver.for_package`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/source_link_resolver.md#autoapiresolverfor_package) | `classmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_link_resolver.py:L110` | 3 |
| [`SymbolicExpression._subtree_expressions_with_ids_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/base_expressions.md#symbolicexpression_subtree_expressions_with_ids_) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1026` | 2 |
| [`InferenceExplanation.triggering_classes`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationtriggering_classes) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L463` | 2 |
| [`InferenceExplanation.triggering_functions`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationtriggering_functions) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L475` | 2 |
| [`InferenceExplanation.get_values_of_variable_nodes_of_given_type`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationget_values_of_variable_nodes_of_given_type) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L519` | 2 |
| [`mode`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#mode) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L693` | 2 |
| [`multimode`](krrood/krrood-eql/modules/krrood/entity_query_language/factories.md#multimode) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:L713` | 2 |
| [`ChainConditionResolver.backward_inference_default`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/condition_resolver.md#chainconditionresolverbackward_inference_default) | `classmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L246` | 2 |
| [`RippleDownRulesMatchParser.filtered_cases`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/underspecified.md#rippledownrulesmatchparserfiltered_cases) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L103` | 2 |
| [`plural`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/morphology.md#plural) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L12` | 2 |
| [`InferenceExplanation.is_triggered_from_method`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationis_triggered_from_method) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L453` | 1 |
| [`InferenceExplanation.get_satisfied_comparator_conditions`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationget_satisfied_comparator_conditions) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L562` | 1 |
| [`InferenceExplanation.get_satisfied_comparator_conditions_between_attributes`](krrood/krrood-eql/modules/krrood/entity_query_language/explanation/explanation.md#inferenceexplanationget_satisfied_comparator_conditions_between_attributes) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:L574` | 1 |
| [`BackwardInferenceIndex.invalidate`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/backward_inference.md#backwardinferenceindexinvalidate) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L240` | 1 |
| [`CornerCaseStore.from_ordered_cases`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/corner_case.md#cornercasestorefrom_ordered_cases) | `classmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:L87` | 1 |
| [`RippleDownRulesMatchParser.target_attribute_name`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/underspecified.md#rippledownrulesmatchparsertarget_attribute_name) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L97` | 1 |
| [`regenerate_verbalization_results`](krrood/krrood-eql/modules/krrood/entity_query_language/testing/result_generation.md#regenerate_verbalization_results) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L160` | 1 |
| [`VerbalizationResultsOfPackage.assert_results_cover_every_callable`](krrood/krrood-eql/modules/krrood/entity_query_language/testing/result_verification.md#verbalizationresultsofpackageassert_results_cover_every_callable) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L154` | 1 |
| [`VerbalizationResultsOfPackage.assert_declared_results_render_as_stated`](krrood/krrood-eql/modules/krrood/entity_query_language/testing/result_verification.md#verbalizationresultsofpackageassert_declared_results_render_as_stated) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:L174` | 1 |

### `krrood/krrood-ontomatic` (5)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`RDFOntologyExtractor.extract`](krrood/krrood-ontomatic/modules/krrood/ontomatic/ontology_to_python/extraction.md#rdfontologyextractorextract) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/extraction.py:L327` | 33 |
| [`PropertyDescriptor.from_eql_attribute`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/property_descriptor.md#propertydescriptorfrom_eql_attribute) | `classmethod` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L211` | 14 |
| [`PropertyDescriptorRelation.find_relation_for_triple`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/property_descriptor_relation.md#propertydescriptorrelationfind_relation_for_triple) | `classmethod` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L559` | 13 |
| [`PropertyDescriptorRelation.explain`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/property_descriptor_relation.md#propertydescriptorrelationexplain) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:L535` | 2 |
| [`OntologyInfo.base_class_name`](krrood/krrood-ontomatic/modules/krrood/ontomatic/ontology_to_python/ontology_info.md#ontologyinfobase_class_name) | `cached_property` | `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L366` | 1 |

### `krrood/krrood-ormatic` (1)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`StoredObjectBackfill.backfill`](krrood/krrood-ormatic/modules/krrood/ormatic/stored_object_backfill.md#storedobjectbackfillbackfill) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L194` | 4 |

### `krrood/krrood-planning` (4)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`State.add_facts`](krrood/krrood-planning/modules/krrood/planning/state.md#stateadd_facts) | `method` | `krrood/krrood-planning/src/krrood/planning/state.py:L117` | 50 |
| [`State.apply_action`](krrood/krrood-planning/modules/krrood/planning/state.md#stateapply_action) | `method` | `krrood/krrood-planning/src/krrood/planning/state.py:L169` | 22 |
| [`AssertiveKnowledgeAction.applicable_actions`](krrood/krrood-planning/modules/krrood/planning/assertive_knowledge_action.md#assertiveknowledgeactionapplicable_actions) | `classmethod` | `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:L91` | 7 |
| [`Fact.ground_term`](krrood/krrood-planning/modules/krrood/planning/fact.md#factground_term) | `property` | `krrood/krrood-planning/src/krrood/planning/fact.py:L105` | 4 |

### `krrood/krrood-probabilistic` (12)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`ProbabilisticBackend.rank_causes`](krrood/krrood-probabilistic/modules/krrood/parametrization/probabilistic_backend.md#probabilisticbackendrank_causes) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L791` | 15 |
| [`DatabaseTrialStore.stored_trials`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/database.md#databasetrialstorestored_trials) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L77` | 10 |
| [`TrialCampaign.run`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/campaigns.md#trialcampaignrun) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L122` | 9 |
| [`AggregationStatistic.apply_mapping`](krrood/krrood-probabilistic/modules/krrood/parametrization/feature_extraction/aggregations.md#aggregationstatisticapply_mapping) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:L246` | 5 |
| [`ProbabilisticBackend.interventional_range`](krrood/krrood-probabilistic/modules/krrood/parametrization/probabilistic_backend.md#probabilisticbackendinterventional_range) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L513` | 3 |
| [`ParameterSpace.conditions_within`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/parameter_spaces.md#parameterspaceconditions_within) | `staticmethod` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L138` | 3 |
| [`ProbabilisticBackend.compute_log_likelihood`](krrood/krrood-probabilistic/modules/krrood/parametrization/probabilistic_backend.md#probabilisticbackendcompute_log_likelihood) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L231` | 2 |
| [`TrialModel.causal_backend`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/models.md#trialmodelcausal_backend) | `cached_property` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L199` | 2 |
| [`TrialModel.registry_near_successes`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/models.md#trialmodelregistry_near_successes) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/models.py:L210` | 2 |
| [`StartingStateRecipe.reach_and_store`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/starting_states.md#startingstaterecipereach_and_store) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L93` | 2 |
| [`ParameterSpace.adopted_values`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/parameter_spaces.md#parameterspaceadopted_values) | `method` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:L91` | 1 |
| [`InformedField.current_default`](krrood/krrood-probabilistic/modules/krrood/parametrization/trials/records.md#informedfieldcurrent_default) | `property` | `krrood/krrood-probabilistic/src/krrood/parametrization/trials/records.py:L56` | 1 |

### `krrood/krrood-probabilistic-models` (70)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`RelationalCausalCircuit.ground`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/relational/causal.md#relationalcausalcircuitground) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:L99` | 66 |
| [`MarkovChainDistributionTemplate.ground`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.md#markovchaindistributiontemplateground) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L78` | 61 |
| [`ProgressiveProbabilisticCircuit.add_column`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.md#progressiveprobabilisticcircuitadd_column) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L181` | 51 |
| [`ProbabilisticCircuit.is_valid`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitis_valid) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1183` | 23 |
| [`BayesianNetwork.is_valid`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/bayesian_network/bayesian_network.md#bayesiannetworkis_valid) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L101` | 22 |
| [`UniformDistribution.sample`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionsample) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L65` | 20 |
| [`ProgressiveExpectationMaximization.learn`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.md#progressiveexpectationmaximizationlearn) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:L56` | 20 |
| [`MultivariateGaussianDistribution.product_with_gaussian_likelihood`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/multivariate_gaussian.md#multivariategaussiandistributionproduct_with_gaussian_likelihood) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L392` | 8 |
| [`MonteCarloEstimator.total_variation_distance`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/monte_carlo_estimator.md#montecarloestimatortotal_variation_distance) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py:L31` | 8 |
| [`ProbabilityTable.dense_probabilities`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#probabilitytabledense_probabilities) | `abstractmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L188` | 8 |
| [`DenseProbabilityTable.dense_probabilities`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#denseprobabilitytabledense_probabilities) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L444` | 8 |
| [`SparseProbabilityTable.dense_probabilities`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#sparseprobabilitytabledense_probabilities) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L626` | 8 |
| [`LayeredProbabilisticCircuit.validate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.md#layeredprobabilisticcircuitvalidate) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L217` | 8 |
| [`ProbabilisticModel.variance`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_model.md#probabilisticmodelvariance) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L321` | 8 |
| [`GraphEdge.partially_directed_edge`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/graph.md#graphedgepartially_directed_edge) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L244` | 7 |
| [`MultivariateGaussianDistribution.covariance_between`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/multivariate_gaussian.md#multivariategaussiandistributioncovariance_between) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L228` | 7 |
| [`PartLearningMethods.from_methods_and_default`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.md#partlearningmethodsfrom_methods_and_default) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/part_learning_methods.py:L47` | 7 |
| [`ProbabilisticCircuit.is_decomposable`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitis_decomposable) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1883` | 7 |
| [`CausalCircuit.diagnose_failure`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.md#causalcircuitdiagnose_failure) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L991` | 6 |
| [`SampleRowsOfNode.rows`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.md#samplerowsofnoderows) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L47` | 6 |
| [`GraphEdge.nondirected_edge`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/graph.md#graphedgenondirected_edge) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L255` | 5 |
| [`UniformDistribution.moment`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionmoment) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L80` | 5 |
| [`MiniBatches.batches_of_epoch`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/parameters/training_schedule.md#minibatchesbatches_of_epoch) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L332` | 5 |
| [`ShallowProbabilisticCircuit.from_probabilistic_circuit`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#shallowprobabilisticcircuitfrom_probabilistic_circuit) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2259` | 5 |
| [`ShallowProbabilisticCircuit.total_variation_distance`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#shallowprobabilisticcircuittotal_variation_distance) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2338` | 5 |
| [`BayesianNetwork.as_probabilistic_circuit`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/bayesian_network/bayesian_network.md#bayesiannetworkas_probabilistic_circuit) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L167` | 4 |
| [`LayeredProbabilisticCircuit.store_discrete_probabilities_as`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.md#layeredprobabilisticcircuitstore_discrete_probabilities_as) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L285` | 4 |
| [`Truncation.impossible`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/query_results.md#truncationimpossible) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L122` | 4 |
| [`GraphEdge.bidirected_edge`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/graph.md#graphedgebidirected_edge) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L234` | 3 |
| [`ExampleToPartCheck.dependences`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/relational_checks.md#exampletopartcheckdependences) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:L235` | 3 |
| [`CrossEntropy.from_predicted_variable`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.md#crossentropyfrom_predicted_variable) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L86` | 3 |
| [`InductionStep.left_connecting_point`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/nyga_induction.md#inductionstepleft_connecting_point) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L98` | 3 |
| [`RegionGraph.regions`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/region_graph/region_graph.md#regiongraphregions) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L217` | 3 |
| [`RegionGraph.partition_nodes`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/region_graph/region_graph.md#regiongraphpartition_nodes) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:L225` | 3 |
| [`MarginalDeterminismTreeNode.find_node_for_variable`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.md#marginaldeterminismtreenodefind_node_for_variable) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:L87` | 3 |
| [`Conditioning.impossible`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/query_results.md#conditioningimpossible) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L164` | 3 |
| [`ConvertedCircuit.node_of`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.md#convertedcircuitnode_of) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L351` | 2 |
| [`GraphEdge.undirected_edge`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/graph.md#graphedgeundirected_edge) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/graph.py:L225` | 2 |
| [`IdentifiedEffect.candidate_adjustments`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/identification.md#identifiedeffectcandidate_adjustments) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L235` | 2 |
| [`UnidentifiedEffect.candidate_adjustments`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/identification.md#unidentifiedeffectcandidate_adjustments) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L332` | 2 |
| [`Covariance.variances`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/multivariate_gaussian.md#covariancevariances) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L107` | 2 |
| [`UniformDistribution.plot`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionplot) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L174` | 2 |
| [`InductionStep.right_connecting_point`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/nyga_induction.md#inductionstepright_connecting_point) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L104` | 2 |
| [`SumUnit.is_normalized`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#sumunitis_normalized) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L888` | 2 |
| [`SampleRowsOfNode.add`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.md#samplerowsofnodeadd) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L36` | 2 |
| [`Layer.all_layers_with_depth`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.md#layerall_layers_with_depth) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L173` | 2 |
| [`DiscreteLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.md#discretelayerconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L400` | 2 |
| [`GaussianLayer.trains_without_host_copies`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.md#gaussianlayertrains_without_host_copies) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L170` | 2 |
| [`GaussianLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.md#gaussianlayerconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L255` | 2 |
| [`ConditionalProbabilityTable.to_tabulate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/bayesian_network/bayesian_network.md#conditionalprobabilitytableto_tabulate) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L257` | 1 |
| [`Discretizer.fit`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/discretization.md#discretizerfit) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L51` | 1 |
| [`Discretizer.transform`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/discretization.md#discretizertransform) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L94` | 1 |
| [`PartiallyIdentifiedEffect.candidate_adjustments`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/identification.md#partiallyidentifiedeffectcandidate_adjustments) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L263` | 1 |
| [`SymbolicDistribution.fit_from_indices`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/distributions.md#symbolicdistributionfit_from_indices) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L555` | 1 |
| [`MultinomialDistribution.to_tabulate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/multinomial.md#multinomialdistributionto_tabulate) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L142` | 1 |
| [`UniformDistribution.log_likelihood_without_bounds_check`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionlog_likelihood_without_bounds_check) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L51` | 1 |
| [`CircuitParameterLearning.device_memory`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.md#circuitparameterlearningdevice_memory) | `abstractmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L115` | 1 |
| [`JaxCircuitParameterLearning.device_memory`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.md#jaxcircuitparameterlearningdevice_memory) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L131` | 1 |
| [`TorchCircuitParameterLearning.device_memory`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.md#torchcircuitparameterlearningdevice_memory) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L81` | 1 |
| [`NygaInduction.from_uniform_mixture`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/nyga_induction.md#nygainductionfrom_uniform_mixture) | `staticmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:L563` | 1 |
| [`ProbabilisticCircuit.plot_structure`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitplot_structure) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2101` | 1 |
| [`UnivariateDiscreteLeaf.from_mixture`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#univariatediscreteleaffrom_mixture) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2448` | 1 |
| [`SparseEntries.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.md#sparseentriesconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L170` | 1 |
| [`DiscreteLayer.stored_as`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.md#discretelayerstored_as) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L298` | 1 |
| [`HasLocationAndScale.copy_with_parameters`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.md#haslocationandscalecopy_with_parameters) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L83` | 1 |
| [`SparseProbabilityTable.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#sparseprobabilitytableconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L649` | 1 |
| [`AbstractPosterior.impossible`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/query_results.md#abstractposteriorimpossible) | `abstract_classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/query_results.py:L101` | 1 |
| [`UniformDistribution.moment.<locals>.evaluate_integral_at`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionmomentlocalsevaluate_integral_at) | `nested_function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L85` | 0 |
| [`ProbabilisticCircuit.plot_structure.<locals>.node_labels`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitplot_structurelocalsnode_labels) | `nested_function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2136` | 0 |
| [`ProbabilisticCircuit.plot_structure.<locals>.edge_labels`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitplot_structurelocalsedge_labels) | `nested_function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2146` | 0 |

### `krrood/krrood-random-events` (3)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`open`](krrood/krrood-random-events/modules/krrood/random_events/interval.md#open) | `function` | `krrood/krrood-random-events/src/krrood/random_events/interval.py:L269` | 14 |
| [`open_closed`](krrood/krrood-random-events/modules/krrood/random_events/interval.md#open_closed) | `function` | `krrood/krrood-random-events/src/krrood/random_events/interval.py:L291` | 9 |
| [`Interval.contained_integers`](krrood/krrood-random-events/modules/krrood/random_events/interval.md#intervalcontained_integers) | `method` | `krrood/krrood-random-events/src/krrood/random_events/interval.py:L261` | 1 |

### `krrood/krrood-rdr` (6)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`RippleDownRules.fit`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#rippledownrulesfit) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L342` | 13 |
| [`RippleDownRules.load`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#rippledownrulesload) | `classmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L279` | 6 |
| [`generate_object_graph`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/object_diagram.md#generate_object_graph) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/object_diagram.py:L45` | 2 |
| [`CustomInteractiveShell.run_cell`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md#custominteractiveshellrun_cell) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L125` | 1 |
| [`TemplateFileCreator.load`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/template_file_creator.md#templatefilecreatorload) | `staticmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L350` | 1 |
| [`flatten_list`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#flatten_list) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L766` | 1 |

### `krrood/krrood-rustworkx-utils` (1)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`RWXNode.visualize`](krrood/krrood-rustworkx-utils/modules/krrood/rustworkx_utils/rxnode.md#rwxnodevisualize) | `method` | `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L115` | 1 |

### `krrood/krrood-serialization` (1)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`SubclassJSONSerializer.update_from_json_diff`](krrood/krrood-serialization/modules/krrood/adapters/json_serializer.md#subclassjsonserializerupdate_from_json_diff) | `method` | `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:L216` | 3 |

### `krrood/krrood-symbolic-math` (11)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`create_float_variables`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#create_float_variables) | `function` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2176` | 15 |
| [`CompiledFunction.call_with_kwargs`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#compiledfunctioncall_with_kwargs) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L436` | 7 |
| [`Scalar.is_constant_unknown`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#scalaris_constant_unknown) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1138` | 6 |
| [`SymbolicMathType.pretty_str`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypepretty_str) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L587` | 2 |
| [`SymbolicMathType.equivalent`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypeequivalent) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L781` | 2 |
| [`SymbolicMathType.jacobian_dot`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypejacobian_dot) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L827` | 1 |
| [`SymbolicMathType.jacobian_ddot`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypejacobian_ddot) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L855` | 1 |
| [`FloatVariable.create_with_resolver`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#floatvariablecreate_with_resolver) | `classmethod` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1470` | 1 |
| [`Matrix.sum_row`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#matrixsum_row) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1950` | 1 |
| [`Matrix.sum_column`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#matrixsum_column) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1956` | 1 |
| [`if_less_eq_cases`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#if_less_eq_cases) | `function` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2890` | 1 |

### `physics_simulators` (2)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`BaseSimulator.callbacks`](physics_simulators/modules/physics_simulators/base_simulator.md#basesimulatorcallbacks) | `property` | `physics_simulators/src/physics_simulators/base_simulator.py:L273` | 52 |
| [`MujocoSimulator.offscreen_rendering_available`](physics_simulators/modules/physics_simulators/mujoco_simulator.md#mujocosimulatoroffscreen_rendering_available) | `classmethod` | `physics_simulators/src/physics_simulators/mujoco_simulator.py:L1599` | 4 |

### `robokudo` (49)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`Pipeline.get_cas`](robokudo/modules/robokudo/pipeline.md#pipelineget_cas) | `method` | `robokudo/src/robokudo/pipeline.py:L124` | 14 |
| [`compute_direction_vector_angle`](robokudo/modules/robokudo/utils/math_helper.md#compute_direction_vector_angle) | `function` | `robokudo/src/robokudo/utils/math_helper.py:L232` | 12 |
| [`intersecting_cuboids`](robokudo/modules/robokudo/utils/math_helper.md#intersecting_cuboids) | `function` | `robokudo/src/robokudo/utils/math_helper.py:L255` | 12 |
| [`RayTracingContextResolver.resolve`](robokudo/modules/robokudo/io/ray_tracing_context.md#raytracingcontextresolverresolve) | `method` | `robokudo/src/robokudo/io/ray_tracing_context.py:L72` | 6 |
| [`find_children_with_name`](robokudo/modules/robokudo/utils/tree.md#find_children_with_name) | `function` | `robokudo/src/robokudo/utils/tree.py:L87` | 6 |
| [`intersecting_spheres`](robokudo/modules/robokudo/utils/math_helper.md#intersecting_spheres) | `function` | `robokudo/src/robokudo/utils/math_helper.py:L69` | 5 |
| [`non_max_suppression_`](robokudo/modules/robokudo/utils/non_maxima_suppression.md#non_max_suppression_) | `function` | `robokudo/src/robokudo/utils/non_maxima_suppression.py:L50` | 5 |
| [`class_based_nms`](robokudo/modules/robokudo/utils/non_maxima_suppression.md#class_based_nms) | `function` | `robokudo/src/robokudo/utils/non_maxima_suppression.py:L95` | 5 |
| [`PerceptionFrameContext.replace_perception_frame`](robokudo/modules/robokudo/statechart/perception_frame_context.md#perceptionframecontextreplace_perception_frame) | `method` | `robokudo/src/robokudo/statechart/perception_frame_context.py:L40` | 4 |
| [`CameraObservation.field_of_view`](robokudo/modules/robokudo/types/camera.md#cameraobservationfield_of_view) | `property` | `robokudo/src/robokudo/types/camera.py:L113` | 4 |
| [`DynamicCompactFormatter.format`](robokudo/modules/robokudo/utils/logging_configuration.md#dynamiccompactformatterformat) | `method` | `robokudo/src/robokudo/utils/logging_configuration.py:L52` | 4 |
| [`behavior_iterate_except_type`](robokudo/modules/robokudo/utils/tree.md#behavior_iterate_except_type) | `function` | `robokudo/src/robokudo/utils/tree.py:L31` | 4 |
| [`PoseAnnotationToStampedPoseAnnotationConverter.can_convert`](robokudo/modules/robokudo/utils/annotation_conversion.md#poseannotationtostampedposeannotationconvertercan_convert) | `method` | `robokudo/src/robokudo/utils/annotation_conversion.py:L132` | 3 |
| [`PositionAnnotationToStampedPoseAnnotationConverter.can_convert`](robokudo/modules/robokudo/utils/annotation_conversion.md#positionannotationtostampedposeannotationconvertercan_convert) | `method` | `robokudo/src/robokudo/utils/annotation_conversion.py:L159` | 3 |
| [`get_color_image`](robokudo/modules/robokudo/utils/annotator_helper.md#get_color_image) | `function` | `robokudo/src/robokudo/utils/annotator_helper.py:L227` | 3 |
| [`crop_image_roi`](robokudo/modules/robokudo/utils/cv_helper.md#crop_image_roi) | `function` | `robokudo/src/robokudo/utils/cv_helper.py:L55` | 3 |
| [`get_pose_from_transform_matrix`](robokudo/modules/robokudo/utils/transform.md#get_pose_from_transform_matrix) | `function` | `robokudo/src/robokudo/utils/transform.py:L36` | 3 |
| [`get_transform_matrix_from_pose`](robokudo/modules/robokudo/utils/transform.md#get_transform_matrix_from_pose) | `function` | `robokudo/src/robokudo/utils/transform.py:L61` | 3 |
| [`get_scoped_name`](robokudo/modules/robokudo/utils/tree.md#get_scoped_name) | `function` | `robokudo/src/robokudo/utils/tree.py:L138` | 3 |
| [`RosCameraModelAdapter.to_camera_info`](robokudo/modules/robokudo/io/camera_model_adapters.md#roscameramodeladapterto_camera_info) | `staticmethod` | `robokudo/src/robokudo/io/camera_model_adapters.py:L79` | 2 |
| [`transform_pose_from_world_to_camera`](robokudo/modules/robokudo/utils/annotator_helper.md#transform_pose_from_world_to_camera) | `function` | `robokudo/src/robokudo/utils/annotator_helper.py:L74` | 2 |
| [`pinhole_camera_parameters_from_horizontal_field_of_view`](robokudo/modules/robokudo/utils/camera_model.md#pinhole_camera_parameters_from_horizontal_field_of_view) | `function` | `robokudo/src/robokudo/utils/camera_model.py:L48` | 2 |
| [`publish_variables`](robokudo/modules/robokudo/utils/decorators.md#publish_variables) | `function` | `robokudo/src/robokudo/utils/decorators.py:L87` | 2 |
| [`does_line_intersect_sphere`](robokudo/modules/robokudo/utils/math_helper.md#does_line_intersect_sphere) | `function` | `robokudo/src/robokudo/utils/math_helper.py:L193` | 2 |
| [`ModuleLoader.load_annotator`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderload_annotator) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L167` | 2 |
| [`ModuleLoader.load_camera_config`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderload_camera_config) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L184` | 2 |
| [`ModuleLoader.load_io`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderload_io) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L211` | 2 |
| [`ModuleLoader.load_tree_components`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderload_tree_components) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L248` | 2 |
| [`ModuleLoader.load_types`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderload_types) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L265` | 2 |
| [`ModuleLoader.load_utils`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderload_utils) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L279` | 2 |
| [`create_line_for_visualization`](robokudo/modules/robokudo/utils/o3d_helper.md#create_line_for_visualization) | `function` | `robokudo/src/robokudo/utils/o3d_helper.py:L361` | 2 |
| [`create_sphere_from_translation`](robokudo/modules/robokudo/utils/o3d_helper.md#create_sphere_from_translation) | `function` | `robokudo/src/robokudo/utils/o3d_helper.py:L383` | 2 |
| [`get_rotation_matrix_from_direction_vector`](robokudo/modules/robokudo/utils/transform.md#get_rotation_matrix_from_direction_vector) | `function` | `robokudo/src/robokudo/utils/transform.py:L311` | 2 |
| [`Worker.start`](robokudo/modules/robokudo/annotators/core.md#workerstart) | `method` | `robokudo/src/robokudo/annotators/core.py:L475` | 1 |
| [`CAS.ground_truth_world_ref`](robokudo/modules/robokudo/cas.md#casground_truth_world_ref) | `property` | `robokudo/src/robokudo/cas.py:L265` | 1 |
| [`main`](robokudo/modules/robokudo/scripts/query_test_client.md#main) | `function` | `robokudo/src/robokudo/scripts/query_test_client.py:L308` | 1 |
| [`Rect.as_tuple`](robokudo/modules/robokudo/types/cv.md#rectas_tuple) | `method` | `robokudo/src/robokudo/types/cv.py:L100` | 1 |
| [`scale_camera_intrinsics`](robokudo/modules/robokudo/utils/annotator_helper.md#scale_camera_intrinsics) | `function` | `robokudo/src/robokudo/utils/annotator_helper.py:L205` | 1 |
| [`get_hsv_for_rgb_color`](robokudo/modules/robokudo/utils/cv_helper.md#get_hsv_for_rgb_color) | `function` | `robokudo/src/robokudo/utils/cv_helper.py:L104` | 1 |
| [`get_hsv_for_bgr_color`](robokudo/modules/robokudo/utils/cv_helper.md#get_hsv_for_bgr_color) | `function` | `robokudo/src/robokudo/utils/cv_helper.py:L114` | 1 |
| [`draw_rectangle_around_center`](robokudo/modules/robokudo/utils/cv_helper.md#draw_rectangle_around_center) | `function` | `robokudo/src/robokudo/utils/cv_helper.py:L124` | 1 |
| [`sanity_checks_bounding_rects`](robokudo/modules/robokudo/utils/cv_helper.md#sanity_checks_bounding_rects) | `function` | `robokudo/src/robokudo/utils/cv_helper.py:L211` | 1 |
| [`get_transform_matrix_from_translation`](robokudo/modules/robokudo/utils/transform.md#get_transform_matrix_from_translation) | `function` | `robokudo/src/robokudo/utils/transform.py:L106` | 1 |
| [`get_geometry_msgs_pose_stamped_from_pose_annotation`](robokudo/modules/robokudo/utils/type_conversion.md#get_geometry_msgs_pose_stamped_from_pose_annotation) | `function` | `robokudo/src/robokudo/utils/type_conversion.py:L86` | 1 |
| [`get_geometry_msgs_pose_stamped_from_position_annotation`](robokudo/modules/robokudo/utils/type_conversion.md#get_geometry_msgs_pose_stamped_from_position_annotation) | `function` | `robokudo/src/robokudo/utils/type_conversion.py:L107` | 1 |
| [`Visualizer.clear_visualizer_instances`](robokudo/modules/robokudo/vis/visualizer.md#visualizerclear_visualizer_instances) | `staticmethod` | `robokudo/src/robokudo/vis/visualizer.py:L197` | 1 |
| [`Visualizer.get_unique_types_of_visualizer_instances`](robokudo/modules/robokudo/vis/visualizer.md#visualizerget_unique_types_of_visualizer_instances) | `staticmethod` | `robokudo/src/robokudo/vis/visualizer.py:L230` | 1 |
| [`BaseWorldDescriptor.get_predefined_object_bodies`](robokudo/modules/robokudo/world_descriptor.md#baseworlddescriptorget_predefined_object_bodies) | `method` | `robokudo/src/robokudo/world_descriptor.py:L269` | 1 |
| [`publish_variables.<locals>.wrapper`](robokudo/modules/robokudo/utils/decorators.md#publish_variableslocalswrapper) | `nested_function` | `robokudo/src/robokudo/utils/decorators.py:L108` | 0 |

### `root/cognitive_robot_abstract_machine` (2)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`WorkspaceOrmInterfaces.is_outdated`](root/modules/cognitive_robot_abstract_machine/orm_interfaces.md#workspaceorminterfacesis_outdated) | `property` | `cognitive_robot_abstract_machine/orm_interfaces.py:L439` | 10 |
| [`WorkspaceOrmInterfaces.interfaces_needed_by_package`](root/modules/cognitive_robot_abstract_machine/orm_interfaces.md#workspaceorminterfacesinterfaces_needed_by_package) | `method` | `cognitive_robot_abstract_machine/orm_interfaces.py:L413` | 5 |

### `segmind` (18)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`ObjectEventTracker.get_nearest_event_to`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_nearest_event_to) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L177` | 5 |
| [`EpisodeSceneLoader.spawn_scene`](segmind/modules/segmind/episode_segmenter.md#episodesceneloaderspawn_scene) | `method` | `segmind/src/segmind/episode_segmenter.py:L84` | 3 |
| [`EventLogger.add_callback`](segmind/modules/segmind/event_logger.md#eventloggeradd_callback) | `method` | `segmind/src/segmind/event_logger.py:L102` | 3 |
| [`ObjectEventTracker.get_all_events_of_type`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_all_events_of_type) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L48` | 2 |
| [`ObjectEventTracker.get_event_history`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_event_history) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L72` | 2 |
| [`ObjectEventTracker.get_latest_event_of_type`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_latest_event_of_type) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L101` | 2 |
| [`ObjectEventTracker.get_first_event_before`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_first_event_before) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L117` | 2 |
| [`ObjectEventTracker.get_first_event_after`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_first_event_after) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L131` | 2 |
| [`ObjectEventTracker.get_nearest_event_of_type_to_event`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_nearest_event_of_type_to_event) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L144` | 2 |
| [`Segmind.watched_bodies`](segmind/modules/segmind/event_segmentation.md#segmindwatched_bodies) | `property` | `segmind/src/segmind/event_segmentation.py:L159` | 2 |
| [`ObjectEventTracker.clear_event_history`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerclear_event_history) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L83` | 1 |
| [`ObjectEventTracker.get_latest_event`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_latest_event) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L89` | 1 |
| [`ObjectEventTracker.get_nearest_event_to_event_with_conditions`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_nearest_event_to_event_with_conditions) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L208` | 1 |
| [`ObjectEventTracker.get_first_event_of_type_after_event`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_first_event_of_type_after_event) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L245` | 1 |
| [`ObjectEventTracker.get_first_event_of_type_before_event`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_first_event_of_type_before_event) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L271` | 1 |
| [`ObjectEventTracker.get_events_between_two_events`](segmind/modules/segmind/datastructures/object_tracker.md#objecteventtrackerget_events_between_two_events) | `method` | `segmind/src/segmind/datastructures/object_tracker.py:L325` | 1 |
| [`Segmind.is_watching`](segmind/modules/segmind/event_segmentation.md#segmindis_watching) | `property` | `segmind/src/segmind/event_segmentation.py:L205` | 1 |
| [`JSONPlayer.transform_to_stl`](segmind/modules/segmind/players/json_player.md#jsonplayertransform_to_stl) | `method` | `segmind/src/segmind/players/json_player.py:L139` | 1 |

### `semantic_digital_twin` (103)

| Callable | Kind | Source | Test Refs |
|---|---|---|---:|
| [`world_setup`](semantic_digital_twin/modules/semantic_digital_twin/testing.md#world_setup) | `function` | `semantic_digital_twin/src/semantic_digital_twin/testing.py:L71` | 109 |
| [`World.get_semantic_annotation_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_semantic_annotation_by_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1517` | 49 |
| [`ray_test_world`](semantic_digital_twin/modules/semantic_digital_twin/testing.md#ray_test_world) | `function` | `semantic_digital_twin/src/semantic_digital_twin/testing.py:L226` | 26 |
| [`WorldStateView.positions`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstateviewpositions) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L492` | 18 |
| [`ScrewAxisConnection.create_helical_screw_axis`](semantic_digital_twin/modules/semantic_digital_twin/world_description/connections.md#screwaxisconnectioncreate_helical_screw_axis) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L275` | 15 |
| [`HasQualities.set_quality`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/qualities/relationship.md#hasqualitiesset_quality) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:L39` | 14 |
| [`MujocoVideoRecorder.start`](semantic_digital_twin/modules/semantic_digital_twin/adapters/mujoco_video_recording.md#mujocovideorecorderstart) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L205` | 11 |
| [`MujocoVideoRecorder.stop`](semantic_digital_twin/modules/semantic_digital_twin/adapters/mujoco_video_recording.md#mujocovideorecorderstop) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L244` | 11 |
| [`MultiSim.start_simulation`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#multisimstart_simulation) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4939` | 11 |
| [`GraphOfConvexPolygons.path_from_to`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.md#graphofconvexpolygonspath_from_to) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L412` | 11 |
| [`goal_surface_of_object`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/queries.md#goal_surface_of_object) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L88` | 9 |
| [`HasQualities.qualities`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/qualities/relationship.md#hasqualitiesqualities) | `property` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:L63` | 9 |
| [`world_setup_simple`](semantic_digital_twin/modules/semantic_digital_twin/testing.md#world_setup_simple) | `function` | `semantic_digital_twin/src/semantic_digital_twin/testing.py:L129` | 9 |
| [`World.controlled_connections`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldcontrolled_connections) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L947` | 9 |
| [`GraphOfBoundingBoxes.is_free`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.md#graphofboundingboxesis_free) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L282` | 9 |
| [`WorldStateView.velocities`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstateviewvelocities) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L497` | 8 |
| [`GraspClutter6DScene.create_world`](semantic_digital_twin/modules/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.md#graspclutter6dscenecreate_world) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L234` | 7 |
| [`wait_for_future_to_complete`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/ros_graph.md#wait_for_future_to_complete) | `function` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L51` | 7 |
| [`two_arm_robot_world`](semantic_digital_twin/modules/semantic_digital_twin/testing.md#two_arm_robot_world) | `function` | `semantic_digital_twin/src/semantic_digital_twin/testing.py:L292` | 7 |
| [`MujocoVideoRecorder.advance_simulation`](semantic_digital_twin/modules/semantic_digital_twin/adapters/mujoco_video_recording.md#mujocovideorecorderadvance_simulation) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L277` | 6 |
| [`SoftTrunk.build_piecewise_constant_curvature`](semantic_digital_twin/modules/semantic_digital_twin/datastructures/soft_trunk.md#softtrunkbuild_piecewise_constant_curvature) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L194` | 6 |
| [`is_pose_free_for_robot`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/robot_predicates.md#is_pose_free_for_robot) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L200` | 6 |
| [`HasTwoFingers.held_body_T_grasp`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_part_mixins.md#hastwofingersheld_body_t_grasp) | `property` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L477` | 6 |
| [`AbstractRobot.all_sensors`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotall_sensors) | `property` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1614` | 6 |
| [`World.get_kinematic_structure_entities_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_kinematic_structure_entities_by_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1625` | 6 |
| [`GraphOfConvexSets.path_from_to`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/base.md#graphofconvexsetspath_from_to) | `abstractmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L70` | 6 |
| [`MujocoVideoRecorder.captured_frame_count`](semantic_digital_twin/modules/semantic_digital_twin/adapters/mujoco_video_recording.md#mujocovideorecordercaptured_frame_count) | `property` | `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:L306` | 5 |
| [`SpatialTypePublisher.add`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.md#spatialtypepublisheradd) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L293` | 5 |
| [`GraspResult.lifting_pattern`](semantic_digital_twin/modules/semantic_digital_twin/grasping/object_relative_grasp.md#graspresultlifting_pattern) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L66` | 5 |
| [`get_next_object_using_planar_distance`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/queries.md#get_next_object_using_planar_distance) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L59` | 5 |
| [`filter_annotations_by_color`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/queries.md#filter_annotations_by_color) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L139` | 5 |
| [`sort_annotations_by_volume`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/queries.md#sort_annotations_by_volume) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L193` | 5 |
| [`AbstractRobot.is_in_collision`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotis_in_collision) | `property` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1289` | 5 |
| [`Ripeness.from_stage`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/qualities/quality.md#ripenessfrom_stage) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:L126` | 5 |
| [`World.move_branch_with_fixed_connection`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldmove_branch_with_fixed_connection) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1987` | 5 |
| [`RoboCasaDatasetLoader.load_task`](semantic_digital_twin/modules/semantic_digital_twin/adapters/robocasa_dataset/loader.md#robocasadatasetloaderload_task) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L307` | 4 |
| [`ModelReloadSynchronizer.publish_reload_model`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/world_synchronizer.md#modelreloadsynchronizerpublish_reload_model) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L147` | 4 |
| [`SoftTrunk.build_cosserat`](semantic_digital_twin/modules/semantic_digital_twin/datastructures/soft_trunk.md#softtrunkbuild_cosserat) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L300` | 4 |
| [`MeshSplit.rest`](semantic_digital_twin/modules/semantic_digital_twin/part_finding/splitting.md#meshsplitrest) | `cached_property` | `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L93` | 4 |
| [`occluding_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/robot_predicates.md#occluding_bodies) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L285` | 4 |
| [`Color.ORANGE`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#colororange) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L315` | 4 |
| [`DatasetServer.from_environment`](semantic_digital_twin/modules/semantic_digital_twin/adapters/dataset_server.md#datasetserverfrom_environment) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L121` | 3 |
| [`RemotePartLocator.status`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/client.md#remotepartlocatorstatus) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:L93` | 3 |
| [`_mjcf_document_from_element_copy`](semantic_digital_twin/modules/semantic_digital_twin/adapters/robocasa_dataset/loader.md#_mjcf_document_from_element_copy) | `function` | `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L122` | 3 |
| [`JointState.is_achieved`](semantic_digital_twin/modules/semantic_digital_twin/datastructures/joint_state.md#jointstateis_achieved) | `method` | `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L99` | 3 |
| [`PartSplitter.split_body`](semantic_digital_twin/modules/semantic_digital_twin/part_finding/splitting.md#partsplittersplit_body) | `method` | `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L191` | 3 |
| [`BuildingFloor.spawn`](semantic_digital_twin/modules/semantic_digital_twin/predefined_maps/building_floor.md#buildingfloorspawn) | `method` | `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:L157` | 3 |
| [`AbstractRobot.is_within_an_external_buffer_zone`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotis_within_an_external_buffer_zone) | `property` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1304` | 3 |
| [`AbstractRobot.set_root_pose`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotset_root_pose) | `method` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1502` | 3 |
| [`HasRootKinematicStructureEntity.min_max_points`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/mixins.md#hasrootkinematicstructureentitymin_max_points) | `property` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L184` | 3 |
| [`Aperture.create_with_new_region_in_world_from_body`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/semantic_annotations.md#aperturecreate_with_new_region_in_world_from_body) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L284` | 3 |
| [`World.force_root_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldforce_root_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L773` | 3 |
| [`World.remove_branch_from_world`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldremove_branch_from_world) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1365` | 3 |
| [`ScrewAxisConnection.position_for_translation`](semantic_digital_twin/modules/semantic_digital_twin/world_description/connections.md#screwaxisconnectionposition_for_translation) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L378` | 3 |
| [`ScrewAxisConnection.move_connection_frame_onto_axis`](semantic_digital_twin/modules/semantic_digital_twin/world_description/connections.md#screwaxisconnectionmove_connection_frame_onto_axis) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L406` | 3 |
| [`ShapeCollection.append`](semantic_digital_twin/modules/semantic_digital_twin/world_description/shape_collection.md#shapecollectionappend) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L136` | 3 |
| [`AddSemanticAnnotationModification.from_domain_object`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_modification.md#addsemanticannotationmodificationfrom_domain_object) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L374` | 3 |
| [`ArtVipDatasetLoader.load`](semantic_digital_twin/modules/semantic_digital_twin/adapters/artvip_dataset/loader.md#artvipdatasetloaderload) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L128` | 2 |
| [`GraspClutter6DDatasetLoader.available_scene_ids`](semantic_digital_twin/modules/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.md#graspclutter6ddatasetloaderavailable_scene_ids) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L243` | 2 |
| [`ProcTHORParser.from_file`](semantic_digital_twin/modules/semantic_digital_twin/adapters/procthor/procthor_parser.md#procthorparserfrom_file) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L659` | 2 |
| [`RoboCasaDatasetLoader.load_kitchen_appliance`](semantic_digital_twin/modules/semantic_digital_twin/adapters/robocasa_dataset/loader.md#robocasadatasetloaderload_kitchen_appliance) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L531` | 2 |
| [`LatestMessageSubscriber.close`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/latest_message_subscriber.md#latestmessagesubscriberclose) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L117` | 2 |
| [`Sage10kDatasetLoader.environment_name`](semantic_digital_twin/modules/semantic_digital_twin/adapters/sage_10k_dataset/loader.md#sage10kdatasetloaderenvironment_name) | `staticmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L133` | 2 |
| [`GraspTrials.run`](semantic_digital_twin/modules/semantic_digital_twin/grasping/grasp_trials.md#grasptrialsrun) | `method` | `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L122` | 2 |
| [`GraspResult.lifted`](semantic_digital_twin/modules/semantic_digital_twin/grasping/object_relative_grasp.md#graspresultlifted) | `property` | `semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L58` | 2 |
| [`robot_in_collision`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/robot_predicates.md#robot_in_collision) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L61` | 2 |
| [`AbstractRobot.controlled_connections`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotcontrolled_connections) | `property` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1418` | 2 |
| [`HasSupportingSurface.sample_points_from_surface`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/mixins.md#hassupportingsurfacesample_points_from_surface) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L876` | 2 |
| [`DoubleDoor.calculate_left_right_door_from_view_point`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/semantic_annotations.md#doubledoorcalculate_left_right_door_from_view_point) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L591` | 2 |
| [`Elevator.drive_to_floor`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/semantic_annotations.md#elevatordrive_to_floor) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L684` | 2 |
| [`KinematicStructureEntitySpecification.sphere`](semantic_digital_twin/modules/semantic_digital_twin/specifications/kinematic_structure_entities.md#kinematicstructureentityspecificationsphere) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L257` | 2 |
| [`rclpy_installed`](semantic_digital_twin/modules/semantic_digital_twin/utils.md#rclpy_installed) | `function` | `semantic_digital_twin/src/semantic_digital_twin/utils.py:L103` | 2 |
| [`ContactParameters.create_for_surface`](semantic_digital_twin/modules/semantic_digital_twin/world_description/contact.md#contactparameterscreate_for_surface) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/contact.py:L191` | 2 |
| [`Shape.recenter_origin`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#shaperecenter_origin) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L690` | 2 |
| [`NPVector3.to_values`](semantic_digital_twin/modules/semantic_digital_twin/world_description/inertial_properties.md#npvector3to_values) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L79` | 2 |
| [`InertiaTensor.to_values`](semantic_digital_twin/modules/semantic_digital_twin/world_description/inertial_properties.md#inertiatensorto_values) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L205` | 2 |
| [`ShapeCollection.center_of_mass_in_world`](semantic_digital_twin/modules/semantic_digital_twin/world_description/shape_collection.md#shapecollectioncenter_of_mass_in_world) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L222` | 2 |
| [`WorldStateView.accelerations`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstateviewaccelerations) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L502` | 2 |
| [`WorldStateView.jerks`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstateviewjerks) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L507` | 2 |
| [`GraspClutter6DDatasetLoader.download_models`](semantic_digital_twin/modules/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.md#graspclutter6ddatasetloaderdownload_models) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L207` | 1 |
| [`GraspClutter6DDatasetLoader.object_ids_for_scene`](semantic_digital_twin/modules/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.md#graspclutter6ddatasetloaderobject_ids_for_scene) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L261` | 1 |
| [`MultiSim.is_running`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#multisimis_running) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4977` | 1 |
| [`PartFindingServer.start`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/server.md#partfindingserverstart) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L193` | 1 |
| [`PartFindingServer.stop`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/server.md#partfindingserverstop) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L203` | 1 |
| [`RerunAdapter.read_recording_entities`](semantic_digital_twin/modules/semantic_digital_twin/adapters/rerun.md#rerunadapterread_recording_entities) | `staticmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:L271` | 1 |
| [`TFPublisher.create_with_ignore_robot`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/tf_publisher.md#tfpublishercreate_with_ignore_robot) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:L337` | 1 |
| [`SpatialTypePublisher.clear`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.md#spatialtypepublisherclear) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L316` | 1 |
| [`SpatialTypePublisher.publish_once`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.md#spatialtypepublisherpublish_once) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L338` | 1 |
| [`FetchWorldServer.get_modifications_as_json`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/world_fetcher.md#fetchworldserverget_modifications_as_json) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L73` | 1 |
| [`CollisionMatrix.create_all_checks`](semantic_digital_twin/modules/semantic_digital_twin/collision_checking/collision_matrix.md#collisionmatrixcreate_all_checks) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:L177` | 1 |
| [`SpatialVariables.xz`](semantic_digital_twin/modules/semantic_digital_twin/datastructures/variables.md#spatialvariablesxz) | `classproperty` | `semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py:L31` | 1 |
| [`robot_holds_body`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/robot_predicates.md#robot_holds_body) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L101` | 1 |
| [`is_gripper_holding_something`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/robot_predicates.md#is_gripper_holding_something) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L189` | 1 |
| [`classify`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_rdr.md#classify) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py:L16` | 1 |
| [`AbstractRobot.use_simulated_sources`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotuse_simulated_sources) | `method` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1649` | 1 |
| [`HasSupportingSurface.spawn_bounding_boxes_as_region`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/mixins.md#hassupportingsurfacespawn_bounding_boxes_as_region) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1066` | 1 |
| [`Elevator.open`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/semantic_annotations.md#elevatoropen) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L654` | 1 |
| [`Elevator.close`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/semantic_annotations.md#elevatorclose) | `method` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:L663` | 1 |
| [`type_string_to_type`](semantic_digital_twin/modules/semantic_digital_twin/utils.md#type_string_to_type) | `function` | `semantic_digital_twin/src/semantic_digital_twin/utils.py:L112` | 1 |
| [`PlanarBoundingBox.extrude`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#planarboundingboxextrude) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2137` | 1 |
| [`create_reference_frame_with_only_yaw_from_body`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/base.md#create_reference_frame_with_only_yaw_from_body) | `function` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L143` | 1 |
| [`WorldState.items`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstateitems) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L226` | 1 |
| [`sort_annotations_by_volume.<locals>.get_volume`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/queries.md#sort_annotations_by_volumelocalsget_volume) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:L208` | 0 |

## 7. Statically Unreferenced Functions & Methods (513 total)

> **Note:** Static analysis cannot observe purely dynamic invocations (e.g., `getattr`/reflection, ROS callbacks registered by string, Jupyter notebooks, external downstream consumers such as CRAMERA, or interactive IPython cells). Every entry below has zero static production or test call sites within this repository.

### `.claude` (1)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`run`](root/modules/claude_skills/skills/cram-live-session/templates/robocasa_session.md#run) | `function` | `.claude/skills/cram-live-session/templates/robocasa_session.py:L45` | 19 |

### `coraplex` (11)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`ShapeSortingPlan.build`](coraplex/modules/demos/coraplex_tracy_montessori_demo/demo.md#shapesortingplanbuild) | `method` | `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L448` | 25 |
| [`DemoRunner.run`](coraplex/modules/demos/coraplex_tracy_montessori_demo/demo.md#demorunnerrun) | `abstractmethod` | `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:L512` | 4 |
| [`BoardGeometry.height`](coraplex/modules/demos/coraplex_tracy_montessori_demo/montessori_board.md#boardgeometryheight) | `property` | `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L295` | 5 |
| [`BashLexerExtended.analyse_text`](coraplex/modules/doc/source/_ext/console_lexer.md#bashlexerextendedanalyse_text) | `method` | `coraplex/doc/source/_ext/console_lexer.py:L153` | 5 |
| [`ParameterMixinMapDirective.run`](coraplex/modules/doc/source/_ext/parameter_mixin_map/__init__.md#parametermixinmapdirectiverun) | `method` | `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L519` | 10 |
| [`Costmap.close_visualization`](coraplex/modules/coraplex/locations/costmaps.md#costmapclose_visualization) | `method` | `coraplex/src/coraplex/locations/costmaps.py:L99` | 7 |
| [`GaussianCostmap.__post_init__`](coraplex/modules/coraplex/locations/costmaps.md#gaussiancostmap__post_init__) | `dunder` | `coraplex/src/coraplex/locations/costmaps.py:L769` | 21 |
| [`plot_grid`](coraplex/modules/coraplex/locations/costmaps.md#plot_grid) | `function` | `coraplex/src/coraplex/locations/costmaps.py:L880` | 16 |
| [`StandaloneProcess.__enter__`](coraplex/modules/coraplex/testing.md#standaloneprocess__enter__) | `dunder` | `coraplex/src/coraplex/testing.py:L331` | 3 |
| [`StandaloneProcess.__exit__`](coraplex/modules/coraplex/testing.md#standaloneprocess__exit__) | `dunder` | `coraplex/src/coraplex/testing.py:L335` | 2 |
| [`TrainingEnvironment.setup_world`](coraplex/modules/coraplex/training_environments/training_environment.md#trainingenvironmentsetup_world) | `abstractmethod` | `coraplex/src/coraplex/training_environments/training_environment.py:L106` | 4 |

### `cramph` (11)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`SimulationPacer.__post_init__`](cramph/modules/cramph/executor.md#simulationpacer__post_init__) | `dunder` | `cramph/src/cramph/executor.py:L137` | 3 |
| [`StatechartNode.formatted_name`](cramph/modules/cramph/node.md#statechartnodeformatted_name) | `method` | `cramph/src/cramph/node.py:L2284` | 28 |
| [`HistoryGanttChartPlotter.figure_width`](cramph/modules/cramph/plotters/gantt_chart_plotter.md#historyganttchartplotterfigure_width) | `property` | `cramph/src/cramph/plotters/gantt_chart_plotter.py:L179` | 6 |
| [`SvgGrahpicsView.wheelEvent`](cramph/modules/cramph/plotters/statechart_inspector.md#svggrahpicsviewwheelevent) | `method` | `cramph/src/cramph/plotters/statechart_inspector.py:L58` | 16 |
| [`SvgGrahpicsView.load`](cramph/modules/cramph/plotters/statechart_inspector.md#svggrahpicsviewload) | `method` | `cramph/src/cramph/plotters/statechart_inspector.py:L75` | 6 |
| [`State.observation_symbols`](cramph/modules/cramph/state.md#stateobservation_symbols) | `method` | `cramph/src/cramph/state.py:L79` | 5 |
| [`State.last_observation_symbols`](cramph/modules/cramph/state.md#statelast_observation_symbols) | `method` | `cramph/src/cramph/state.py:L85` | 5 |
| [`State.values`](cramph/modules/cramph/state.md#statevalues) | `method` | `cramph/src/cramph/state.py:L136` | 5 |
| [`Statechart.visualize`](cramph/modules/cramph/statechart.md#statechartvisualize) | `method` | `cramph/src/cramph/statechart.py:L1067` | 19 |
| [`StatechartChange.application_order`](cramph/modules/cramph/statechart_changes.md#statechartchangeapplication_order) | `abstractmethod` | `cramph/src/cramph/statechart_changes.py:L160` | 5 |
| [`StatechartChangeBlock.create_structure_copy`](cramph/modules/cramph/statechart_changes.md#statechartchangeblockcreate_structure_copy) | `method` | `cramph/src/cramph/statechart_changes.py:L644` | 16 |

### `domain_models/krrood_compute_resources` (3)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`PeakTrackingMemory.in_use_bytes`](domain_models/krrood_compute_resources/modules/krrood_compute_resources/memory.md#peaktrackingmemoryin_use_bytes) | `abstractmethod` | `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L81` | 4 |
| [`PeakTrackingMemory.peak_bytes`](domain_models/krrood_compute_resources/modules/krrood_compute_resources/memory.md#peaktrackingmemorypeak_bytes) | `abstractmethod` | `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L87` | 4 |
| [`HostMemory.in_use_bytes`](domain_models/krrood_compute_resources/modules/krrood_compute_resources/memory.md#hostmemoryin_use_bytes) | `method` | `domain_models/krrood_compute_resources/src/krrood_compute_resources/memory.py:L125` | 5 |

### `domain_models/krrood_spatial_math` (2)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`CartesianFrame3DResolver.get`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/cartesian_frame_3d.md#cartesianframe3dresolverget) | `abstractmethod` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L62` | 7 |
| [`RotationMatrix.normalize`](domain_models/krrood_spatial_math/modules/krrood_spatial_math/spatial_types.md#rotationmatrixnormalize) | `method` | `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1072` | 8 |

### `domain_models/krrood_synchronization` (1)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`TopicSynchronizer.contained_positions`](domain_models/krrood_synchronization/modules/krrood_synchronization/ros/topic_synchronizer.md#topicsynchronizercontained_positions) | `property` | `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L262` | 9 |

### `experiments` (6)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`BenchmarkDataset.is_symbolic`](experiments/modules/experiments/circuit_learning/datasets.md#benchmarkdatasetis_symbolic) | `property` | `experiments/src/experiments/circuit_learning/datasets.py:L109` | 5 |
| [`LegacyPandasUnpickler.find_class`](experiments/modules/experiments/circuit_learning/datasets.md#legacypandasunpicklerfind_class) | `method` | `experiments/src/experiments/circuit_learning/datasets.py:L278` | 6 |
| [`BenchmarkMethod.supports`](experiments/modules/experiments/circuit_learning/methods.md#benchmarkmethodsupports) | `method` | `experiments/src/experiments/circuit_learning/methods.py:L334` | 6 |
| [`RelationalCircuitExperimentObject2D.local_bounding_box`](experiments/modules/experiments/shelf_generation_experiments/shelf_schema.md#relationalcircuitexperimentobject2dlocal_bounding_box) | `method` | `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L214` | 38 |
| [`RelationalCircuitExperimentShelf.corpus`](experiments/modules/experiments/shelf_generation_experiments/shelf_schema.md#relationalcircuitexperimentshelfcorpus) | `property` | `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L483` | 8 |
| [`RelationalCircuitExperimentShelf.layer_named`](experiments/modules/experiments/shelf_generation_experiments/shelf_schema.md#relationalcircuitexperimentshelflayer_named) | `method` | `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L672` | 12 |

### `giskardpy` (23)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`SelfCollisionMatrixInterface.add_pair`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#selfcollisionmatrixinterfaceadd_pair) | `method` | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L220` | 4 |
| [`ClickableLabel.mousePressEvent`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#clickablelabelmousepressevent) | `method` | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L586` | 2 |
| [`DisableBodyItem.is_checked`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#disablebodyitemis_checked) | `method` | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L633` | 2 |
| [`Application.die`](giskardpy/modules/scripts/ros2-tools/collision_matrix_tool.md#applicationdie) | `method` | `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:L909` | 3 |
| [`CommandPublisher.stop`](giskardpy/modules/giskardpy/middleware/ros2/command_publishing.md#commandpublisherstop) | `abstractmethod` | `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L396` | 4 |
| [`DriveVelocityCommandPublisher.stop`](giskardpy/modules/giskardpy/middleware/ros2/command_publishing.md#drivevelocitycommandpublisherstop) | `method` | `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:L585` | 5 |
| [`GiskardClientExecutor.robot_name`](giskardpy/modules/giskardpy/middleware/ros2/giskard_client_executor.md#giskardclientexecutorrobot_name) | `property` | `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L174` | 2 |
| [`PostGoalPlotter.plot`](giskardpy/modules/giskardpy/middleware/ros2/post_goal_plotters.md#postgoalplotterplot) | `abstractmethod` | `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L32` | 4 |
| [`GoalGanttChartPlotter.plot`](giskardpy/modules/giskardpy/middleware/ros2/post_goal_plotters.md#goalganttchartplotterplot) | `method` | `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L49` | 12 |
| [`MotionStatechartPlotter.plot`](giskardpy/modules/giskardpy/middleware/ros2/post_goal_plotters.md#motionstatechartplotterplot) | `method` | `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:L69` | 6 |
| [`DebugExpression.evaluated`](giskardpy/modules/giskardpy/motion_statechart/graph_node.md#debugexpressionevaluated) | `property` | `giskardpy/src/giskardpy/motion_statechart/graph_node.py:L96` | 5 |
| [`ForceTorqueNode.torque_magnitude`](giskardpy/modules/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.md#forcetorquenodetorque_magnitude) | `method` | `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L46` | 2 |
| [`GriplinkActionServerTask.from_configuration`](giskardpy/modules/giskardpy/motion_statechart/ros2_nodes/griplink.md#griplinkactionservertaskfrom_configuration) | `abstract_classmethod` | `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L246` | 8 |
| [`QPControllerConfig.set_dof_weights`](giskardpy/modules/giskardpy/qp/qp_controller_config.md#qpcontrollerconfigset_dof_weights) | `method` | `giskardpy/src/giskardpy/qp/qp_controller_config.py:L265` | 7 |
| [`QPDataTwoSidedInequality.eq_matrix`](giskardpy/modules/giskardpy/qp/qp_data.md#qpdatatwosidedinequalityeq_matrix) | `property` | `giskardpy/src/giskardpy/qp/qp_data.py:L491` | 8 |
| [`QPDataSymbolic.number_degrees_of_freedom`](giskardpy/modules/giskardpy/qp/qp_data_symbolic.md#qpdatasymbolicnumber_degrees_of_freedom) | `property` | `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L305` | 5 |
| [`QPSolver.solver_call_explicit_interface`](giskardpy/modules/giskardpy/qp/solvers/qp_solver.md#qpsolversolver_call_explicit_interface) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver.py:L26` | 8 |
| [`QPSolverGurobi.print_debug`](giskardpy/modules/giskardpy/qp/solvers/qp_solver_gurobi.md#qpsolvergurobiprint_debug) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L109` | 8 |
| [`QPSolverGurobi.analyze_infeasibility`](giskardpy/modules/giskardpy/qp/solvers/qp_solver_gurobi.md#qpsolvergurobianalyze_infeasibility) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L118` | 17 |
| [`QPSolverGurobi.solver_call_explicit_interface`](giskardpy/modules/giskardpy/qp/solvers/qp_solver_gurobi.md#qpsolvergurobisolver_call_explicit_interface) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L136` | 19 |
| [`QPSolverPIQP.solver_call_explicit_interface`](giskardpy/modules/giskardpy/qp/solvers/qp_solver_piqp.md#qpsolverpiqpsolver_call_explicit_interface) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py:L82` | 28 |
| [`QPSolverQPSwift.solver_call_explicit_interface`](giskardpy/modules/giskardpy/qp/solvers/qp_solver_qpSWIFT.md#qpsolverqpswiftsolver_call_explicit_interface) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py:L43` | 19 |
| [`QPSolverQPalm.solver_call_explicit_interface`](giskardpy/modules/giskardpy/qp/solvers/qp_solver_qpalm.md#qpsolverqpalmsolver_call_explicit_interface) | `method` | `giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:L59` | 2 |

### `krrood/krrood` (1)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`pytest_runtest_call`](krrood/krrood/modules/krrood/conftest.md#pytest_runtest_call) | `function` | `krrood/conftest.py:L18` | 18 |

### `krrood/krrood-code-generation` (3)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`FunctionParameter.string_type_hint`](krrood/krrood-code-generation/modules/krrood/code_generation/function_case.md#functionparameterstring_type_hint) | `cached_property` | `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L59` | 5 |
| [`FunctionMetaData.string_return_type_hint`](krrood/krrood-code-generation/modules/krrood/code_generation/function_case.md#functionmetadatastring_return_type_hint) | `cached_property` | `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L106` | 5 |
| [`FunctionCaseGenerator.__post_init__`](krrood/krrood-code-generation/modules/krrood/code_generation/function_case.md#functioncasegenerator__post_init__) | `dunder` | `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L134` | 3 |

### `krrood/krrood-core` (30)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`Association.many_to_many`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#associationmany_to_many) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L155` | 8 |
| [`WrappedClass.own_fields`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#wrappedclassown_fields) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L360` | 6 |
| [`WrappedClass.name_with_entire_path`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#wrappedclassname_with_entire_path) | `property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L422` | 2 |
| [`WrappedSpecializedGeneric.name_with_entire_path`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#wrappedspecializedgenericname_with_entire_path) | `property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L490` | 2 |
| [`ClassDiagram.get_roles_of_class`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramget_roles_of_class) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L556` | 11 |
| [`ClassDiagram.role_takers`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramrole_takers) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L569` | 18 |
| [`ClassDiagram.get_incoming_associations_with_condition`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramget_incoming_associations_with_condition) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L605` | 16 |
| [`ClassDiagram.get_common_role_taker_associations`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramget_common_role_taker_associations) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L651` | 24 |
| [`ClassDiagram.get_neighbors_with_relation_type`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramget_neighbors_with_relation_type) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L692` | 22 |
| [`ClassDiagram.get_outgoing_neighbors_with_relation_type`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramget_outgoing_neighbors_with_relation_type) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L716` | 19 |
| [`ClassDiagram.ensure_wrapped_class`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramensure_wrapped_class) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L908` | 13 |
| [`ClassDiagram.wrapped_classes_of_inheritance_subgraph_in_topological_order`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagramwrapped_classes_of_inheritance_subgraph_in_topological_order) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1137` | 10 |
| [`ClassDiagram.inheritance_subgraph_without_unreachable_nodes`](krrood/krrood-core/modules/krrood/class_diagrams/class_diagram.md#classdiagraminheritance_subgraph_without_unreachable_nodes) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1149` | 7 |
| [`FactoryMethodRegistry.names_for`](krrood/krrood-core/modules/krrood/class_diagrams/factory_method_registry.md#factorymethodregistrynames_for) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py:L49` | 9 |
| [`get_class_unique_name`](krrood/krrood-core/modules/krrood/class_diagrams/utils.md#get_class_unique_name) | `function` | `krrood/krrood-core/src/krrood/class_diagrams/utils.py:L583` | 13 |
| [`WrappedField._find_class_by_name`](krrood/krrood-core/modules/krrood/class_diagrams/wrapped_field.md#wrappedfield_find_class_by_name) | `method` | `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L191` | 10 |
| [`WrappedField.is_collection_of_builtins`](krrood/krrood-core/modules/krrood/class_diagrams/wrapped_field.md#wrappedfieldis_collection_of_builtins) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L332` | 5 |
| [`WrappedField.is_collection_of_types`](krrood/krrood-core/modules/krrood/class_diagrams/wrapped_field.md#wrappedfieldis_collection_of_types) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L339` | 9 |
| [`WrappedField.is_enum`](krrood/krrood-core/modules/krrood/class_diagrams/wrapped_field.md#wrappedfieldis_enum) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L408` | 2 |
| [`WrappedField.is_many_to_one_relationship`](krrood/krrood-core/modules/krrood/class_diagrams/wrapped_field.md#wrappedfieldis_many_to_one_relationship) | `cached_property` | `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L412` | 6 |
| [`WrappedField.is_required`](krrood/krrood-core/modules/krrood/class_diagrams/wrapped_field.md#wrappedfieldis_required) | `property` | `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L503` | 5 |
| [`classproperty.__isabstractmethod__`](krrood/krrood-core/modules/krrood/patterns/classproperty.md#classproperty__isabstractmethod__) | `property` | `krrood/krrood-core/src/krrood/patterns/classproperty.py:L31` | 6 |
| [`PathEnumeration.with_segments`](krrood/krrood-core/modules/krrood/patterns/path_enumeration.md#pathenumerationwith_segments) | `method` | `krrood/krrood-core/src/krrood/patterns/path_enumeration.py:L35` | 6 |
| [`Role.get_root_role_taker_type`](krrood/krrood-core/modules/krrood/patterns/role.md#roleget_root_role_taker_type) | `classmethod` | `krrood/krrood-core/src/krrood/patterns/role.py:L114` | 8 |
| [`Role.role_taker_roles`](krrood/krrood-core/modules/krrood/patterns/role.md#rolerole_taker_roles) | `property` | `krrood/krrood-core/src/krrood/patterns/role.py:L253` | 5 |
| [`PredicateClassRelation.color`](krrood/krrood-core/modules/krrood/symbol_graph/symbol_graph.md#predicateclassrelationcolor) | `property` | `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L140` | 2 |
| [`WrappedInstance.color`](krrood/krrood-core/modules/krrood/symbol_graph/symbol_graph.md#wrappedinstancecolor) | `property` | `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L208` | 2 |
| [`SymbolGraph.get_incoming_relations_with_type`](krrood/krrood-core/modules/krrood/symbol_graph/symbol_graph.md#symbolgraphget_incoming_relations_with_type) | `method` | `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L429` | 16 |
| [`SymbolGraph.get_outgoing_relations_with_type`](krrood/krrood-core/modules/krrood/symbol_graph/symbol_graph.md#symbolgraphget_outgoing_relations_with_type) | `method` | `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:L482` | 16 |
| [`get_default_values_for_dataclass`](krrood/krrood-core/modules/krrood/utils.md#get_default_values_for_dataclass) | `function` | `krrood/krrood-core/src/krrood/utils.py:L142` | 18 |

### `krrood/krrood-development-tools` (8)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`CodeRuleViolation.render`](krrood/krrood-development-tools/modules/krrood/development_tools/agents/checker.md#coderuleviolationrender) | `method` | `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L55` | 5 |
| [`Skill.path`](krrood/krrood-development-tools/modules/krrood/development_tools/agents/skill.md#skillpath) | `abstractmethod` | `krrood/krrood-development-tools/src/krrood/development_tools/agents/skill.py:L77` | 4 |
| [`Formatter.run`](krrood/krrood-development-tools/modules/krrood/development_tools/formatting.md#formatterrun) | `method` | `krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L43` | 17 |
| [`BugReportIssueForm.issue_type`](krrood/krrood-development-tools/modules/krrood/development_tools/issue_forms/bug_report.md#bugreportissueformissue_type) | `classproperty` | `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L29` | 5 |
| [`BugReportIssueForm.issue_description`](krrood/krrood-development-tools/modules/krrood/development_tools/issue_forms/bug_report.md#bugreportissueformissue_description) | `classproperty` | `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L36` | 12 |
| [`BugReportIssueForm.code_example`](krrood/krrood-development-tools/modules/krrood/development_tools/issue_forms/bug_report.md#bugreportissueformcode_example) | `classproperty` | `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L50` | 15 |
| [`BugReportIssueForm.error_message`](krrood/krrood-development-tools/modules/krrood/development_tools/issue_forms/bug_report.md#bugreportissueformerror_message) | `classproperty` | `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/bug_report.py:L67` | 13 |
| [`IssueForm.issue_type`](krrood/krrood-development-tools/modules/krrood/development_tools/issue_forms/issue_form.md#issueformissue_type) | `classproperty` | `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form.py:L170` | 6 |

### `krrood/krrood-eql` (26)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`MatchAssignedValue._as_assigned_variable_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/base_expressions.md#matchassignedvalue_as_assigned_variable_) | `abstractmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L139` | 7 |
| [`SymbolicExpression._root_query_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/base_expressions.md#symbolicexpression_root_query_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L959` | 10 |
| [`SymbolicExpression._subtree_contains_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/base_expressions.md#symbolicexpression_subtree_contains_) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1058` | 20 |
| [`SymbolicExpression._leaves_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/base_expressions.md#symbolicexpression_leaves_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:L1168` | 10 |
| [`CanBehaveLikeAVariable._expression_read_from_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/mapped_variable.md#canbehavelikeavariable_expression_read_from_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:L445` | 6 |
| [`Variable._expression_read_from_`](krrood/krrood-eql/modules/krrood/entity_query_language/core/variable.md#variable_expression_read_from_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:L338` | 8 |
| [`Concatenation._variables_`](krrood/krrood-eql/modules/krrood/entity_query_language/operators/concatenation.md#concatenation_variables_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:L58` | 5 |
| [`GroupedByBuilder.aggregators_and_non_aggregators_in_ordered_by`](krrood/krrood-eql/modules/krrood/entity_query_language/query/builders.md#groupedbybuilderaggregators_and_non_aggregators_in_ordered_by) | `cached_property` | `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L351` | 14 |
| [`AbstractMatchExpression._symbolic_expression_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#abstractmatchexpression_symbolic_expression_) | `abstract_property` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L131` | 6 |
| [`AbstractMatchExpression._as_assigned_variable_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#abstractmatchexpression_as_assigned_variable_) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L138` | 8 |
| [`AbstractMatchExpression._root_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#abstractmatchexpression_root_) | `property` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L184` | 8 |
| [`AttributeMatch._symbolic_expression_`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#attributematch_symbolic_expression_) | `cached_property` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L907` | 8 |
| [`construct_graph_and_get_root`](krrood/krrood-eql/modules/krrood/entity_query_language/query/match.md#construct_graph_and_get_root) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:L1062` | 16 |
| [`GroupedBy.get_group_key`](krrood/krrood-eql/modules/krrood/entity_query_language/query/operations.md#groupedbyget_group_key) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L202` | 6 |
| [`Range.__post_init__`](krrood/krrood-eql/modules/krrood/entity_query_language/query/quantifiers.md#range__post_init__) | `dunder` | `krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L190` | 8 |
| [`Range.__repr__`](krrood/krrood-eql/modules/krrood/entity_query_language/query/quantifiers.md#range__repr__) | `dunder` | `krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L217` | 2 |
| [`ConclusionSupportPresenter.present`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/conclusion_helper.md#conclusionsupportpresenterpresent) | `abstractmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L43` | 9 |
| [`ConclusionSuggester.suggest`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/conclusion_helper.md#conclusionsuggestersuggest) | `abstractmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/conclusion_helper.py:L60` | 10 |
| [`ConditionResolver.resolve`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/condition_resolver.md#conditionresolverresolve) | `abstractmethod` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L72` | 25 |
| [`RippleDownRulesMatchParser.__post_init__`](krrood/krrood-eql/modules/krrood/entity_query_language/rdr/underspecified.md#rippledownrulesmatchparser__post_init__) | `dunder` | `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:L53` | 3 |
| [`IDGenerator.__call__`](krrood/krrood-eql/modules/krrood/entity_query_language/utils.md#idgenerator__call__) | `dunder` | `krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L40` | 9 |
| [`generate_combinations`](krrood/krrood-eql/modules/krrood/entity_query_language/utils.md#generate_combinations) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L51` | 12 |
| [`make_tuple`](krrood/krrood-eql/modules/krrood/entity_query_language/utils.md#make_tuple) | `function` | `krrood/krrood-eql/src/krrood/entity_query_language/utils.py:L88` | 8 |
| [`DiscourseModel.is_scope`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/discourse.md#discoursemodelis_scope) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L233` | 12 |
| [`DiscourseModel.focus_of`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/discourse.md#discoursemodelfocus_of) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L246` | 9 |
| [`DiscourseModel.is_selected_quantity`](krrood/krrood-eql/modules/krrood/entity_query_language/verbalization/rendering/discourse.md#discoursemodelis_selected_quantity) | `method` | `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L256` | 8 |

### `krrood/krrood-ontomatic` (12)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`OntologyInfo.description_for`](krrood/krrood-ontomatic/modules/krrood/ontomatic/ontology_to_python/ontology_info.md#ontologyinfodescription_for) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L344` | 8 |
| [`OntologyInfo.class_ancestors`](krrood/krrood-ontomatic/modules/krrood/ontomatic/ontology_to_python/ontology_info.md#ontologyinfoclass_ancestors) | `cached_property` | `krrood/krrood-ontomatic/src/krrood/ontomatic/ontology_to_python/ontology_info.py:L378` | 8 |
| [`HasDisjointProperties.get_disjoint_properties`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/mixins.md#hasdisjointpropertiesget_disjoint_properties) | `abstract_classmethod` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/mixins.py:L115` | 5 |
| [`MonitoredList.extend`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/monitored_container.md#monitoredlistextend) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L194` | 3 |
| [`MonitoredList.append`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/monitored_container.md#monitoredlistappend) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L198` | 2 |
| [`MonitoredList.__setitem__`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/monitored_container.md#monitoredlist__setitem__) | `dunder` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L211` | 3 |
| [`MonitoredList.insert`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/monitored_container.md#monitoredlistinsert) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L215` | 3 |
| [`MonitoredSet.add`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/monitored_container.md#monitoredsetadd) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L236` | 2 |
| [`MonitoredSet.update`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/monitored_container.md#monitoredsetupdate) | `method` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/monitored_container.py:L239` | 3 |
| [`PropertyDescriptor.get_association_of_source_type`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/property_descriptor.md#propertydescriptorget_association_of_source_type) | `classmethod` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L398` | 21 |
| [`PropertyDescriptor.get_superproperties_associations`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/property_descriptor.md#propertydescriptorget_superproperties_associations) | `classmethod` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L422` | 23 |
| [`PropertyDescriptor.get_superproperties_associations.<locals>.association_condition`](krrood/krrood-ontomatic/modules/krrood/ontomatic/property_descriptor/property_descriptor.md#propertydescriptorget_superproperties_associationslocalsassociation_condition) | `nested_function` | `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:L433` | 5 |

### `krrood/krrood-ormatic` (30)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`TextValueType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#textvaluetypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L77` | 4 |
| [`NumpyScalarType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#numpyscalartypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L88` | 4 |
| [`NumpyScalarType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#numpyscalartypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L93` | 4 |
| [`TypeType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#typetypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L111` | 4 |
| [`TypeType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#typetypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L116` | 4 |
| [`PolymorphicEnumType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#polymorphicenumtypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L130` | 7 |
| [`PolymorphicEnumType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#polymorphicenumtypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L138` | 14 |
| [`JSONDataType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#jsondatatypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L166` | 7 |
| [`JSONDataType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#jsondatatypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L174` | 7 |
| [`DateTimeType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#datetimetypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L198` | 6 |
| [`ByteArrayType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#bytearraytypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L299` | 6 |
| [`ByteArrayType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#bytearraytypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L306` | 6 |
| [`NumpyType.process_bind_param`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#numpytypeprocess_bind_param) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L328` | 7 |
| [`NumpyType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#numpytypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L336` | 6 |
| [`NumpyArrayType.process_result_value`](krrood/krrood-ormatic/modules/krrood/ormatic/custom_types.md#numpyarraytypeprocess_result_value) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L364` | 6 |
| [`DataAccessObjectState.push_work_item`](krrood/krrood-ormatic/modules/krrood/ormatic/data_access_objects/base.md#dataaccessobjectstatepush_work_item) | `abstractmethod` | `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L59` | 8 |
| [`EQLTranslator.root_condition`](krrood/krrood-ormatic/modules/krrood/ormatic/eql_interface.md#eqltranslatorroot_condition) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:L676` | 5 |
| [`ValueStorageRule.storage`](krrood/krrood-ormatic/modules/krrood/ormatic/field_storage.md#valuestoragerulestorage) | `abstractmethod` | `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L290` | 4 |
| [`ORMatic.foreign_key_name`](krrood/krrood-ormatic/modules/krrood/ormatic/ormatic.md#ormaticforeign_key_name) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L529` | 5 |
| [`StoredObjectBackfill.__post_init__`](krrood/krrood-ormatic/modules/krrood/ormatic/stored_object_backfill.md#storedobjectbackfill__post_init__) | `dunder` | `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L139` | 13 |
| [`TypeDict.get`](krrood/krrood-ormatic/modules/krrood/ormatic/type_dict.md#typedictget) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L57` | 5 |
| [`TypeDict.values`](krrood/krrood-ormatic/modules/krrood/ormatic/type_dict.md#typedictvalues) | `method` | `krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L81` | 2 |
| [`is_direct_subclass`](krrood/krrood-ormatic/modules/krrood/ormatic/utils.md#is_direct_subclass) | `function` | `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L119` | 8 |
| [`AssociationObject.table_name`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#associationobjecttable_name) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L220` | 9 |
| [`AssociationObject.columns`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#associationobjectcolumns) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L264` | 34 |
| [`ExternalTable.part_class_name`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#externaltablepart_class_name) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L421` | 6 |
| [`ExternalTable.domain_class_reference`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#externaltabledomain_class_reference) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L429` | 5 |
| [`WrappedTable.has_part_class`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#wrappedtablehas_part_class) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L901` | 6 |
| [`WrappedTable.part_class_name`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#wrappedtablepart_class_name) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L909` | 5 |
| [`WrappedTable.base_class_name`](krrood/krrood-ormatic/modules/krrood/ormatic/wrapped_table.md#wrappedtablebase_class_name) | `property` | `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1375` | 8 |

### `krrood/krrood-planning` (2)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`CollectionInsertion.extend`](krrood/krrood-planning/modules/krrood/planning/effect.md#collectioninsertionextend) | `method` | `krrood/krrood-planning/src/krrood/planning/effect.py:L54` | 7 |
| [`State.__hash__`](krrood/krrood-planning/modules/krrood/planning/state.md#state__hash__) | `dunder` | `krrood/krrood-planning/src/krrood/planning/state.py:L94` | 12 |

### `krrood/krrood-probabilistic-models` (56)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`BayesianNetwork.leaves`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/bayesian_network/bayesian_network.md#bayesiannetworkleaves) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L98` | 2 |
| [`BayesianNetwork.plot`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/bayesian_network/bayesian_network.md#bayesiannetworkplot) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L184` | 9 |
| [`ConditionalProbabilisticCircuit.__repr__`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/bayesian_network/bayesian_network.md#conditionalprobabilisticcircuit__repr__) | `dunder` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:L331` | 2 |
| [`Discretizer.__sklearn_is_fitted__`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/discretization.md#discretizer__sklearn_is_fitted__) | `dunder` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/discretization.py:L48` | 2 |
| [`Identification.candidate_adjustments`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/causal_structure/identification.md#identificationcandidate_adjustments) | `abstract_property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/identification.py:L193` | 5 |
| [`UnivariateDistribution.abbreviated_symbol`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/distributions.md#univariatedistributionabbreviated_symbol) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L120` | 2 |
| [`DiracDeltaDistribution.abbreviated_symbol`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/distributions.md#diracdeltadistributionabbreviated_symbol) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L717` | 2 |
| [`GaussianDistribution.probability_point`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/gaussian.md#gaussiandistributionprobability_point) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L77` | 2 |
| [`GaussianDistribution.abbreviated_symbol`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/gaussian.md#gaussiandistributionabbreviated_symbol) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L169` | 2 |
| [`MultinomialDistribution.encode_full_evidence_event`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/multinomial.md#multinomialdistributionencode_full_evidence_event) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L269` | 10 |
| [`MultinomialDistribution.fit`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/multinomial.md#multinomialdistributionfit) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:L280` | 12 |
| [`UniformDistribution.log_conditional_from_simple_interval_if_not_singleton`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionlog_conditional_from_simple_interval_if_not_singleton) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L27` | 23 |
| [`UniformDistribution.univariate_log_mode`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionunivariate_log_mode) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L59` | 5 |
| [`UniformDistribution.representation`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionrepresentation) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L103` | 2 |
| [`UniformDistribution.abbreviated_symbol`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/distributions/uniform.md#uniformdistributionabbreviated_symbol) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L107` | 2 |
| [`ModeWidget.refresh`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/gui/mode_widget.md#modewidgetrefresh) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L334` | 19 |
| [`InteractiveChartView.mousePressEvent`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/gui/plotting.md#interactivechartviewmousepressevent) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L66` | 5 |
| [`PosteriorWidget.refresh`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/gui/posterior_widget.md#posteriorwidgetrefresh) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L344` | 22 |
| [`QueryWidget.refresh`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/gui/query_widget.md#querywidgetrefresh) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L222` | 12 |
| [`get_secondary_color`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/gui/utils.md#get_secondary_color) | `function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L32` | 5 |
| [`get_secondary_text_color`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/gui/utils.md#get_secondary_text_color) | `function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L60` | 5 |
| [`ProbabilisticModelWrapper.load_context`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/interfaces/mlflow_integration.md#probabilisticmodelwrapperload_context) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/interfaces/mlflow_integration.py:L34` | 4 |
| [`DiscreteLayerMaximization.__post_init__`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.md#discretelayermaximization__post_init__) | `dunder` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L343` | 6 |
| [`AlignedUnits.match`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.md#alignedunitsmatch) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L106` | 9 |
| [`MarkovChainDistributionTemplate.__post_init__`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.md#markovchaindistributiontemplate__post_init__) | `dunder` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:L59` | 8 |
| [`Unit.impossible_condition_result`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#unitimpossible_condition_result) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L265` | 5 |
| [`SumUnit.representation`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#sumunitrepresentation) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L589` | 2 |
| [`SumUnit.mount_with_interaction_terms`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#sumunitmount_with_interaction_terms) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L725` | 86 |
| [`SumUnit.mount_from_bayesian_network`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#sumunitmount_from_bayesian_network) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L812` | 25 |
| [`SumUnit.subcircuit_index_of_samples`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#sumunitsubcircuit_index_of_samples) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L934` | 9 |
| [`ProductUnit.attach_marginal_circuit`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#productunitattach_marginal_circuit) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1065` | 28 |
| [`ProbabilisticCircuit.from_other`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitfrom_other) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L1158` | 4 |
| [`ProbabilisticCircuit.nodes_weights`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitnodes_weights) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2160` | 24 |
| [`ProbabilisticCircuit.replace_discrete_distribution_with_deterministic_sum`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.md#probabilisticcircuitreplace_discrete_distribution_with_deterministic_sum) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:L2185` | 22 |
| [`Layer.trains_without_host_copies`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.md#layertrains_without_host_copies) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L118` | 7 |
| [`LeafLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.md#leaflayerconcatenate) | `abstract_classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L975` | 12 |
| [`ProductLayer.trains_without_host_copies`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.md#productlayertrains_without_host_copies) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L209` | 5 |
| [`SumLayer.trains_without_host_copies`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.md#sumlayertrains_without_host_copies) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L284` | 5 |
| [`UnivariateInputLayer.from_distributions`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.md#univariateinputlayerfrom_distributions) | `abstract_classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:L208` | 11 |
| [`ContinuousLayerWithConstrainedSupport.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.md#continuouslayerwithconstrainedsupportconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:L333` | 6 |
| [`DiracDeltaLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.md#diracdeltalayerconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L122` | 7 |
| [`DiscreteLayer.trains_without_host_copies`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.md#discretelayertrains_without_host_copies) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L136` | 6 |
| [`HasLocationAndScale.parameters`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.md#haslocationandscaleparameters) | `property` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L77` | 5 |
| [`TruncatedGaussianLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.md#truncatedgaussianlayerconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L496` | 12 |
| [`MultivariateGaussianLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.md#multivariategaussianlayerconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L102` | 8 |
| [`TruncatedMultivariateGaussianLayer.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.md#truncatedmultivariategaussianlayerconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L183` | 15 |
| [`ProbabilityTable.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#probabilitytableconcatenate) | `abstract_classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L223` | 6 |
| [`ProbabilityTable.copy`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#probabilitytablecopy) | `abstractmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L231` | 5 |
| [`DenseProbabilityTable.concatenate`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#denseprobabilitytableconcatenate) | `classmethod` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L468` | 2 |
| [`DenseProbabilityTable.copy`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#denseprobabilitytablecopy) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L471` | 2 |
| [`SparseProbabilityTable.copy`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.md#sparseprobabilitytablecopy) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L652` | 2 |
| [`ProbabilisticModel.get_variable_by_name`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/probabilistic_model.md#probabilisticmodelget_variable_by_name) | `method` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:L97` | 3 |
| [`timeit`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/utils.md#timeit) | `function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L88` | 16 |
| [`timeit.<locals>.timeit_wrapper`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/utils.md#timeitlocalstimeit_wrapper) | `nested_function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L94` | 8 |
| [`timeit_print`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/utils.md#timeit_print) | `function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L106` | 15 |
| [`timeit_print.<locals>.timeit_print_wrapper`](krrood/krrood-probabilistic-models/modules/krrood/probabilistic_models/utils.md#timeit_printlocalstimeit_print_wrapper) | `nested_function` | `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L109` | 10 |

### `krrood/krrood-random-events` (2)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`Polytope.as_box_polytope`](krrood/krrood-random-events/modules/krrood/random_events/polytope.md#polytopeas_box_polytope) | `method` | `krrood/krrood-random-events/src/krrood/random_events/polytope.py:L119` | 6 |
| [`Event.update_simple_set_example`](krrood/krrood-random-events/modules/krrood/random_events/product_algebra.md#eventupdate_simple_set_example) | `method` | `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L397` | 10 |

### `krrood/krrood-rdr` (53)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`CallableExpression.update_user_input_from_file`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/callable_expression.md#callableexpressionupdate_user_input_from_file) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L238` | 14 |
| [`CallableExpression.write_to_python_file`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/callable_expression.md#callableexpressionwrite_to_python_file) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:L253` | 18 |
| [`Case.from_obj`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/case.md#casefrom_obj) | `classmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L61` | 13 |
| [`CaseAttributeValue.__hash__`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/case.md#caseattributevalue__hash__) | `dunder` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L160` | 2 |
| [`CaseAttribute.from_obj`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/case.md#caseattributefrom_obj) | `classmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L178` | 2 |
| [`CaseAttribute.as_dict`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/case.md#caseattributeas_dict) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L182` | 7 |
| [`RDRConclusion.__hash__`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/dataclasses.md#rdrconclusion__hash__) | `dunder` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L415` | 2 |
| [`RDRConclusion.__eq__`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/dataclasses.md#rdrconclusion__eq__) | `dunder` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L418` | 4 |
| [`Category.from_strs`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/enums.md#categoryfrom_strs) | `classmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L77` | 2 |
| [`Category.as_dict`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/enums.md#categoryas_dict) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L81` | 2 |
| [`RDREdge.from_value`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/enums.md#rdredgefrom_value) | `classmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L163` | 10 |
| [`FieldInfo.__init__`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#fieldinfo__init__) | `dunder` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L73` | 31 |
| [`FieldInfo.is_builtin_class`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#fieldinfois_builtin_class) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L106` | 2 |
| [`FieldInfo.is_container_of_builtin`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#fieldinfois_container_of_builtin) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L110` | 2 |
| [`FieldInfo.is_type_type`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#fieldinfois_type_type) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L114` | 2 |
| [`FieldInfo.is_enum`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#fieldinfois_enum) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L118` | 2 |
| [`FieldInfo.is_datetime`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#fieldinfois_datetime) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L122` | 2 |
| [`is_container`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/datastructures/field_info.md#is_container) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L126` | 8 |
| [`Expert._save_to_json`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/experts.md#expert_save_to_json) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:L167` | 14 |
| [`load_or_create_func_rdr_model`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/helpers.md#load_or_create_func_rdr_model) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L113` | 19 |
| [`MockRDRDecorator.__init__`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/helpers.md#mockrdrdecorator__init__) | `dunder` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L239` | 2 |
| [`MockRDRDecorator.decorator`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/helpers.md#mockrdrdecoratordecorator) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L243` | 15 |
| [`MockRDRDecorator.decorator.<locals>.wrapper`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/helpers.md#mockrdrdecoratordecoratorlocalswrapper) | `nested_function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L245` | 11 |
| [`RippleDownRules.get_contributing_rules`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#rippledownrulesget_contributing_rules) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L209` | 9 |
| [`RippleDownRules.get_generated_defs_file_path`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#rippledownrulesget_generated_defs_file_path) | `classmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L619` | 10 |
| [`RDRWithCodeWriter.start_rule_type`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#rdrwithcodewriterstart_rule_type) | `abstract_staticmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1291` | 5 |
| [`SingleClassRDR.start_rule_type`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#singleclassrdrstart_rule_type) | `staticmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1463` | 5 |
| [`MultiClassRDR.last_top_rule`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#multiclassrdrlast_top_rule) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1682` | 8 |
| [`MultiClassRDR.start_rule_type`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr.md#multiclassrdrstart_rule_type) | `staticmethod` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:L1807` | 5 |
| [`RDRDecorator.decorator`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr_decorators.md#rdrdecoratordecorator) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L163` | 88 |
| [`RDRDecorator.decorator.<locals>.wrapper`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr_decorators.md#rdrdecoratordecoratorlocalswrapper) | `nested_function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L166` | 81 |
| [`RDRDecorator.decorator.wrapper.<locals>.fit`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rdr_decorators.md#rdrdecoratordecoratorwrapperlocalsfit) | `nested_function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L190` | 24 |
| [`Rule.children`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rules.md#rulechildren) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L99` | 6 |
| [`Rule.color`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rules.md#rulecolor) | `property` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L158` | 12 |
| [`Rule._post_detach`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/rules.md#rule_post_detach) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:L190` | 7 |
| [`MyMagics.edit`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md#mymagicsedit) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L41` | 6 |
| [`MyMagics.load`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md#mymagicsload) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L49` | 9 |
| [`MyMagics.current_value`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md#mymagicscurrent_value) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L60` | 8 |
| [`MyMagics.show_rule_tree`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md#mymagicsshow_rule_tree) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L70` | 13 |
| [`MyMagics.help`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/user_interface/ipython_custom_shell.md#mymagicshelp) | `method` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L85` | 19 |
| [`IDGenerator.__call__`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#idgenerator__call__) | `dunder` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L98` | 9 |
| [`filter_data`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#filter_data) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L109` | 15 |
| [`ask_llm`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#ask_llm) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L458` | 14 |
| [`capture_variable_assignment`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#capture_variable_assignment) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L606` | 20 |
| [`get_func_rdr_model_path`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_func_rdr_model_path) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L628` | 14 |
| [`get_function_representation`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_function_representation) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L711` | 13 |
| [`get_type_from_string`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_type_from_string) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L796` | 24 |
| [`get_full_class_name`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_full_class_name) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L822` | 9 |
| [`recursive_subclasses`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#recursive_subclasses) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L833` | 10 |
| [`get_attribute_name`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_attribute_name) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1090` | 26 |
| [`get_attribute_values_transitively`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_attribute_values_transitively) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1170` | 26 |
| [`get_all_subclasses`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#get_all_subclasses) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1215` | 12 |
| [`make_value_or_raise_error`](krrood/krrood-rdr/modules/krrood/ripple_down_rules/utils.md#make_value_or_raise_error) | `function` | `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1245` | 12 |

### `krrood/krrood-rustworkx-utils` (5)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`GraphLayoutOptions.add_new_options`](krrood/krrood-rustworkx-utils/modules/krrood/rustworkx_utils/graph_visualizer_base.md#graphlayoutoptionsadd_new_options) | `method` | `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L102` | 2 |
| [`RWXNode.remove`](krrood/krrood-rustworkx-utils/modules/krrood/rustworkx_utils/rxnode.md#rwxnoderemove) | `method` | `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L50` | 2 |
| [`RWXNode.remove_child`](krrood/krrood-rustworkx-utils/modules/krrood/rustworkx_utils/rxnode.md#rwxnoderemove_child) | `method` | `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L56` | 2 |
| [`RWXNode.ancestors`](krrood/krrood-rustworkx-utils/modules/krrood/rustworkx_utils/rxnode.md#rwxnodeancestors) | `property` | `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L63` | 3 |
| [`RWXNode.leaves`](krrood/krrood-rustworkx-utils/modules/krrood/rustworkx_utils/rxnode.md#rwxnodeleaves) | `property` | `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:L100` | 4 |

### `krrood/krrood-serialization` (1)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`ObjectReference.resolve`](krrood/krrood-serialization/modules/krrood/adapters/object_reference.md#objectreferenceresolve) | `abstractmethod` | `krrood/krrood-serialization/src/krrood/adapters/object_reference.py:L57` | 7 |

### `krrood/krrood-symbolic-math` (15)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`_Layout.is_empty_result`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#_layoutis_empty_result) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L162` | 2 |
| [`SymbolicMathType.flatten`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#symbolicmathtypeflatten) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L643` | 10 |
| [`Scalar.is_not_true`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#scalaris_not_true) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1158` | 5 |
| [`Scalar.is_not_false`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#scalaris_not_false) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1172` | 5 |
| [`Scalar.is_unknown`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#scalaris_unknown) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1178` | 7 |
| [`Vector.zeros`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#vectorzeros) | `classmethod` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1538` | 2 |
| [`Vector.ones`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#vectorones) | `classmethod` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1542` | 2 |
| [`Vector.concatenate`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#vectorconcatenate) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1653` | 10 |
| [`Matrix.ones`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#matrixones) | `classmethod` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1855` | 5 |
| [`Matrix.tri`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#matrixtri) | `classmethod` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1862` | 5 |
| [`Matrix.remove`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#matrixremove) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1935` | 8 |
| [`Matrix.sum`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#matrixsum) | `method` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1944` | 5 |
| [`diag`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#diag) | `function` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2196` | 8 |
| [`dot`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#dot) | `function` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2304` | 11 |
| [`solve_for`](krrood/krrood-symbolic-math/modules/krrood/symbolic_math/symbolic_math.md#solve_for) | `function` | `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2385` | 45 |

### `robokudo` (55)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`AnnotationStorageWriter.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/annotation_writer.md#annotationstoragewriterdescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/annotation_writer.py:L38` | 6 |
| [`CLIPAnnotator.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/clip_annotator.md#clipannotatordescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/clip_annotator.py:L42` | 21 |
| [`ClusterColorAnnotator.count_colors`](robokudo/modules/robokudo/annotators/cluster_color.md#clustercolorannotatorcount_colors) | `method` | `robokudo/src/robokudo/annotators/cluster_color.py:L274` | 86 |
| [`ClusterColorAnnotator.count_colors.<locals>.split`](robokudo/modules/robokudo/annotators/cluster_color.md#clustercolorannotatorcount_colorslocalssplit) | `nested_function` | `robokudo/src/robokudo/annotators/cluster_color.py:L297` | 4 |
| [`ClusterPositionAnnotator.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/cluster_position.md#clusterpositionannotatordescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/cluster_position.py:L67` | 10 |
| [`BaseAnnotator.init_time_recording`](robokudo/modules/robokudo/annotators/core.md#baseannotatorinit_time_recording) | `method` | `robokudo/src/robokudo/annotators/core.py:L361` | 6 |
| [`BaseAnnotator.set_time_recording`](robokudo/modules/robokudo/annotators/core.md#baseannotatorset_time_recording) | `method` | `robokudo/src/robokudo/annotators/core.py:L368` | 9 |
| [`BaseAnnotator.update_published_variable`](robokudo/modules/robokudo/annotators/core.md#baseannotatorupdate_published_variable) | `method` | `robokudo/src/robokudo/annotators/core.py:L406` | 10 |
| [`FoundationPoseAnnotator.__post_init__`](robokudo/modules/robokudo/annotators/foundation_pose.md#foundationposeannotator__post_init__) | `dunder` | `robokudo/src/robokudo/annotators/foundation_pose.py:L829` | 13 |
| [`FoundationPoseEstimator.__post_init__`](robokudo/modules/robokudo/annotators/foundation_pose_estimator.md#foundationposeestimator__post_init__) | `dunder` | `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L93` | 12 |
| [`HumanAndPoseAnnotator.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/human_and_pose.md#humanandposeannotatordescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/human_and_pose.py:L198` | 86 |
| [`OpenVocabularyObjectDetectionAnnotator.__post_init__`](robokudo/modules/robokudo/annotators/open_vocabulary_object_detection_annotator.md#openvocabularyobjectdetectionannotator__post_init__) | `dunder` | `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L181` | 16 |
| [`PointCloudClusterExtractor.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/pointcloud_cluster_extractor.md#pointcloudclusterextractordescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L174` | 20 |
| [`StaticObjectDetectorAnnotator.get_rotation_list_based_on_parameters`](robokudo/modules/robokudo/annotators/static_object_detector.md#staticobjectdetectorannotatorget_rotation_list_based_on_parameters) | `method` | `robokudo/src/robokudo/annotators/static_object_detector.py:L520` | 26 |
| [`_MergedDescriptorEntities.clear`](robokudo/modules/robokudo/annotators/world_descriptor_bootstrap.md#_mergeddescriptorentitiesclear) | `method` | `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L43` | 8 |
| [`YoloAnnotator.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/yolo_annotator.md#yoloannotatordescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/yolo_annotator.py:L114` | 83 |
| [`ZeroShotClassificationAnnotator.Descriptor.Parameters.__init__`](robokudo/modules/robokudo/annotators/zero_shot_classification_annotator.md#zeroshotclassificationannotatordescriptorparameters__init__) | `dunder` | `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L45` | 30 |
| [`GoalCanceled.__init__`](robokudo/modules/robokudo/behaviours/goal_canceled.md#goalcanceled__init__) | `dunder` | `robokudo/src/robokudo/behaviours/goal_canceled.py:L36` | 7 |
| [`HsrHandCameraConfig.registry_name`](robokudo/modules/robokudo/descriptors/camera_configs/config_hsr_handcam.md#hsrhandcameraconfigregistry_name) | `classproperty` | `robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py:L37` | 5 |
| [`stringify_dot_tree`](robokudo/modules/robokudo/display.md#stringify_dot_tree) | `function` | `robokudo/src/robokudo/display.py:L276` | 9 |
| [`non_query_pipeline_init`](robokudo/modules/robokudo/idioms.md#non_query_pipeline_init) | `function` | `robokudo/src/robokudo/idioms.py:L22` | 16 |
| [`KinectCameraInterface.get_node`](robokudo/modules/robokudo/io/camera_interface.md#kinectcamerainterfaceget_node) | `method` | `robokudo/src/robokudo/io/camera_interface.py:L889` | 2 |
| [`KinectCameraInterface.blackhole_callback`](robokudo/modules/robokudo/io/camera_interface.md#kinectcamerainterfaceblackhole_callback) | `method` | `robokudo/src/robokudo/io/camera_interface.py:L892` | 8 |
| [`CASViewCodecRegistry.encode_views`](robokudo/modules/robokudo/io/cas_view_codecs.md#casviewcodecregistryencode_views) | `method` | `robokudo/src/robokudo/io/cas_view_codecs.py:L697` | 12 |
| [`CASViewCodecRegistry.decode_views`](robokudo/modules/robokudo/io/cas_view_codecs.md#casviewcodecregistrydecode_views) | `method` | `robokudo/src/robokudo/io/cas_view_codecs.py:L710` | 15 |
| [`Storage.is_blacklisted`](robokudo/modules/robokudo/io/storage.md#storageis_blacklisted) | `staticmethod` | `robokudo/src/robokudo/io/storage.py:L85` | 8 |
| [`Storage.ListReader.__init__`](robokudo/modules/robokudo/io/storage.md#storagelistreader__init__) | `dunder` | `robokudo/src/robokudo/io/storage.py:L120` | 21 |
| [`ResultQueue.put`](robokudo/modules/robokudo/scripts/query_test_client.md#resultqueueput) | `method` | `robokudo/src/robokudo/scripts/query_test_client.py:L43` | 5 |
| [`SubtreeInterface.name`](robokudo/modules/robokudo/subtree.md#subtreeinterfacename) | `method` | `robokudo/src/robokudo/subtree.py:L19` | 5 |
| [`SubtreeInterface.implementation`](robokudo/modules/robokudo/subtree.md#subtreeinterfaceimplementation) | `method` | `robokudo/src/robokudo/subtree.py:L25` | 5 |
| [`Parallel.tick`](robokudo/modules/robokudo/tree_components/better_parallel.md#paralleltick) | `method` | `robokudo/src/robokudo/tree_components/better_parallel.py:L117` | 44 |
| [`SIFTAnnotation.cv2_keypoints`](robokudo/modules/robokudo/types/annotation.md#siftannotationcv2_keypoints) | `method` | `robokudo/src/robokudo/types/annotation.py:L343` | 2 |
| [`Annotation2AnnotationConverter.can_convert`](robokudo/modules/robokudo/utils/annotation_conversion.md#annotation2annotationconvertercan_convert) | `abstractmethod` | `robokudo/src/robokudo/utils/annotation_conversion.py:L53` | 14 |
| [`Annotation2ODConverter.can_convert`](robokudo/modules/robokudo/utils/annotation_conversion.md#annotation2odconvertercan_convert) | `abstractmethod` | `robokudo/src/robokudo/utils/annotation_conversion.py:L89` | 9 |
| [`ModuleLoader.get_file_paths`](robokudo/modules/robokudo/utils/module_loader.md#moduleloaderget_file_paths) | `method` | `robokudo/src/robokudo/utils/module_loader.py:L293` | 35 |
| [`region_marker_array`](robokudo/modules/robokudo/utils/region.md#region_marker_array) | `function` | `robokudo/src/robokudo/utils/region.py:L117` | 13 |
| [`run_tree_once`](robokudo/modules/robokudo/utils/tree_execution.md#run_tree_once) | `function` | `robokudo/src/robokudo/utils/tree_execution.py:L105` | 42 |
| [`run_tree_once.<locals>.stop_condition`](robokudo/modules/robokudo/utils/tree_execution.md#run_tree_oncelocalsstop_condition) | `nested_function` | `robokudo/src/robokudo/utils/tree_execution.py:L135` | 10 |
| [`run_tree_until_successful_cas_count`](robokudo/modules/robokudo/utils/tree_execution.md#run_tree_until_successful_cas_count) | `function` | `robokudo/src/robokudo/utils/tree_execution.py:L149` | 50 |
| [`run_tree_until_successful_cas_count.<locals>.stop_condition`](robokudo/modules/robokudo/utils/tree_execution.md#run_tree_until_successful_cas_countlocalsstop_condition) | `nested_function` | `robokudo/src/robokudo/utils/tree_execution.py:L177` | 19 |
| [`convert_ros_to_cv_image`](robokudo/modules/robokudo/utils/type_conversion.md#convert_ros_to_cv_image) | `function` | `robokudo/src/robokudo/utils/type_conversion.py:L183` | 10 |
| [`convert_cv_to_ros_image`](robokudo/modules/robokudo/utils/type_conversion.md#convert_cv_to_ros_image) | `function` | `robokudo/src/robokudo/utils/type_conversion.py:L195` | 12 |
| [`CVVisualizer.notify`](robokudo/modules/robokudo/vis/cv_visualizer.md#cvvisualizernotify) | `method` | `robokudo/src/robokudo/vis/cv_visualizer.py:L145` | 12 |
| [`O3DVisualizer.notify`](robokudo/modules/robokudo/vis/multiprocessed_o3d_visualizer.md#o3dvisualizernotify) | `method` | `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L72` | 11 |
| [`Geometry3DMemoryMap.from_geometry_dict`](robokudo/modules/robokudo/vis/multiprocessed_o3d_visualizer.md#geometry3dmemorymapfrom_geometry_dict) | `classmethod` | `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L481` | 8 |
| [`Geometry3DMemoryMapFactory.has_proxy`](robokudo/modules/robokudo/vis/multiprocessed_o3d_visualizer.md#geometry3dmemorymapfactoryhas_proxy) | `classmethod` | `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1140` | 7 |
| [`SharedMemoryManager.extend`](robokudo/modules/robokudo/vis/multiprocessed_o3d_visualizer.md#sharedmemorymanagerextend) | `method` | `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1234` | 13 |
| [`MultiprocessedViewer3D._read_manager`](robokudo/modules/robokudo/vis/multiprocessed_o3d_visualizer.md#multiprocessedviewer3d_read_manager) | `property` | `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:L1497` | 3 |
| [`O3DVisualizer.notify`](robokudo/modules/robokudo/vis/o3d_visualizer.md#o3dvisualizernotify) | `method` | `robokudo/src/robokudo/vis/o3d_visualizer.py:L54` | 12 |
| [`SharedROSVisualizer.notify`](robokudo/modules/robokudo/vis/ros_visualizer.md#sharedrosvisualizernotify) | `method` | `robokudo/src/robokudo/vis/ros_visualizer.py:L102` | 12 |
| [`AllAnnotatorROSVisualizer.notify`](robokudo/modules/robokudo/vis/ros_visualizer.md#allannotatorrosvisualizernotify) | `method` | `robokudo/src/robokudo/vis/ros_visualizer.py:L194` | 12 |
| [`Visualizer.Observer.notify`](robokudo/modules/robokudo/vis/visualizer.md#visualizerobservernotify) | `method` | `robokudo/src/robokudo/vis/visualizer.py:L68` | 10 |
| [`Visualizer.SharedState.__init__`](robokudo/modules/robokudo/vis/visualizer.md#visualizersharedstate__init__) | `dunder` | `robokudo/src/robokudo/vis/visualizer.py:L90` | 9 |
| [`Visualizer.insert_input`](robokudo/modules/robokudo/vis/visualizer.md#visualizerinsert_input) | `method` | `robokudo/src/robokudo/vis/visualizer.py:L201` | 6 |
| [`Visualizer.activate_update_output`](robokudo/modules/robokudo/vis/visualizer.md#visualizeractivate_update_output) | `method` | `robokudo/src/robokudo/vis/visualizer.py:L208` | 6 |

### `root/cognitive_robot_abstract_machine` (1)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`OrmInterface.remove`](root/modules/cognitive_robot_abstract_machine/orm_interfaces.md#orminterfaceremove) | `method` | `cognitive_robot_abstract_machine/orm_interfaces.py:L294` | 6 |

### `root/top_level` (1)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`CRAMLiveSessionSkill.path`](root/modules/agent_skills.md#cramlivesessionskillpath) | `classproperty` | `agent_skills.py:L130` | 2 |

### `segmind` (10)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`EventWithTrackedObjects.object_tracker`](segmind/modules/segmind/datastructures/events.md#eventwithtrackedobjectsobject_tracker) | `cached_property` | `segmind/src/segmind/datastructures/events.py:L73` | 5 |
| [`EventWithTrackedObjects.with_object_tracker`](segmind/modules/segmind/datastructures/events.md#eventwithtrackedobjectswith_object_tracker) | `cached_property` | `segmind/src/segmind/datastructures/events.py:L80` | 9 |
| [`InsertionEvent.through_hole`](segmind/modules/segmind/datastructures/events.md#insertioneventthrough_hole) | `property` | `segmind/src/segmind/datastructures/events.py:L301` | 2 |
| [`EpisodePlayer.pause_resume`](segmind/modules/segmind/episode_player.md#episodeplayerpause_resume) | `classmethod` | `segmind/src/segmind/episode_player.py:L203` | 9 |
| [`EventLogger.reset`](segmind/modules/segmind/event_logger.md#eventloggerreset) | `method` | `segmind/src/segmind/event_logger.py:L96` | 5 |
| [`EventLogger.plot_events`](segmind/modules/segmind/event_logger.md#eventloggerplot_events) | `method` | `segmind/src/segmind/event_logger.py:L174` | 6 |
| [`EventLogger.get_next_event`](segmind/modules/segmind/event_logger.md#eventloggerget_next_event) | `method` | `segmind/src/segmind/event_logger.py:L196` | 10 |
| [`EventLogger.join`](segmind/modules/segmind/event_logger.md#eventloggerjoin) | `method` | `segmind/src/segmind/event_logger.py:L207` | 13 |
| [`JSONPlayer.get_joint_states`](segmind/modules/segmind/players/json_player.md#jsonplayerget_joint_states) | `method` | `segmind/src/segmind/players/json_player.py:L136` | 2 |
| [`PropagatingThread.stop`](segmind/modules/segmind/utils.md#propagatingthreadstop) | `method` | `segmind/src/segmind/utils.py:L36` | 6 |

### `semantic_digital_twin` (144)

| Callable | Kind | Source | LOC |
|---|---|---|---:|
| [`ArtVipDatasetLoader.available_objects`](semantic_digital_twin/modules/semantic_digital_twin/adapters/artvip_dataset/loader.md#artvipdatasetloaderavailable_objects) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L80` | 12 |
| [`InertialConverter.__post_init__`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#inertialconverter__post_init__) | `dunder` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L347` | 6 |
| [`InertialConverter._update_quaternion`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#inertialconverter_update_quaternion) | `staticmethod` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L355` | 20 |
| [`MultiSim.pause_simulation`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#multisimpause_simulation) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4957` | 6 |
| [`MultiSim.unpause_simulation`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#multisimunpause_simulation) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4964` | 6 |
| [`MultiSim.reset_simulation`](semantic_digital_twin/modules/semantic_digital_twin/adapters/multi_sim.md#multisimreset_simulation) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4971` | 5 |
| [`PartFindingRequestHandler.do_GET`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/server.md#partfindingrequesthandlerdo_get) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L319` | 8 |
| [`PartFindingRequestHandler.do_POST`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/server.md#partfindingrequesthandlerdo_post) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L328` | 23 |
| [`PartFindingRequestHandler.log_message`](semantic_digital_twin/modules/semantic_digital_twin/adapters/part_finding/server.md#partfindingrequesthandlerlog_message) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:L352` | 2 |
| [`PartNetMobilityDatasetLoader._create_python_file_with_semantic_annotations_from_dataset`](semantic_digital_twin/modules/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.md#partnetmobilitydatasetloader_create_python_file_with_semantic_annotations_from_dataset) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L137` | 52 |
| [`MessageConverter.output_type`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/msg_converter.md#messageconverteroutput_type) | `property` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L42` | 5 |
| [`TFWrapper.get_full_frame_names`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/tfwrapper.md#tfwrapperget_full_frame_names) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L98` | 21 |
| [`TFWrapper.transform_msg`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/tfwrapper.md#tfwrappertransform_msg) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L171` | 21 |
| [`TFWrapper.lookup_point`](semantic_digital_twin/modules/semantic_digital_twin/adapters/ros/tfwrapper.md#tfwrapperlookup_point) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L288` | 18 |
| [`Sage10kDatasetLoader._delete_assets`](semantic_digital_twin/modules/semantic_digital_twin/adapters/sage_10k_dataset/loader.md#sage10kdatasetloader_delete_assets) | `method` | `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L105` | 14 |
| [`ClosestPoints.reverse`](semantic_digital_twin/modules/semantic_digital_twin/collision_checking/collision_detector.md#closestpointsreverse) | `method` | `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L103` | 13 |
| [`CollisionDetectorModelUpdater.compute`](semantic_digital_twin/modules/semantic_digital_twin/collision_checking/collision_detector.md#collisiondetectormodelupdatercompute) | `method` | `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L171` | 2 |
| [`CollisionDetector.get_collision_fk`](semantic_digital_twin/modules/semantic_digital_twin/collision_checking/collision_detector.md#collisiondetectorget_collision_fk) | `method` | `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:L219` | 2 |
| [`CollisionManager.has_consumers`](semantic_digital_twin/modules/semantic_digital_twin/collision_checking/collision_manager.md#collisionmanagerhas_consumers) | `method` | `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:L170` | 2 |
| [`JointState.from_lists`](semantic_digital_twin/modules/semantic_digital_twin/datastructures/joint_state.md#jointstatefrom_lists) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/datastructures/joint_state.py:L145` | 2 |
| [`InputSynchronizer.close`](semantic_digital_twin/modules/semantic_digital_twin/input_synchronization.md#inputsynchronizerclose) | `method` | `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:L48` | 7 |
| [`PoseMapping.from_point_mapping_quaternion_mapping`](semantic_digital_twin/modules/semantic_digital_twin/orm/model.md#posemappingfrom_point_mapping_quaternion_mapping) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L415` | 27 |
| [`TrimeshType.process_bind_param`](semantic_digital_twin/modules/semantic_digital_twin/orm/model.md#trimeshtypeprocess_bind_param) | `method` | `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L508` | 3 |
| [`TrimeshType.process_result_value`](semantic_digital_twin/modules/semantic_digital_twin/orm/model.md#trimeshtypeprocess_result_value) | `method` | `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L512` | 5 |
| [`persistent_database_available`](semantic_digital_twin/modules/semantic_digital_twin/orm/utils.md#persistent_database_available) | `function` | `semantic_digital_twin/src/semantic_digital_twin/orm/utils.py:L11` | 24 |
| [`allclose`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/predicates.md#allclose) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:L733` | 5 |
| [`CaseReasoner.reason`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/reasoner.md#casereasonerreason) | `method` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/reasoner.py:L57` | 10 |
| [`is_body_gripped`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/robot_predicates.md#is_body_gripped) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L172` | 14 |
| [`classify`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.md#classify) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:L33` | 127 |
| [`conditions_111115858654502671279494400838612635168`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_111115858654502671279494400838612635168) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L56` | 8 |
| [`conditions_111115858654502671279494400838612635168.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_111115858654502671279494400838612635168localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L57` | 5 |
| [`conclusion_111115858654502671279494400838612635168`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_111115858654502671279494400838612635168) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L66` | 8 |
| [`conclusion_111115858654502671279494400838612635168.<locals>.get_handles`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_111115858654502671279494400838612635168localsget_handles) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L67` | 5 |
| [`conditions_248676565933633239858802311504377126882`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_248676565933633239858802311504377126882) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L76` | 18 |
| [`conditions_248676565933633239858802311504377126882.<locals>.world_holds_sliders`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_248676565933633239858802311504377126882localsworld_holds_sliders) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L81` | 11 |
| [`conclusion_248676565933633239858802311504377126882`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_248676565933633239858802311504377126882) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L96` | 8 |
| [`conclusion_248676565933633239858802311504377126882.<locals>.get_drawers_without_a_handle`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_248676565933633239858802311504377126882localsget_drawers_without_a_handle) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L97` | 5 |
| [`conditions_317079062995625045064213599855869838805`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_317079062995625045064213599855869838805) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L106` | 18 |
| [`conditions_317079062995625045064213599855869838805.<locals>.world_holds_hinges`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_317079062995625045064213599855869838805localsworld_holds_hinges) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L111` | 11 |
| [`conclusion_317079062995625045064213599855869838805`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_317079062995625045064213599855869838805) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L126` | 8 |
| [`conclusion_317079062995625045064213599855869838805.<locals>.get_doors_without_a_handle`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_317079062995625045064213599855869838805localsget_doors_without_a_handle) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L127` | 5 |
| [`conditions_326953014145210418398679055851359282662`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_326953014145210418398679055851359282662) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L136` | 8 |
| [`conditions_326953014145210418398679055851359282662.<locals>.world_holds_handles`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_326953014145210418398679055851359282662localsworld_holds_handles) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L137` | 5 |
| [`conclusion_326953014145210418398679055851359282662`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_326953014145210418398679055851359282662) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L146` | 8 |
| [`conclusion_326953014145210418398679055851359282662.<locals>.get_drawers_with_a_handle`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_326953014145210418398679055851359282662localsget_drawers_with_a_handle) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L147` | 5 |
| [`conditions_218985522231414995632246132988515574217`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_218985522231414995632246132988515574217) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L156` | 8 |
| [`conditions_218985522231414995632246132988515574217.<locals>.world_holds_handles`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_218985522231414995632246132988515574217localsworld_holds_handles) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L157` | 5 |
| [`conclusion_218985522231414995632246132988515574217`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_218985522231414995632246132988515574217) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L166` | 8 |
| [`conclusion_218985522231414995632246132988515574217.<locals>.get_doors_with_a_handle`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_218985522231414995632246132988515574217localsget_doors_with_a_handle) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L167` | 5 |
| [`conditions_26541319268144667585806659965812960774`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_26541319268144667585806659965812960774) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L176` | 9 |
| [`conditions_26541319268144667585806659965812960774.<locals>.world_holds_openable_parts`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_26541319268144667585806659965812960774localsworld_holds_openable_parts) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L177` | 6 |
| [`conclusion_26541319268144667585806659965812960774`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_26541319268144667585806659965812960774) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L187` | 8 |
| [`conclusion_26541319268144667585806659965812960774.<locals>.get_wardrobes`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_26541319268144667585806659965812960774localsget_wardrobes) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L188` | 5 |
| [`conditions_158937834096912333482822714868490776940`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_158937834096912333482822714868490776940) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L197` | 9 |
| [`conditions_158937834096912333482822714868490776940.<locals>.world_holds_openable_parts`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_158937834096912333482822714868490776940localsworld_holds_openable_parts) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L198` | 6 |
| [`conclusion_158937834096912333482822714868490776940`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_158937834096912333482822714868490776940) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L208` | 8 |
| [`conclusion_158937834096912333482822714868490776940.<locals>.get_dishwashers`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_158937834096912333482822714868490776940localsget_dishwashers) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L209` | 5 |
| [`conditions_316106723856289315485855687643584759560`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_316106723856289315485855687643584759560) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L218` | 9 |
| [`conditions_316106723856289315485855687643584759560.<locals>.world_holds_openable_parts`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_316106723856289315485855687643584759560localsworld_holds_openable_parts) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L219` | 6 |
| [`conclusion_316106723856289315485855687643584759560`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_316106723856289315485855687643584759560) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L229` | 8 |
| [`conclusion_316106723856289315485855687643584759560.<locals>.get_fridges`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_316106723856289315485855687643584759560localsget_fridges) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L230` | 5 |
| [`conditions_273868058932563223747162125459578705794`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_273868058932563223747162125459578705794) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L239` | 9 |
| [`conditions_273868058932563223747162125459578705794.<locals>.world_holds_openable_parts`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_273868058932563223747162125459578705794localsworld_holds_openable_parts) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L240` | 6 |
| [`conclusion_273868058932563223747162125459578705794`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_273868058932563223747162125459578705794) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L250` | 8 |
| [`conclusion_273868058932563223747162125459578705794.<locals>.get_cabinets`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_273868058932563223747162125459578705794localsget_cabinets) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L251` | 5 |
| [`conditions_48470732943666389031275241446759040158`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_48470732943666389031275241446759040158) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L260` | 8 |
| [`conditions_48470732943666389031275241446759040158.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_48470732943666389031275241446759040158localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L261` | 5 |
| [`conclusion_48470732943666389031275241446759040158`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_48470732943666389031275241446759040158) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L270` | 8 |
| [`conclusion_48470732943666389031275241446759040158.<locals>.get_ovens`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_48470732943666389031275241446759040158localsget_ovens) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L271` | 5 |
| [`conditions_30511584820652557323555645212699735534`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_30511584820652557323555645212699735534) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L280` | 8 |
| [`conditions_30511584820652557323555645212699735534.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_30511584820652557323555645212699735534localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L281` | 5 |
| [`conclusion_30511584820652557323555645212699735534`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_30511584820652557323555645212699735534) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L290` | 8 |
| [`conclusion_30511584820652557323555645212699735534.<locals>.get_sinks`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_30511584820652557323555645212699735534localsget_sinks) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L291` | 5 |
| [`conditions_53140626725687000784569602523600018998`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_53140626725687000784569602523600018998) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L300` | 8 |
| [`conditions_53140626725687000784569602523600018998.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_53140626725687000784569602523600018998localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L301` | 5 |
| [`conclusion_53140626725687000784569602523600018998`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_53140626725687000784569602523600018998) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L310` | 8 |
| [`conclusion_53140626725687000784569602523600018998.<locals>.get_cooktops`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_53140626725687000784569602523600018998localsget_cooktops) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L311` | 5 |
| [`conditions_91766461504596272560719260519280649820`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_91766461504596272560719260519280649820) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L320` | 8 |
| [`conditions_91766461504596272560719260519280649820.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_91766461504596272560719260519280649820localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L321` | 5 |
| [`conclusion_91766461504596272560719260519280649820`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_91766461504596272560719260519280649820) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L330` | 8 |
| [`conclusion_91766461504596272560719260519280649820.<locals>.get_counter_tops`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_91766461504596272560719260519280649820localsget_counter_tops) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L331` | 5 |
| [`conditions_64426787522073749385484386687820455248`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_64426787522073749385484386687820455248) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L340` | 8 |
| [`conditions_64426787522073749385484386687820455248.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_64426787522073749385484386687820455248localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L341` | 5 |
| [`conclusion_64426787522073749385484386687820455248`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_64426787522073749385484386687820455248) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L350` | 8 |
| [`conclusion_64426787522073749385484386687820455248.<locals>.get_sofas`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_64426787522073749385484386687820455248localsget_sofas) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L351` | 5 |
| [`conditions_127273513110689344453536255694523763442`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_127273513110689344453536255694523763442) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L360` | 8 |
| [`conditions_127273513110689344453536255694523763442.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_127273513110689344453536255694523763442localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L361` | 5 |
| [`conclusion_127273513110689344453536255694523763442`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_127273513110689344453536255694523763442) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L370` | 8 |
| [`conclusion_127273513110689344453536255694523763442.<locals>.get_walls`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_127273513110689344453536255694523763442localsget_walls) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L371` | 5 |
| [`conditions_66825188434526833455942009106856873396`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_66825188434526833455942009106856873396) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L380` | 8 |
| [`conditions_66825188434526833455942009106856873396.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_66825188434526833455942009106856873396localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L381` | 5 |
| [`conclusion_66825188434526833455942009106856873396`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_66825188434526833455942009106856873396) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L390` | 8 |
| [`conclusion_66825188434526833455942009106856873396.<locals>.get_shelf_layers`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_66825188434526833455942009106856873396localsget_shelf_layers) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L391` | 5 |
| [`conditions_129346935101384221720160031395011916810`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_129346935101384221720160031395011916810) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L400` | 8 |
| [`conditions_129346935101384221720160031395011916810.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_129346935101384221720160031395011916810localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L401` | 5 |
| [`conclusion_129346935101384221720160031395011916810`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_129346935101384221720160031395011916810) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L410` | 8 |
| [`conclusion_129346935101384221720160031395011916810.<locals>.get_coffee_machines`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_129346935101384221720160031395011916810localsget_coffee_machines) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L411` | 5 |
| [`conditions_269752152718035292505919835246449120303`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_269752152718035292505919835246449120303) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L420` | 8 |
| [`conditions_269752152718035292505919835246449120303.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_269752152718035292505919835246449120303localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L421` | 5 |
| [`conclusion_269752152718035292505919835246449120303`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_269752152718035292505919835246449120303) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L430` | 8 |
| [`conclusion_269752152718035292505919835246449120303.<locals>.get_coffee_tables`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_269752152718035292505919835246449120303localsget_coffee_tables) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L431` | 5 |
| [`conditions_206298218301184229027724450338144229416`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_206298218301184229027724450338144229416) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L440` | 8 |
| [`conditions_206298218301184229027724450338144229416.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_206298218301184229027724450338144229416localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L441` | 5 |
| [`conclusion_206298218301184229027724450338144229416`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_206298218301184229027724450338144229416) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L450` | 8 |
| [`conclusion_206298218301184229027724450338144229416.<locals>.get_side_tables`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_206298218301184229027724450338144229416localsget_side_tables) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L451` | 5 |
| [`conditions_289159079186754023252507394066467767351`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_289159079186754023252507394066467767351) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L460` | 8 |
| [`conditions_289159079186754023252507394066467767351.<locals>.world_holds_bodies`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conditions_289159079186754023252507394066467767351localsworld_holds_bodies) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L461` | 5 |
| [`conclusion_289159079186754023252507394066467767351`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_289159079186754023252507394066467767351) | `function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L470` | 8 |
| [`conclusion_289159079186754023252507394066467767351.<locals>.get_tables`](semantic_digital_twin/modules/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.md#conclusion_289159079186754023252507394066467767351localsget_tables) | `nested_function` | `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:L471` | 5 |
| [`InputSource.close`](semantic_digital_twin/modules/semantic_digital_twin/robots/input_source.md#inputsourceclose) | `method` | `semantic_digital_twin/src/semantic_digital_twin/robots/input_source.py:L16` | 6 |
| [`AbstractRobotPart.has_joint_state_of_type`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotparthas_joint_state_of_type) | `method` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L345` | 10 |
| [`AbstractRobot.validate`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotvalidate) | `method` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1443` | 39 |
| [`AbstractRobot.get_torso_if_specified`](semantic_digital_twin/modules/semantic_digital_twin/robots/robot_parts.md#abstractrobotget_torso_if_specified) | `method` | `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1674` | 8 |
| [`HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`](semantic_digital_twin/modules/semantic_digital_twin/semantic_annotations/mixins.md#hasrootkinematicstructureentityget_default_root_kinematic_structure_entity_specification) | `abstract_classmethod` | `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L194` | 27 |
| [`pr2_world`](semantic_digital_twin/modules/semantic_digital_twin/testing.md#pr2_world) | `function` | `semantic_digital_twin/src/semantic_digital_twin/testing.py:L314` | 17 |
| [`bpy_installed`](semantic_digital_twin/modules/semantic_digital_twin/utils.md#bpy_installed) | `function` | `semantic_digital_twin/src/semantic_digital_twin/utils.py:L94` | 7 |
| [`World.passive_degrees_of_freedom`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldpassive_degrees_of_freedom) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L855` | 12 |
| [`World.semantic_annotations_topologically_sorted`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldsemantic_annotations_topologically_sorted) | `property` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L956` | 6 |
| [`World.get_kinematic_structure_entity_in_branch_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_kinematic_structure_entity_in_branch_by_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1536` | 9 |
| [`World.get_semantic_annotations_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_semantic_annotations_by_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1617` | 6 |
| [`World.get_degrees_of_freedom_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_degrees_of_freedom_by_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1637` | 6 |
| [`World.get_connections_by_name`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldget_connections_by_name) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1645` | 2 |
| [`World.is_body_in_world`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldis_body_in_world) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1851` | 2 |
| [`World.is_actuator_in_world`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldis_actuator_in_world) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L1869` | 2 |
| [`World.is_body_controlled`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldis_body_controlled) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L2353` | 2 |
| [`World.compute_chain_reduced_to_controlled_connections`](semantic_digital_twin/modules/semantic_digital_twin/world.md#worldcompute_chain_reduced_to_controlled_connections) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world.py:L2363` | 38 |
| [`OmniDrive.get_free_variable_names`](semantic_digital_twin/modules/semantic_digital_twin/world_description/connections.md#omnidriveget_free_variable_names) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L932` | 2 |
| [`DifferentialDrive.get_free_variable_names`](semantic_digital_twin/modules/semantic_digital_twin/world_description/connections.md#differentialdriveget_free_variable_names) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L1072` | 2 |
| [`DegreeOfFreedomVariable.resolve`](semantic_digital_twin/modules/semantic_digital_twin/world_description/degree_of_freedom.md#degreeoffreedomvariableresolve) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:L62` | 2 |
| [`Color.PINK`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#colorpink) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L231` | 5 |
| [`Color.GREY`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#colorgrey) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L294` | 5 |
| [`Mesh.scale_mesh`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#meshscale_mesh) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L904` | 10 |
| [`Mesh.from_vertices_and_faces`](semantic_digital_twin/modules/semantic_digital_twin/world_description/geometry.md#meshfrom_vertices_and_faces) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1181` | 27 |
| [`translate_event_to`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/base.md#translate_event_to) | `function` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L105` | 36 |
| [`GraphOfBoundingBoxes.plot_and_show_free_space`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.md#graphofboundingboxesplot_and_show_free_space) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L231` | 4 |
| [`GraphOfBoundingBoxes.plot_and_show_occupied_space`](semantic_digital_twin/modules/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.md#graphofboundingboxesplot_and_show_occupied_space) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L248` | 4 |
| [`NPVector3.from_values`](semantic_digital_twin/modules/semantic_digital_twin/world_description/inertial_properties.md#npvector3from_values) | `classmethod` | `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L73` | 5 |
| [`CollisionBodyCollector.discover_vertex`](semantic_digital_twin/modules/semantic_digital_twin/world_description/visitors.md#collisionbodycollectordiscover_vertex) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L23` | 7 |
| [`CollisionBodyCollector.tree_edge`](semantic_digital_twin/modules/semantic_digital_twin/world_description/visitors.md#collisionbodycollectortree_edge) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L31` | 7 |
| [`ConnectionCollector.tree_edge`](semantic_digital_twin/modules/semantic_digital_twin/world_description/visitors.md#connectioncollectortree_edge) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/visitors.py:L49` | 5 |
| [`_attr_values`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_entity.md#_attr_values) | `function` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1335` | 34 |
| [`WorldState.values`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstatevalues) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L233` | 3 |
| [`WorldState.to_position_dict`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstateto_position_dict) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L262` | 8 |
| [`WorldStateTrajectory.items`](semantic_digital_twin/modules/semantic_digital_twin/world_description/world_state.md#worldstatetrajectoryitems) | `method` | `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:L692` | 3 |
