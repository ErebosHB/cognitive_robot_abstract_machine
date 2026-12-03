[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.ros2_tools.force_torque_filter_node`

- **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py) (610 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 6 classes, 1 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Implements a standalone ROS 2 signal-processing node (`ForceTorqueFilterNode`) and composable 6-axis filtering pipeline (`FilterConfig`, `OffsetEstimator`, `LowPassButterworthFilter`, `DerivativeEstimator`, `WrenchProcessor`) for `geometry_msgs/WrenchStamped` streams. Subscribes to raw force-torque topics, removes drift via per-axis EWMA offset estimation, applies SOS Butterworth low-pass filtering, computes timestamp-differentiated smoothed first derivatives, suppresses startup transients via a configurable `warmup_samples` gate, and publishes both filtered and derivative wrench topics.

> **Module docstring:** ROS 2 node and utilities to filter and differentiate force-torque signals.

Provides a configurable low-pass filtering pipeline with optional offset
removal and a smoothed first derivative for six-axis wrench data.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`FilterConfig`](#class-filterconfig) (7 methods), [`OffsetEstimator`](#class-offsetestimator) (1 methods), [`LowPassButterworthFilter`](#class-lowpassbutterworthfilter) (2 methods), [`DerivativeEstimator`](#class-derivativeestimator) (1 methods), [`WrenchProcessor`](#class-wrenchprocessor) (4 methods), [`ForceTorqueFilterNode`](#class-forcetorquefilternode) (2 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L593-L606`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L593-L606) (14 LOC)

```python
def main()
```

**Explanation:** Standalone ROS 2 node entry point for `force_torque_filter_node` (invoked directly via `if __name__ == '__main__'` and from `giskardpy/scripts/ros2-tools/force_torque_filter_node.py`). Calls `rclpy.init()`, instantiates `ForceTorqueFilterNode()`, spins it until interrupted, and cleanly destroys the node and calls `rclpy.shutdown()` in a `finally` block.

**Contract (Docstring):** Run the force-torque filter as a ROS 2 node.

Initializes rclpy, spins the node, and shuts down on exit.

**Implementation Details:**
- Key calls: `rclpy.spin`, `node.destroy_node`, `rclpy.shutdown`, `ForceTorqueFilterNode`, `rclpy.init`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:610 (<module>)`

## Classes

### Class `FilterConfig`

**Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L25-L228`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L25-L228) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Config file for the force torque filter node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_in` | `str` | `'/in'` | Name of the topic with the unfiltered force torque data. |
| `topic_filtered_out_suffix` | `str` | `'filtered'` | Suffix to append to the topic_in topic name to produce the filtered output topic. |
| `topic_derivative_out_suffix` | `str` | `'filtered/derivative'` | Suffix to append to the topic_in topic name to produce the first time derivative the filtered output topic. |
| `expected_rate_hz` | `float` | `100.0` | Expected rate of the input topic, used to compute the filter cutoff frequencies. |
| `cutoff_main_hz` | `float` | `5.0` | Cutoff frequency for the main low-pass filter. |
| `order_main` | `int` | `3` | Order of the main low-pass filter. |
| `cutoff_diff_hz` | `float` | `3.0` | Cutoff frequency for the derivative low-pass filter. |
| `order_diff` | `int` | `2` | Order of the derivative low-pass filter. |
| `offset_mode` | `str` | `'ewma'` | Method for offset removal from the signal. Options: - "ewma": Use exponentially weighted moving average to estimate and remove offset - "none": Disable offset removal |
| `offset_alpha` | `float` | `0.005` | Learning rate for the EWMA offset estimator (only used when offset_mode="ewma"). Higher values adapt faster to offset changes but are more sensitive to noise. Valid range: (0.0, 1.0), typical values: 0.001 to 0.01 |
| `warmup_samples` | `int` | `50` | Number of initial samples to discard before publishing filtered output. This prevents startup transients from affecting the filtered signal. The node will process but not publish the first N samples. |
| `qos_depth` | `int` | `10` | Quality of Service history depth for ROS 2 topics. Number of messages to keep in the publisher/subscriber queue. |
| `qos_reliable` | `bool` | `True` | Quality of Service reliability policy for ROS 2 topics. - True: Use RELIABLE delivery (guarantees message delivery) - False: Use BEST_EFFORT delivery (faster but may drop messages) |

#### `FilterConfig.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L96-L102`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L96-L102) (7 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Run validation after dataclass initialization.

Ensures that the configuration values are consistent before use.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.sanity_check_params`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FilterConfig.sanity_check_params`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L104-L116`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L104-L116) (13 LOC)

