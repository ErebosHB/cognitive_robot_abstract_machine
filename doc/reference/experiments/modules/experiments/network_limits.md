[Master Index](../../../README.md) / [Package Guide (`experiments`)](../../README.md)

# Module `experiments.network_limits`

- **Source:** [`experiments/src/experiments/network_limits.py`](../../../../../experiments/src/experiments/network_limits.py) (243 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 5 classes, 0 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Pre-flight Linux kernel networking validator (`KernelSetting`, `SettingValue`, `MachineSettings`, `LargeMessageReceiver`, `LargeMessagesCannotArrive`) that prevents silent UDP fragmentation hangs when fetching large ~30 MB ROS 2 `/semantic_digital_twin/fetch_world` snapshots over wireless links. Reads `/proc/net/route`, `/sys/class/net`, and `/proc/sys`, uses an EQL query (`unmet_requirements`) to compare actual vs. required IP fragment cache and receive buffer settings, and emits the exact `sudo sysctl -w ...` remediation command on failure.

> **Module docstring:** Check that this machine can receive the large messages the robot sends it.

The world snapshot served by `/semantic_digital_twin/fetch_world` is about 30 MB in a
single service response, and camera frames are hundreds of kilobytes each. Both travel
as UDP datagrams far larger than the link's maximum transmission unit, so the kernel has
to hold many partly reassembled datagrams at once.

Over a wire that is fine, because nothing is lost and every datagram completes. Over a
wireless link it is not: the stock 4 MB reassembly cache, whose entries live for 30
seconds, fills with datagrams that lost a fragment, and those evict the ones still
arriving. Nothing completes, the reliable delivery retransmits, and the retransmissions
saturate the link. Measured on the world service before the limits were raised, 374,828
of 375,918 fragments failed to reassemble and the call never returned; after, the same
call answered in 11 seconds.

The failure is silent and slow, so a run that would hit it is stopped here instead, with
the command that fixes it.

## Contents

- **Classes:** [`KernelSetting`](#class-kernelsetting) (0 methods), [`SettingValue`](#class-settingvalue) (0 methods), [`MachineSettings`](#class-machinesettings) (4 methods), [`LargeMessagesCannotArrive`](#class-largemessagescannotarrive) (2 methods), [`LargeMessageReceiver`](#class-largemessagereceiver) (3 methods)

## Classes

### Class `KernelSetting`

**Source:** [`experiments/src/experiments/network_limits.py:L38-L49`](../../../../../experiments/src/experiments/network_limits.py#L38-L49) | **Bases:** `StrEnum` | **Class references:** 11 prod, 9 test

The kernel settings a large message's survival depends on, by their `sysctl`
names.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SettingValue`

**Source:** [`experiments/src/experiments/network_limits.py:L53-L66`](../../../../../experiments/src/experiments/network_limits.py#L53-L66) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 13 prod, 2 test

A kernel setting at one value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `setting` | `KernelSetting` | *(required)* | The setting. |
| `value` | `int` | *(required)* | The value it is at. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MachineSettings`

**Source:** [`experiments/src/experiments/network_limits.py:L73-L126`](../../../../../experiments/src/experiments/network_limits.py#L73-L126) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 3 test

Where a machine reports its own settings, so a test can stand somewhere else in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kernel_settings_root` | `Path` | `Path('/proc/sys')` | Directory the kernel exposes its settings under. |
| `network_root` | `Path` | `Path('/sys/class/net')` | Directory the kernel exposes its network interfaces under. |
| `route_table` | `Path` | `Path('/proc/net/route')` | File the kernel writes its routing table to. |

#### `MachineSettings.read`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/network_limits.py:L93-L101`](../../../../../experiments/src/experiments/network_limits.py#L93-L101) (9 LOC)

```python
def read(self, setting: KernelSetting) -> int
```

**Explanation:** Read one setting's current value.

**Parameters:**
- `setting`: `KernelSetting` — The setting to read.

**Returns:** `int` — Returns `int((self.kernel_settings_root / str(setting).replace('.', '/')).read_text())`.

**Implementation Details:**
- Key calls: `int`, `(self.kernel_settings_root / str(setting).replace('.', '/')).read_text`, `str(setting).replace`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/network_limits.py:107 (MachineSettings.setting_values)`

#### `MachineSettings.setting_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/network_limits.py:L103-L107`](../../../../../experiments/src/experiments/network_limits.py#L103-L107) (5 LOC)

```python
def setting_values(self) -> list[SettingValue]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[SettingValue]` — The current value of every setting a large message depends on.

**Implementation Details:**
- Key calls: `SettingValue`, `self.read`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/network_limits.py:209 (LargeMessageReceiver.unmet_requirements)`

#### `MachineSettings.default_route_interface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/network_limits.py:L109-L118`](../../../../../experiments/src/experiments/network_limits.py#L109-L118) (10 LOC)

```python
def default_route_interface(self) -> str | None
```

**Explanation:** Implementation defined in source.

**Returns:** `str | None` — The interface traffic with no more specific route leaves over, or None if this machine has no default route.

**Implementation Details:**
- Key calls: `self.route_table.read_text().splitlines`, `self.route_table.read_text`, `route.split`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/network_limits.py:237 (LargeMessageReceiver.check_messages_can_arrive)`
- Test references: `test/experiments_test/test_network_limits.py:135 (test_the_default_route_names_the_interface_it_leaves_over)`

#### `MachineSettings.is_wireless`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/network_limits.py:L120-L126`](../../../../../experiments/src/experiments/network_limits.py#L120-L126) (7 LOC)

```python
def is_wireless(self, interface: str) -> bool
```

**Explanation:** Whether an interface is a wireless one.

**Parameters:**
- `interface`: `str` — The interface's name.

**Returns:** `bool` — Returns `(self.network_root / interface / 'wireless').exists()`.

**Implementation Details:**
- Key calls: `(self.network_root / interface / 'wireless').exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/network_limits.py:238 (LargeMessageReceiver.check_messages_can_arrive)`
- Test references: `test/experiments_test/test_network_limits.py:141 (test_an_interface_with_no_wireless_entry_is_wired)`

### Class `LargeMessagesCannotArrive`

**Source:** [`experiments/src/experiments/network_limits.py:L133-L162`](../../../../../experiments/src/experiments/network_limits.py#L133-L162) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Raised when a wireless machine's limits are too low to receive a large message,
which would otherwise show up as a service call that never returns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interface` | `str` | *(required)* | The wireless interface the traffic would arrive over. |
| `unmet` | `list[SettingValue]` | *(required)* | The required values this machine does not meet. |
| `raise_limits_command` | `str` | *(required)* | The command that puts the machine's limits where they need to be. |

#### `LargeMessagesCannotArrive.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/network_limits.py:L154-L159`](../../../../../experiments/src/experiments/network_limits.py#L154-L159) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `LargeMessagesCannotArrive.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/network_limits.py:L161-L162`](../../../../../experiments/src/experiments/network_limits.py#L161-L162) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LargeMessageReceiver`

**Source:** [`experiments/src/experiments/network_limits.py:L166-L243`](../../../../../experiments/src/experiments/network_limits.py#L166-L243) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 12 test

A machine that has to receive the large messages the robot sends it, with the kernel
settings that takes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `machine` | `MachineSettings` | `field(default_factory=MachineSettings)` | The machine the messages arrive at. |
| `requirements` | `tuple[SettingValue, ...]` | `(SettingValue(KernelSetting.FRAGMENT_CACHE_CEILING, 268435456), SettingValue(KernelSetting.FRAGMENT_CACHE_FLOOR, 201326592), SettingValue(KernelSetting.FRAGMENT_LIFETIME, 3), SettingValue(KernelSetting.RECEIVE_BUFFER_CEILING, 67108864), SettingValue(KernelSetting.RECEIVE_BUFFER_DEFAULT, 67108864), SettingValue(KernelSetting.DEVICE_BACKLOG, 30000))` | The configuration measured to carry the world snapshot over this setup's wireless link. The fragment lifetime has to be at most its value, every other setting at least its value.  These were raised and tested together, so this is the set known to work rather than the smallest set that would. |

#### `LargeMessageReceiver.raise_limits_command`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/network_limits.py:L194-L203`](../../../../../experiments/src/experiments/network_limits.py#L194-L203) (10 LOC)

```python
def raise_limits_command(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The command that puts the machine's limits where they need to be, until it is next rebooted.

**Implementation Details:**
- Key calls: `' '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/network_limits.py:243 (LargeMessageReceiver.check_messages_can_arrive)`
- Test references: `test/experiments_test/test_network_limits.py:200 (test_the_refusal_names_the_command_that_raises_the_limits)`, `test/experiments_test/test_network_limits.py:204 (test_the_command_sets_every_requirement_it_checks)`

#### `LargeMessageReceiver.unmet_requirements`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/network_limits.py:L205-L225`](../../../../../experiments/src/experiments/network_limits.py#L205-L225) (21 LOC)

```python
def unmet_requirements(self) -> Entity[SettingValue]
```

**Explanation:** Implementation defined in source.

**Returns:** `Entity[SettingValue]` — The query for the requirements the machine does not currently meet.

**Implementation Details:**
- Key calls: `an`, `entity(required).where`, `entity`, `or_`, `and_`, `variable`, `self.machine.setting_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `experiments/src/experiments/network_limits.py:240 (LargeMessageReceiver.check_messages_can_arrive)`
- Test references: `test/experiments_test/test_network_limits.py:108 (test_values_past_each_requirement_on_its_safe_side_leave_nothing_unmet)`, `test/experiments_test/test_network_limits.py:115 (test_a_setting_one_below_its_required_value_is_unmet)`, `test/experiments_test/test_network_limits.py:124 (test_a_fragment_lifetime_one_above_its_required_value_is_unmet)`, `test/experiments_test/test_network_limits.py:158 (test_stock_limits_are_reported_as_unmet)`, `test/experiments_test/test_network_limits.py:170 (test_tuned_limits_leave_nothing_unmet)`

#### `LargeMessageReceiver.check_messages_can_arrive`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/network_limits.py:L227-L243`](../../../../../experiments/src/experiments/network_limits.py#L227-L243) (17 LOC)

```python
def check_messages_can_arrive(self) -> None
```

**Explanation:** Stop a run that would lose the messages it depends on.

A machine whose traffic leaves over a wire is left alone: its datagrams arrive
whole, so the limits never bind.

**Returns:** `None`

**Implementation Details:**
- Key calls: `LargeMessagesCannotArrive`, `self.raise_limits_command`, `self.unmet_requirements().tolist`, `self.unmet_requirements`, `self.machine.is_wireless`, `self.machine.default_route_interface`
- Raises: `LargeMessagesCannotArrive` (If the traffic is wireless and the limits are too low.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/experiments_test/test_network_limits.py:177 (test_a_wireless_machine_with_stock_limits_is_refused)`, `test/experiments_test/test_network_limits.py:183 (test_a_wired_machine_is_left_alone_whatever_its_limits)`, `test/experiments_test/test_network_limits.py:189 (test_a_tuned_wireless_machine_is_allowed_through)`, `test/experiments_test/test_network_limits.py:198 (test_the_refusal_names_the_command_that_raises_the_limits)`
