[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.partnet_mobility_dataset.generated_semantic_annotations`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py) (544 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 107 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Auto-generated catalog of 107 `PartNetLabel` semantic annotation subclasses (e.g. `PartNetLid`, `PartNetButton`, `PartNetSwitch`) mapping PartNet-Mobility `semantics.txt` labels to typed annotations.

## Contents

- **Classes:** [`PartNetLid`](#class-partnetlid) (0 methods), [`PartNetSeat`](#class-partnetseat) (0 methods), [`PartNetButton`](#class-partnetbutton) (0 methods), [`PartNetToilet`](#class-partnettoilet) (0 methods), [`PartNetSwitch`](#class-partnetswitch) (0 methods), [`PartNetStem`](#class-partnetstem) (0 methods), [`PartNetFaucetBase`](#class-partnetfaucetbase) (0 methods), [`PartNetRotationDoor`](#class-partnetrotationdoor) (0 methods), [`PartNetDrawer`](#class-partnetdrawer) (0 methods), [`PartNetFurniture`](#class-partnetfurniture) (0 methods), [`PartNetTranslationWindow`](#class-partnettranslationwindow) (0 methods), [`PartNetWindowFrame`](#class-partnetwindowframe) (0 methods), [`PartNetHandle`](#class-partnethandle) (0 methods), [`PartNetKettle`](#class-partnetkettle) (0 methods), [`PartNetPot`](#class-partnetpot) (0 methods), [`PartNetLever`](#class-partnetlever) (0 methods), [`PartNetSwitchFrame`](#class-partnetswitchframe) (0 methods), [`PartNetPen`](#class-partnetpen) (0 methods), [`PartNetKnob`](#class-partnetknob) (0 methods), [`PartNetSafe`](#class-partnetsafe) (0 methods), [`PartNetDoor`](#class-partnetdoor) (0 methods), [`PartNetDishwasher`](#class-partnetdishwasher) (0 methods), [`PartNetWheel`](#class-partnetwheel) (0 methods), [`PartNetMouse`](#class-partnetmouse) (0 methods), [`PartNetRotationButton`](#class-partnetrotationbutton) (0 methods), [`PartNetPhoneBase`](#class-partnetphonebase) (0 methods), [`PartNetCoffeeMachine`](#class-partnetcoffeemachine) (0 methods), [`PartNetRotationBar`](#class-partnetrotationbar) (0 methods), [`PartNetHead`](#class-partnethead) (0 methods), [`PartNetLampBase`](#class-partnetlampbase) (0 methods), [`PartNetSteeringWheel`](#class-partnetsteeringwheel) (0 methods), [`PartNetCart`](#class-partnetcart) (0 methods), [`PartNetOven`](#class-partnetoven) (0 methods), [`PartNetSpout`](#class-partnetspout) (0 methods), [`PartNetLaptopBase`](#class-partnetlaptopbase) (0 methods), [`PartNetScreen`](#class-partnetscreen) (0 methods), [`PartNetStapler`](#class-partnetstapler) (0 methods), [`PartNetStaplerBase`](#class-partnetstaplerbase) (0 methods), [`PartNetTranslationHandle`](#class-partnettranslationhandle) (0 methods), [`PartNetSuitcase`](#class-partnetsuitcase) (0 methods), [`PartNetWashingMachine`](#class-partnetwashingmachine) (0 methods), [`PartNetRefrigerator`](#class-partnetrefrigerator) (0 methods), [`PartNetRotationBlade`](#class-partnetrotationblade) (0 methods), [`PartNetKnife`](#class-partnetknife) (0 methods), [`PartNetContainer`](#class-partnetcontainer) (0 methods), [`PartNetTranslationScreen`](#class-partnettranslationscreen) (0 methods), [`PartNetDisplayBase`](#class-partnetdisplaybase) (0 methods), [`PartNetLeg`](#class-partnetleg) (0 methods), [`PartNetLens`](#class-partnetlens) (0 methods), [`PartNetCamera`](#class-partnetcamera) (0 methods), [`PartNetRotor`](#class-partnetrotor) (0 methods), [`PartNetFanFrame`](#class-partnetfanframe) (0 methods), [`PartNetKeyboardBase`](#class-partnetkeyboardbase) (0 methods), [`PartNetKey`](#class-partnetkey) (0 methods), [`PartNetSphere`](#class-partnetsphere) (0 methods), [`PartNetGlobeFrame`](#class-partnetglobeframe) (0 methods), [`PartNetRemoteBase`](#class-partnetremotebase) (0 methods), [`PartNetGlasses`](#class-partnetglasses) (0 methods), [`PartNetTranslationBlade`](#class-partnettranslationblade) (0 methods), [`PartNetToggleButton`](#class-partnettogglebutton) (0 methods), [`PartNetMicrowave`](#class-partnetmicrowave) (0 methods), [`PartNetUsb`](#class-partnetusb) (0 methods), [`PartNetCaster`](#class-partnetcaster) (0 methods), [`PartNetChairLeg`](#class-partnetchairleg) (0 methods), [`PartNetBucket`](#class-partnetbucket) (0 methods), [`PartNetDispenser`](#class-partnetdispenser) (0 methods), [`PartNetRotationLid`](#class-partnetrotationlid) (0 methods), [`PartNetConnector`](#class-partnetconnector) (0 methods), [`PartNetLighter`](#class-partnetlighter) (0 methods), [`PartNetBox`](#class-partnetbox) (0 methods), [`PartNetBottle`](#class-partnetbottle) (0 methods), [`PartNetTrashcan`](#class-partnettrashcan) (0 methods), [`PartNetPumpLid`](#class-partnetpumplid) (0 methods), [`PartNetDoorFrame`](#class-partnetdoorframe) (0 methods), [`PartNetPortafilter`](#class-partnetportafilter) (0 methods), [`PartNetCoverLid`](#class-partnetcoverlid) (0 methods), [`PartNetTranslationDoor`](#class-partnettranslationdoor) (0 methods), [`PartNetBall`](#class-partnetball) (0 methods), [`PartNetSlider`](#class-partnetslider) (0 methods), [`PartNetHand`](#class-partnethand) (0 methods), [`PartNetClock`](#class-partnetclock) (0 methods), [`PartNetUsbRotation`](#class-partnetusbrotation) (0 methods), [`PartNetPrinter`](#class-partnetprinter) (0 methods), [`PartNetCircle`](#class-partnetcircle) (0 methods), [`PartNetRotationTray`](#class-partnetrotationtray) (0 methods), [`PartNetCap`](#class-partnetcap) (0 methods), [`PartNetShelf`](#class-partnetshelf) (0 methods), [`PartNetFootPad`](#class-partnetfootpad) (0 methods), [`PartNetRotationScreen`](#class-partnetrotationscreen) (0 methods), [`PartNetFastener`](#class-partnetfastener) (0 methods), [`PartNetTranslationTray`](#class-partnettranslationtray) (0 methods), [`PartNetToaster`](#class-partnettoaster) (0 methods), [`PartNetTranslationLid`](#class-partnettranslationlid) (0 methods), [`PartNetRotationSlider`](#class-partnetrotationslider) (0 methods), [`PartNetRotationWindow`](#class-partnetrotationwindow) (0 methods), [`PartNetBoard`](#class-partnetboard) (0 methods), [`PartNetRotationHandle`](#class-partnetrotationhandle) (0 methods), [`PartNetTranslationBar`](#class-partnettranslationbar) (0 methods), [`PartNetNose`](#class-partnetnose) (0 methods), [`PartNetRotation`](#class-partnetrotation) (0 methods), [`PartNetTiltLeg`](#class-partnettiltleg) (0 methods), [`PartNetPressingLid`](#class-partnetpressinglid) (0 methods), [`PartNetRotationContainer`](#class-partnetrotationcontainer) (0 methods), [`PartNetLock`](#class-partnetlock) (0 methods), [`PartNetSlot`](#class-partnetslot) (0 methods), [`PartNetAlarmRing`](#class-partnetalarmring) (0 methods), [`PartNetFastenerConnector`](#class-partnetfastenerconnector) (0 methods)

## Classes

### Class `PartNetLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L13-L14`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L13-L14) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'lid'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSeat`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L18-L19`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L18-L19) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'seat'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetButton`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L23-L24`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L23-L24) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'button'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetToilet`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L28-L29`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L28-L29) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'toilet_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSwitch`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L33-L34`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L33-L34) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'switch'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetStem`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L38-L39`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L38-L39) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'stem'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetFaucetBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L43-L44`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L43-L44) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'faucet_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationDoor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L48-L49`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L48-L49) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_door'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetDrawer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L53-L54`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L53-L54) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'drawer'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetFurniture`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L58-L59`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L58-L59) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'furniture_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationWindow`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L63-L64`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L63-L64) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_window'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetWindowFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L68-L69`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L68-L69) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'window_frame'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetHandle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L73-L74`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L73-L74) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'handle'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetKettle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L78-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L78-L79) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'kettle_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L83-L84`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L83-L84) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'pot_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLever`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L88-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L88-L89) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'lever'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSwitchFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L93-L94`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L93-L94) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'switch_frame'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L98-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L98-L99) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'pen_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetKnob`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L103-L104`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L103-L104) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'knob'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSafe`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L108-L109`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L108-L109) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'safe_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetDoor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L113-L114`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L113-L114) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'door'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetDishwasher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L118-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L118-L119) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'dishwasher_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetWheel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L123-L124`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L123-L124) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'wheel'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetMouse`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L128-L129`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L128-L129) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'mouse_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationButton`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L133-L134`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L133-L134) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_button'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPhoneBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L138-L139`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L138-L139) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'phone_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCoffeeMachine`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L143-L144`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L143-L144) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'coffee_machine_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationBar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L148-L149`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L148-L149) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_bar'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetHead`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L153-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L153-L154) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'head'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLampBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L158-L159`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L158-L159) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'lamp_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSteeringWheel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L163-L164`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L163-L164) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'steering_wheel'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L168-L169`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L168-L169) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'cart_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetOven`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L173-L174`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L173-L174) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'oven_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSpout`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L178-L179`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L178-L179) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'spout'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLaptopBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L183-L184`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L183-L184) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'laptop_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetScreen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L188-L189`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L188-L189) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'screen'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetStapler`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L193-L194`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L193-L194) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'stapler_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetStaplerBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L198-L199`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L198-L199) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'stapler_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationHandle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L203-L204`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L203-L204) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_handle'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSuitcase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L208-L209`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L208-L209) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'suitcase_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetWashingMachine`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L213-L214`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L213-L214) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'washing_machine_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRefrigerator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L218-L219`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L218-L219) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'refrigerator_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationBlade`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L223-L224`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L223-L224) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_blade'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetKnife`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L228-L229`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L228-L229) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'knife_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetContainer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L233-L234`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L233-L234) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'container'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationScreen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L238-L239`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L238-L239) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_screen'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetDisplayBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L243-L244`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L243-L244) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'display_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLeg`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L248-L249`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L248-L249) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'leg'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLens`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L253-L254`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L253-L254) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'lens'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L258-L259`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L258-L259) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'camera_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L263-L264`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L263-L264) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotor'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetFanFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L268-L269`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L268-L269) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'fan_frame'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetKeyboardBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L273-L274`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L273-L274) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'keyboard_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetKey`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L278-L279`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L278-L279) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'key'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSphere`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L283-L284`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L283-L284) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'sphere'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetGlobeFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L288-L289`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L288-L289) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'globe_frame'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRemoteBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L293-L294`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L293-L294) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'remote_base'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetGlasses`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L298-L299`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L298-L299) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'glasses_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationBlade`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L303-L304`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L303-L304) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_blade'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetToggleButton`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L308-L309`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L308-L309) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'toggle_button'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetMicrowave`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L313-L314`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L313-L314) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'microwave_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetUsb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L318-L319`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L318-L319) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'usb_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCaster`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L323-L324`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L323-L324) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'caster'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetChairLeg`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L328-L329`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L328-L329) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'chair_leg'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetBucket`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L333-L334`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L333-L334) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'bucket_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetDispenser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L338-L339`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L338-L339) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'dispenser_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L343-L344`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L343-L344) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_lid'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetConnector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L348-L349`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L348-L349) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'connector'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLighter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L353-L354`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L353-L354) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'lighter_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L358-L359`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L358-L359) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'box_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetBottle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L363-L364`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L363-L364) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'bottle_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTrashcan`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L368-L369`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L368-L369) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'trashcan_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPumpLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L373-L374`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L373-L374) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'pump_lid'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetDoorFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L378-L379`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L378-L379) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'door_frame'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPortafilter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L383-L384`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L383-L384) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'portafilter'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCoverLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L388-L389`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L388-L389) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'cover_lid'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationDoor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L393-L394`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L393-L394) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_door'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetBall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L398-L399`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L398-L399) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'ball'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSlider`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L403-L404`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L403-L404) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'slider'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetHand`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L408-L409`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L408-L409) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'hand'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetClock`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L413-L414`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L413-L414) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'clock_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetUsbRotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L418-L419`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L418-L419) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'usb_rotation'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPrinter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L423-L424`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L423-L424) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'printer_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCircle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L428-L429`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L428-L429) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'circle'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationTray`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L433-L434`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L433-L434) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_tray'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetCap`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L438-L439`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L438-L439) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'cap'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetShelf`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L443-L444`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L443-L444) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'shelf'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetFootPad`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L448-L449`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L448-L449) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'foot_pad'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationScreen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L453-L454`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L453-L454) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_screen'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetFastener`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L458-L459`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L458-L459) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'fastener'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationTray`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L463-L464`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L463-L464) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_tray'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetToaster`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L468-L469`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L468-L469) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'toaster_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L473-L474`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L473-L474) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_lid'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationSlider`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L478-L479`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L478-L479) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_slider'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationWindow`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L483-L484`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L483-L484) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_window'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetBoard`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L488-L489`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L488-L489) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'board'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationHandle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L493-L494`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L493-L494) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_handle'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTranslationBar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L498-L499`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L498-L499) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'translation_bar'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetNose`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L503-L504`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L503-L504) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'nose'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L508-L509`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L508-L509) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_body'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetTiltLeg`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L513-L514`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L513-L514) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'tilt_leg'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetPressingLid`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L518-L519`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L518-L519) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'pressing_lid'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetRotationContainer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L523-L524`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L523-L524) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'rotation_container'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetLock`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L528-L529`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L528-L529) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'lock'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetSlot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L533-L534`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L533-L534) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'slot'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetAlarmRing`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L538-L539`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L538-L539) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'alarm_ring'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartNetFastenerConnector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py:L543-L544`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/generated_semantic_annotations.py#L543-L544) | **Bases:** `PartNetLabel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[Set[str]]` | `{'fastener_connector'}` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