```python
def sanity_check_params(self)
```

**Explanation:** Validate configuration values.

Ensures that all numerical parameters are within acceptable ranges and
that categorical parameters use supported values.

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:102 (FilterConfig.__post_init__)`

#### `FilterConfig.topic_filtered_out`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L119-L129`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L119-L129) (11 LOC)

```python
@property
def topic_filtered_out(self) -> str
```

**Explanation:** Build the topic name for the filtered wrench output.

Concatenates the input topic with the configured filtered suffix.

**Returns:** `str` — Full topic name for the filtered wrench output.

**Implementation Details:**
- Key calls: `self.topic_in.rstrip`, `self.topic_filtered_out_suffix.lstrip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:544 (ForceTorqueFilterNode.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:132 (test_node_publishes_after_warmup)`

#### `FilterConfig.topic_derivative_out`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L132-L144`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L132-L144) (13 LOC)

```python
@property
def topic_derivative_out(self) -> str
```

**Explanation:** Build the topic name for the derivative output.

Concatenates the input topic with the configured derivative suffix.

**Returns:** `str` — Full topic name for the derivative wrench output.

**Implementation Details:**
- Key calls: `self.topic_in.rstrip`, `self.topic_derivative_out_suffix.lstrip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:547 (ForceTorqueFilterNode.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:138 (test_node_publishes_after_warmup)`

#### `FilterConfig.from_ros2_params`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L147-L158`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L147-L158) (12 LOC)

```python
@classmethod
def from_ros2_params(cls, *, node: Node) -> FilterConfig
```

**Explanation:** Build a configuration from ROS 2 node parameters.

Declares parameters with defaults on the provided node and
then reads their current values into a new configuration.

**Parameters:**
- `node`: `Node` — ROS 2 node used to declare and read parameters.

**Returns:** `FilterConfig` — New configuration populated from the node parameters.

**Implementation Details:**
- Key calls: `cls._read_parameters_to_config`, `cls._declare_parameters_from_config`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:526 (ForceTorqueFilterNode.__post_init__)`

#### `FilterConfig._declare_parameters_from_config`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L161-L190`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L161-L190) (30 LOC)

```python
@classmethod
def _declare_parameters_from_config(cls, *, node: Node) -> None
```

**Explanation:** Iterates over all dataclass fields of `FilterConfig` and declares each field as a ROS 2 parameter on `node`. Uses explicit field defaults or `default_factory()` results when present, falling back to type-appropriate neutral defaults (`''`, `False`, `0`, `0.0`) for required fields without defaults so launch files and CLI overrides can supply any parameter.

**Contract (Docstring):** Declare all configuration fields as ROS 2 parameters on the node.

Uses type-appropriate neutral defaults for fields without explicit
defaults so that parameters exist and can be overridden externally.

**Parameters:**
- `node`: `Node` — Node on which parameters will be declared.

**Returns:** `None`

**Implementation Details:**
- Key calls: `dataclasses.fields`, `getattr`, `f.default_factory`, `node.declare_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:157 (FilterConfig.from_ros2_params)`

#### `FilterConfig._read_parameters_to_config`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L193-L228`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L193-L228) (36 LOC)

```python
@classmethod
def _read_parameters_to_config(cls, *, node: Node) -> FilterConfig
```

**Explanation:** Reads every declared `FilterConfig` ROS 2 parameter from `node` using nested typed accessors (`get_str`, `get_bool`, `get_int`, `get_float`) dispatched by stringified field annotation (`'str'`, `'bool'`, `'int'`, else float) for compatibility across ROS 2 distributions. Instantiates and returns a validated `FilterConfig(**kwargs)`.

**Contract (Docstring):** Read ROS 2 parameters into a new configuration instance.

Uses typed accessors to remain compatible across ROS 2 distributions.

**Parameters:**
- `node`: `Node` — Node from which parameters are read.

**Returns:** `FilterConfig` — Configuration populated from the node parameters.

**Implementation Details:**
- Key calls: `cls`, `dataclasses.fields`, `get_str`, `get_bool`, `get_int`, `get_float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:158 (FilterConfig.from_ros2_params)`

##### `FilterConfig._read_parameters_to_config.<locals>.get_str`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L204-L205`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L204-L205) (2 LOC)

```python
def get_str(name: str) -> str
```

**Explanation:** Nested typed parameter accessor inside `FilterConfig._read_parameters_to_config` that retrieves the named ROS 2 parameter from `node` and extracts its `string_value` coerced to `str`.

**Parameters:**
- `name`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`, `node.get_parameter(name).get_parameter_value`, `node.get_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_read_parameters_to_config` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `FilterConfig._read_parameters_to_config.<locals>.get_bool`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L207-L208`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L207-L208) (2 LOC)

```python
def get_bool(name: str) -> bool
```

**Explanation:** Nested typed parameter accessor inside `FilterConfig._read_parameters_to_config` that retrieves the named ROS 2 parameter from `node` and extracts its `bool_value` coerced to `bool`.

**Parameters:**
- `name`: `str`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `bool`, `node.get_parameter(name).get_parameter_value`, `node.get_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_read_parameters_to_config` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `FilterConfig._read_parameters_to_config.<locals>.get_int`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L210-L211`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L210-L211) (2 LOC)

```python
def get_int(name: str) -> int
```

**Explanation:** Nested typed parameter accessor inside `FilterConfig._read_parameters_to_config` that retrieves the named ROS 2 parameter from `node` and extracts its `integer_value` coerced to `int`.

**Parameters:**
- `name`: `str`

**Returns:** `int`

**Implementation Details:**
- Key calls: `int`, `node.get_parameter(name).get_parameter_value`, `node.get_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_read_parameters_to_config` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `FilterConfig._read_parameters_to_config.<locals>.get_float`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L213-L214`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L213-L214) (2 LOC)

```python
def get_float(name: str) -> float
```

**Explanation:** Nested typed parameter accessor inside `FilterConfig._read_parameters_to_config` that retrieves the named ROS 2 parameter from `node` and extracts its `double_value` coerced to `float`.

**Parameters:**
- `name`: `str`

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `node.get_parameter(name).get_parameter_value`, `node.get_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_read_parameters_to_config` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `OffsetEstimator`

**Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L232-L266`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L232-L266) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Estimates and removes a constant or slowly varying offset via EWMA.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `alpha` | `float` | *(required)* | Learning rate for the EWMA offset estimator (only used when offset_mode="ewma"). Higher values adapt faster to offset changes but are more sensitive to noise. Valid range: (0.0, 1.0), typical values: 0.001 to 0.01 |
| `current_value` | `float` | `0.0` | Current estimated offset value. |
| `initialized` | `bool` | `False` | Indicates whether the estimator has received its first sample. |

#### `OffsetEstimator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L252-L266`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L252-L266) (15 LOC)

```python
def update(self, *, x: float) -> float
```

**Explanation:** Update offset with new sample and return the offset estimate.

**Parameters:**
- `x`: `float` — New sample value.

**Returns:** `float` — Current estimated offset after the update.

**Implementation Details:**
- Mutates state: `self.current_value`, `self.initialized`
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:26 (test_offset_estimator_tracks_constant_offset)`, `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:33 (test_offset_estimator_initializes_to_first_sample)`, `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:35 (test_offset_estimator_initializes_to_first_sample)`

### Class `LowPassButterworthFilter`

**Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L270-L334`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L270-L334) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Stateful Butterworth low-pass filter using Second-Order-Sections form for stability.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cutoff_hz` | `float` | *(required)* | Cutoff frequency of the low-pass filter in hertz. |
| `sampling_frequency` | `float` | *(required)* | Sampling frequency of the input signal in hertz. |
| `order` | `int` | *(required)* | Order of the Butterworth filter. |
| `second_order_sections` | `np.ndarray` | `field(init=False, repr=False)` | Internal filter coefficients that define how the low-pass filter processes signals.  This array contains the mathematical recipe for the Butterworth filter, broken down into smaller, more stable pieces called "second-order sections". Think of it like having a complex filter recipe split into simpler sub-recipes that work together.  Why this approach? - **Stability**: Large filters can become numerically unstable when represented as    a single equation. Breaking them into smaller pieces prevents this. - **Accuracy**: Each smaller piece maintains better precision during calculations.  Technical details: - Shape: (n_sections, 6) where n_sections ≈ filter_order/2 - Each row contains 6 coefficients [b0, b1, b2, a0, a1, a2] for one filter section - Created automatically from filter parameters (cutoff frequency, order, sample rate) - Used internally by scipy.signal.sosfilt() for real-time filtering  You don't need to modify this directly - it's automatically generated when the filter is initialized with your desired cutoff frequency and filter order. |
| `filter_state` | `np.ndarray` | `field(init=False, repr=False)` | Internal filter state for streaming processing. |

#### `LowPassButterworthFilter.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L315-L322`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L315-L322) (8 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Designs the digital Butterworth low-pass filter on dataclass construction by normalizing `cutoff_hz` against the Nyquist frequency (`0.5 * sampling_frequency`) and calling `scipy.signal.butter(order, wn, btype='low', output='sos')`. Allocates a zero-initialized `(n_sections, 2)` `filter_state` array (`zi`) for stateful sample-by-sample `sosfilt` execution.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.filter_state`, `self.second_order_sections`
- Key calls: `np.zeros`, `butter`, `int`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `LowPassButterworthFilter.step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L324-L334`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L324-L334) (11 LOC)

```python
def step(self, *, x: float) -> float
```

**Explanation:** Process a single sample through the filter.

**Parameters:**
- `x`: `float` — Input sample.

**Returns:** `float` — Filtered sample.

**Implementation Details:**
- Key calls: `float`, `sosfilt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:480 (WrenchProcessor.process)`, `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:479 (WrenchProcessor.process)`, `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:478 (WrenchProcessor.process)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:46 (test_lowpass_butter_reduces_high_freq)`

### Class `DerivativeEstimator`

**Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L338-L364`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L338-L364) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

First derivative via sample-to-sample difference using provided dt.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `previous` | `float \| None` | `None` | Previous sample value used to compute the discrete derivative. |

#### `DerivativeEstimator.step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L348-L364`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L348-L364) (17 LOC)

```python
def step(self, *, x: float, dt: float) -> float
```

**Explanation:** Compute the first derivative using the previous sample and time step.

Returns zero on the first call or when the provided time step is not
positive.

**Parameters:**
- `x`: `float` — Current sample.
- `dt`: `float` — Time step since the previous sample in seconds.

**Returns:** `float` — Estimated derivative value.

**Implementation Details:**
- Mutates state: `self.previous`
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:480 (WrenchProcessor.process)`, `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:479 (WrenchProcessor.process)`, `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:478 (WrenchProcessor.process)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:56 (test_derivative_of_linear_ramp_is_constant)`

### Class `WrenchProcessor`

**Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L368-L483`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L368-L483) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Composes offset removal, main low-pass, derivative, and derivative smoothing for six axes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `config` | `FilterConfig` | *(required)* | Configuration that defines filter and derivative behavior. |
| `remove_offset` | `bool` | `field(init=False)` | Whether offset removal is enabled based on the configuration. |
| `offset` | `list` | `field(init=False, repr=False)` | Per-axis offset estimators for the six wrench components. |
| `main` | `list` | `field(init=False, repr=False)` | Per-axis main low-pass filters for the six wrench components. |
| `diff` | `list` | `field(init=False, repr=False)` | Per-axis discrete derivative estimators for the six wrench components. |
| `diff_smooth` | `list` | `field(init=False, repr=False)` | Per-axis smoothing low-pass filters applied to the derivative signals. |

#### `WrenchProcessor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L398-L431`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L398-L431) (34 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes the six independent per-axis signal-processing chains (force x/y/z and torque x/y/z) according to `self.config`. Allocates optional `OffsetEstimator` instances when `offset_mode != 'none'`, main `LowPassButterworthFilter` filters (`cutoff_main_hz`, `order_main`), `DerivativeEstimator` instances, and secondary derivative-smoothing `LowPassButterworthFilter` filters (`cutoff_diff_hz`, `order_diff`) all tuned to `expected_rate_hz`.

**Contract (Docstring):** Initialize per-axis processors according to the configuration.

Creates optional offset estimators, main low-pass filters, derivative
estimators, and derivative smoothing filters for each of the six axes.

**Returns:** `None` — None

**Implementation Details:**
- Mutates state: `self.diff`, `self.diff_smooth`, `self.main`, `self.offset`, `self.remove_offset`
- Key calls: `LowPassButterworthFilter`, `range`, `DerivativeEstimator`, `OffsetEstimator`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrenchProcessor._axes_from_wrench`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L434-L443`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L434-L443) (10 LOC)

```python
@staticmethod
def _axes_from_wrench(*, w: Wrench) -> list[float]
```

**Explanation:** Extract the six scalar components from a wrench message.

Returns force (x, y, z) followed by torque (x, y, z).

**Parameters:**
- `w`: `Wrench` — Input wrench message.

**Returns:** `list[float]` — List of six values: force (x, y, z) then torque (x, y, z).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:471 (WrenchProcessor.process)`

#### `WrenchProcessor._wrench_from_axes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L446-L457`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L446-L457) (12 LOC)

```python
@staticmethod
def _wrench_from_axes(*, a: list[float]) -> Wrench
```

**Explanation:** Build a wrench message from six scalar components.

Interprets the list as force (x, y, z) followed by torque (x, y, z).

**Parameters:**
- `a`: `list[float]` — Six values: force (x, y, z) then torque (x, y, z).

**Returns:** `Wrench` — Wrench message with forces and torques set.

**Implementation Details:**
- Key calls: `Wrench`, `Vector3`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:483 (WrenchProcessor.process)`

#### `WrenchProcessor.process`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L459-L483`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L459-L483) (25 LOC)

```python
def process(self, *, w: Wrench, dt: float) -> tuple[Wrench, Wrench]
```

**Explanation:** Unpacks an incoming `geometry_msgs/Wrench` into six scalar axes and streams each component sequentially through optional EWMA offset subtraction (`offset[i].update`), the main Butterworth low-pass filter (`main[i].step`), finite-difference differentiation with step `dt` (`diff[i].step`), and derivative smoothing (`diff_smooth[i].step`). Repacks and returns `(filtered_wrench, derivative_wrench)` as a tuple of `Wrench` messages.

**Contract (Docstring):** Filter a wrench and compute its smoothed first derivative.

Applies optional offset removal, a main low-pass filter, a discrete
derivative, and a secondary low-pass on the derivative for each axis.
Returns a tuple of the filtered wrench and the derivative wrench.

**Parameters:**
- `w`: `Wrench` — Input wrench to process.
- `dt`: `float` — Time step in seconds between samples.

**Returns:** `tuple[Wrench, Wrench]` — Tuple of (filtered wrench, derivative wrench).

**Implementation Details:**
- Key calls: `self._wrench_from_axes`, `enumerate`, `float`, `self.offset[i].update`, `self.main[i].step`, `self.diff[i].step`, `self.diff_smooth[i].step`, `self._axes_from_wrench`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:574 (ForceTorqueFilterNode._on_msg)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_force_torque_filter_node.py:95 (test_wrench_processor_filters_and_derives)`

### Class `ForceTorqueFilterNode`

**Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L487-L590`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L487-L590) | **Bases:** `Node` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 2 test

ROS 2 node: subscribes to a raw WrenchStamped and publishes filtered and derivative topics.

It publishes two topics:
- filtered: the denoised signal with offset removed
- filtered/diff: the first derivative of the filtered signal with reduced noise

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `config` | `FilterConfig \| None` | `None` | Optional configuration to initialize the node. If not provided, parameters are read from the ROS 2 node. |
| `processor` | `WrenchProcessor` | `field(init=False, repr=False)` | Internal processor that performs filtering and derivative computation. |
| `last_stamp_ns` | `int \| None` | `None` | Timestamp of the last processed message in nanoseconds. |
| `sample_count` | `int` | `0` | Count of received samples used for warm-up gating. |

#### `ForceTorqueFilterNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L513-L550`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L513-L550) (38 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes the underlying `rclpy.node.Node` named `'force_torque_filter'`, loads `self.config` from ROS 2 parameters via `FilterConfig.from_ros2_params(node=self)` when omitted, and builds a `QoSProfile` (`KEEP_LAST`, `qos_depth`, `RELIABLE` or `BEST_EFFORT`). Instantiates `WrenchProcessor`, subscribes to `config.topic_in` with callback `_on_msg`, and creates `WrenchStamped` publishers on `config.topic_filtered_out` and `config.topic_derivative_out`.

**Contract (Docstring):** Set up the ROS 2 node, parameters, quality of service, and topics.

Creates the processor pipeline, declares and reads parameters, and
wires subscriptions and publishers for filtered and derivative output.

**Returns:** `None` — None

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.config`, `self.processor`, `self.pub_diff`, `self.pub_filtered`, `self.sub`
- Key calls: `self.get_logger().info`, `self.get_logger`, `self.create_publisher`, `self.create_subscription`, `WrenchProcessor`, `QoSProfile`, `FilterConfig.from_ros2_params`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ForceTorqueFilterNode._on_msg`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:L553-L590`](../../../../../../giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py#L553-L590) (38 LOC)

```python
@called_positionally
def _on_msg(self, msg: WrenchStamped) -> None
```

**Explanation:** ROS 2 subscription callback (marked `@called_positionally`) executed on each incoming `WrenchStamped` message. Computes non-negative `dt` in seconds from consecutive header timestamps (falling back to `1 / expected_rate_hz` on the first sample or non-increasing stamps), increments `sample_count`, runs `self.processor.process()`, suppresses publication while `sample_count <= config.warmup_samples` to hide startup transients, and otherwise publishes stamped filtered and derivative `WrenchStamped` messages.

**Contract (Docstring):** Callback that processes an incoming wrench sample.

- Computes dt from the message header timestamp
- Processes the signal to produce filtered and derivative outputs
- Applies a warm-up gate to avoid startup transients

**Parameters:**
- `msg`: `WrenchStamped` — Incoming wrench message with header timestamp.

**Returns:** `None` — None

**Implementation Details:**
- Mutates state: `self.last_stamp_ns`, `self.sample_count`
- Key calls: `self.pub_diff.publish`, `WrenchStamped`, `self.pub_filtered.publish`, `self.processor.process`, `max`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/ros2_tools/force_torque_filter_node.py:541 (ForceTorqueFilterNode.__post_init__)`
