[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py) (2708 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 120 classes, 0 top-level functions, 223 total functions/methods (223 active, 0 test-only, 0 unreferenced)

## Overview

Central catalog of `DataclassException` subclasses raised across `semantic_digital_twin` for world-modification context guards, missing entities, kinematic graph errors, reference-frame mismatches, and collision/grasping validation failures.

> **Module docstring:** The exceptions raised across the semantic digital twin.

## Contents

- **Classes:** [`NoJointStateWithType`](#class-nojointstatewithtype) (2 methods), [`MalformedHexColor`](#class-malformedhexcolor) (2 methods), [`UnknownWorldModification`](#class-unknownworldmodification) (2 methods), [`MismatchingIDsInWorldModification`](#class-mismatchingidsinworldmodification) (2 methods), [`LogicalError`](#class-logicalerror) (0 methods), [`NegativeConnectionVelocity`](#class-negativeconnectionvelocity) (2 methods), [`DofNotInWorldStateError`](#class-dofnotinworldstateerror) (2 methods), [`IncorrectWorldStateValueShapeError`](#class-incorrectworldstatevalueshapeerror) (2 methods), [`WrongWorldModelVersion`](#class-wrongworldmodelversion) (2 methods), [`NonMonotonicTimeError`](#class-nonmonotonictimeerror) (2 methods), [`MismatchingCommandLengthError`](#class-mismatchingcommandlengtherror) (2 methods), [`UsageError`](#class-usageerror) (0 methods), [`InvalidCameraResolutionError`](#class-invalidcameraresolutionerror) (2 methods), [`InvalidCameraFieldOfViewError`](#class-invalidcamerafieldofviewerror) (2 methods), [`InvalidCameraDistortionError`](#class-invalidcameradistortionerror) (2 methods), [`InvalidPinholeCameraModelError`](#class-invalidpinholecameramodelerror) (2 methods), [`InvalidCameraRangeError`](#class-invalidcamerarangeerror) (2 methods), [`ROSNodeNotRegisteredError`](#class-rosnodenotregisterederror) (2 methods), [`WorldValidationError`](#class-worldvalidationerror) (0 methods), [`WorldIsNotATreeError`](#class-worldisnotatreeerror) (2 methods), [`PartiallyAppliedWorldModificationError`](#class-partiallyappliedworldmodificationerror) (3 methods), [`InsufficientModificationHistoryError`](#class-insufficientmodificationhistoryerror) (2 methods), [`InvalidRollbackVersionError`](#class-invalidrollbackversionerror) (2 methods), [`RollbackBeforeClearError`](#class-rollbackbeforeclearerror) (2 methods), [`WorldMergedWithItselfError`](#class-worldmergedwithitselferror) (2 methods), [`WorldContainsOrphanedDegreeOfFreedom`](#class-worldcontainsorphaneddegreeoffreedom) (2 methods), [`WorldEntityWithIDBelongsToAnotherWorld`](#class-worldentitywithidbelongstoanotherworld) (2 methods), [`WorldHasNoUniqueRootError`](#class-worldhasnouniquerooterror) (2 methods), [`CopiedWorldDiffersFromOriginalError`](#class-copiedworlddiffersfromoriginalerror) (2 methods), [`NoControlledConnectionInChainError`](#class-nocontrolledconnectioninchainerror) (2 methods), [`RobotPartBelongsToAnotherRobotError`](#class-robotpartbelongstoanotherroboterror) (2 methods), [`InvalidConnectionLimits`](#class-invalidconnectionlimits) (2 methods), [`MissingPositionLimits`](#class-missingpositionlimits) (2 methods), [`MissingConnectionParentError`](#class-missingconnectionparenterror) (2 methods), [`UnnormalizedScrewAxisError`](#class-unnormalizedscrewaxiserror) (2 methods), [`ScrewAxisWithoutTranslationError`](#class-screwaxiswithouttranslationerror) (2 methods), [`MissingURDFJointAxisError`](#class-missingurdfjointaxiserror) (2 methods), [`ZeroLengthURDFJointAxisError`](#class-zerolengthurdfjointaxiserror) (2 methods), [`MimicDofLimitOverwriteError`](#class-mimicdoflimitoverwriteerror) (2 methods), [`MismatchingWorld`](#class-mismatchingworld) (2 methods), [`UnknownSemanticRelationshipField`](#class-unknownsemanticrelationshipfield) (2 methods), [`NoFieldAcceptsEntity`](#class-nofieldacceptsentity) (2 methods), [`SeveralFieldsAcceptEntity`](#class-severalfieldsacceptentity) (2 methods), [`CollisionDiffersFromVisualError`](#class-collisiondiffersfromvisualerror) (2 methods), [`NoSinglePartWholeRelationshipField`](#class-nosinglepartwholerelationshipfield) (2 methods), [`PartWholeCardinalityError`](#class-partwholecardinalityerror) (2 methods), [`PartWholeFieldInAnnotationKwargs`](#class-partwholefieldinannotationkwargs) (2 methods), [`MechanicalJointAlreadyMounted`](#class-mechanicaljointalreadymounted) (2 methods), [`SemanticAnnotationCircularDependencyError`](#class-semanticannotationcirculardependencyerror) (2 methods), [`MissingMovableJointError`](#class-missingmovablejointerror) (2 methods), [`MissingSemanticAnnotationError`](#class-missingsemanticannotationerror) (2 methods), [`InvalidPlaneDimensions`](#class-invalidplanedimensions) (2 methods), [`HandleWiderThanLong`](#class-handlewiderthanlong) (2 methods), [`UselessConceptError`](#class-uselessconcepterror) (2 methods), [`InvalidHingeActiveAxis`](#class-invalidhingeactiveaxis) (2 methods), [`SemanticAnnotationNotInWorldError`](#class-semanticannotationnotinworlderror) (2 methods), [`MissingWorldModificationContextError`](#class-missingworldmodificationcontexterror) (3 methods), [`MismatchingPublishChangesAttribute`](#class-mismatchingpublishchangesattribute) (2 methods), [`MissingPublishChangesKWARG`](#class-missingpublishchangeskwarg) (2 methods), [`StateUpdateContainsUnknownDegreesOfFreedomError`](#class-stateupdatecontainsunknowndegreesoffreedomerror) (2 methods), [`StateUpdateContainsNonNumericValuesError`](#class-stateupdatecontainsnonnumericvalueserror) (2 methods), [`WorldHasNoSynchronizerError`](#class-worldhasnosynchronizererror) (2 methods), [`WorldHasMultipleSynchronizersError`](#class-worldhasmultiplesynchronizerserror) (2 methods), [`WorldHasMultipleTfPublishersError`](#class-worldhasmultipletfpublisherserror) (2 methods), [`ApplyMissedMessagesWhileWorldIsBeingModifiedError`](#class-applymissedmessageswhileworldisbeingmodifiederror) (2 methods), [`DuplicateWorldEntityError`](#class-duplicateworldentityerror) (2 methods), [`DuplicateRobotAssignmentsError`](#class-duplicaterobotassignmentserror) (2 methods), [`ParsingError`](#class-parsingerror) (2 methods), [`PackageResolutionError`](#class-packageresolutionerror) (2 methods), [`PathResolutionError`](#class-pathresolutionerror) (2 methods), [`DatasetServerError`](#class-datasetservererror) (2 methods), [`WorldEntityNotFoundError`](#class-worldentitynotfounderror) (2 methods), [`MissingDefaultCameraError`](#class-missingdefaultcameraerror) (2 methods), [`NoLaserScanReceived`](#class-nolaserscanreceived) (2 methods), [`InputAlreadyAddedError`](#class-inputalreadyaddederror) (2 methods), [`AlreadyTrackedByTfFrameError`](#class-alreadytrackedbytfframeerror) (2 methods), [`UnboundMessageTypeError`](#class-unboundmessagetypeerror) (2 methods), [`ConnectionCannotBeTrackedByTfFrameError`](#class-connectioncannotbetrackedbytfframeerror) (2 methods), [`InvalidBeamCount`](#class-invalidbeamcount) (2 methods), [`InvalidScanPattern`](#class-invalidscanpattern) (2 methods), [`MissingWorldError`](#class-missingworlderror) (2 methods), [`WorldEntityWithIDNotFoundError`](#class-worldentitywithidnotfounderror) (3 methods), [`AlreadyBelongsToAWorldError`](#class-alreadybelongstoaworlderror) (2 methods), [`DoesNotBelongToAWorldError`](#class-doesnotbelongtoaworlderror) (2 methods), [`WorldEntityWithIDNotInKwargs`](#class-worldentitywithidnotinkwargs) (2 methods), [`AmbiguousNameError`](#class-ambiguousnameerror) (0 methods), [`UnresolvedNameError`](#class-unresolvednameerror) (0 methods), [`RootNodeNotFoundError`](#class-rootnodenotfounderror) (2 methods), [`CollisionCheckingError`](#class-collisioncheckingerror) (0 methods), [`InvalidCollisionCheckError`](#class-invalidcollisioncheckerror) (0 methods), [`NegativeCollisionCheckingDistanceError`](#class-negativecollisioncheckingdistanceerror) (2 methods), [`InvalidBodiesInCollisionCheckError`](#class-invalidbodiesincollisioncheckerror) (2 methods), [`BodyHasNoGeometryError`](#class-bodyhasnogeometryerror) (2 methods), [`TemporaryCollisionRulesDependOnOrder`](#class-temporarycollisionrulesdependonorder) (2 methods), [`AtomicWorldModificationNotAtomic`](#class-atomicworldmodificationnotatomic) (2 methods), [`PointOccupiedError`](#class-pointoccupiederror) (2 methods), [`MultiSimError`](#class-multisimerror) (0 methods), [`QuaternionConversionError`](#class-quaternionconversionerror) (2 methods), [`MujocoError`](#class-mujocoerror) (0 methods), [`MujocoEntityNotFoundError`](#class-mujocoentitynotfounderror) (2 methods), [`VideoRecordingError`](#class-videorecordingerror) (0 methods), [`VideoRecordingAlreadyStartedError`](#class-videorecordingalreadystartederror) (2 methods), [`VideoRecordingNotStartedError`](#class-videorecordingnotstartederror) (2 methods), [`EmptyWorldVideoRecordingError`](#class-emptyworldvideorecordingerror) (2 methods), [`EmptyVideoRecordingError`](#class-emptyvideorecordingerror) (2 methods), [`InvalidVideoRecordingRateError`](#class-invalidvideorecordingrateerror) (2 methods), [`MergedRobotAnnotationNotFound`](#class-mergedrobotannotationnotfound) (2 methods), [`ConnectionsOutsideEndEffector`](#class-connectionsoutsideendeffector) (2 methods), [`ExerciseVerificationFailed`](#class-exerciseverificationfailed) (2 methods), [`NothingHeld`](#class-nothingheld) (2 methods), [`NoGraspGeometry`](#class-nograspgeometry) (2 methods), [`GraspNotOnObjectError`](#class-graspnotonobjecterror) (2 methods), [`GripperAxesNotPerpendicular`](#class-gripperaxesnotperpendicular) (2 methods), [`MoreThanOneBodyHeld`](#class-morethanonebodyheld) (2 methods), [`NoSupportingSurfaceError`](#class-nosupportingsurfaceerror) (2 methods), [`DuplicateSimulatorPropertyError`](#class-duplicatesimulatorpropertyerror) (2 methods), [`SimulationNotStartedError`](#class-simulationnotstartederror) (2 methods), [`SimulationAlreadyRunningError`](#class-simulationalreadyrunningerror) (2 methods), [`SnapshotDoesNotFitSimulationError`](#class-snapshotdoesnotfitsimulationerror) (2 methods), [`ObjectHasNoWidthWithoutCollision`](#class-objecthasnowidthwithoutcollision) (2 methods)

## Classes

### Class `NoJointStateWithType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L67-L78`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L67-L78) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a JointState type is search which is not defined.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_state` | `JointStateType` | *(required)* |  |

#### `NoJointStateWithType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L74-L75`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L74-L75) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoJointStateWithType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L77-L78`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L77-L78) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MalformedHexColor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L82-L100`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L82-L100) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a string meant to name a color is not written as hex digits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hex_color` | `str` | *(required)* | The string that was read as a color. |

#### `MalformedHexColor.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L92-L93`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L92-L93) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MalformedHexColor.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L95-L100`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L95-L100) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownWorldModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L104-L121`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L104-L121) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when an unknown world modification is attempted.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `call` | `Callable` | *(required)* |  |
| `kwargs` | `dict[str, Any]` | *(required)* |  |

#### `UnknownWorldModification.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L112-L114`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L112-L114) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `getattr`, `repr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownWorldModification.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L116-L121`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L116-L121) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MismatchingIDsInWorldModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L125-L154`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L125-L154) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Raised when the UUIDs of a world modification during application are not consistent
with the UUIDs assigned during initialization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modification_type` | `type[WorldModification]` | *(required)* |  |
| `original_uuids` | `list[UUID]` | *(required)* | The original UUIDs of the Modification. |
| `actual_uuids` | `list[UUID]` | *(required)* | The actual UUIDs of the Modification. |

#### `MismatchingIDsInWorldModification.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L143-L148`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L143-L148) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MismatchingIDsInWorldModification.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L150-L154`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L150-L154) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LogicalError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L158-L162`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L158-L162) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

An error that happens due to mistake in the logical operation or usage of the API
during runtime.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NegativeConnectionVelocity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L166-L185`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L166-L185) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

An error that happens when a negative velocity limit is provided for a connection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_name` | `str \| PrefixedName` | *(required)* | The name of the connection for which the velocity limit is negative. |
| `velocity` | `float` | *(required)* | The negative velocity limit. |

#### `NegativeConnectionVelocity.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L181-L182`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L181-L182) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NegativeConnectionVelocity.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L184-L185`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L184-L185) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DofNotInWorldStateError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L189-L205`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L189-L205) | **Bases:** `DataclassException`, `KeyError` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 4 test

An exception raised when a degree of freedom is not found in the world's state
dictionary.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dof_id` | `UUID` | *(required)* |  |

#### `DofNotInWorldStateError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L197-L198`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L197-L198) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DofNotInWorldStateError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L200-L205`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L200-L205) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `IncorrectWorldStateValueShapeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L209-L223`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L209-L223) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

An exception raised when the shape of a value in the world's state dictionary is
incorrect.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dof_id` | `UUID` | *(required)* |  |

#### `IncorrectWorldStateValueShapeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L217-L220`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L217-L220) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `IncorrectWorldStateValueShapeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L222-L223`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L222-L223) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WrongWorldModelVersion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L227-L243`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L227-L243) | **Bases:** `LogicalError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Raised when a specific world model version is required.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_version` | `int` | *(required)* |  |
| `actual_version` | `int` | *(required)* |  |

#### `WrongWorldModelVersion.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L235-L240`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L235-L240) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WrongWorldModelVersion.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L242-L243`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L242-L243) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonMonotonicTimeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L247-L260`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L247-L260) | **Bases:** `LogicalError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when attempting to append a world state with a time that is not strictly
greater than the last time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `last_time` | `float` | *(required)* |  |
| `attempted_time` | `float` | *(required)* |  |

#### `NonMonotonicTimeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L256-L257`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L256-L257) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonMonotonicTimeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L259-L260`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L259-L260) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MismatchingCommandLengthError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L264-L276`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L264-L276) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

An exception raised when the length of a command does not match the expected length.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_length` | `int` | *(required)* |  |
| `actual_length` | `int` | *(required)* |  |

#### `MismatchingCommandLengthError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L272-L273`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L272-L273) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MismatchingCommandLengthError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L275-L276`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L275-L276) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UsageError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L280-L283`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L280-L283) | **Bases:** `LogicalError` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 2 test

An exception raised when an incorrect usage of the API is encountered.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InvalidCameraResolutionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L287-L309`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L287-L309) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a camera resolution cannot describe an image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `int` | *(required)* | The invalid image width. |
| `height` | `int` | *(required)* | The invalid image height. |

#### `InvalidCameraResolutionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L302-L306`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L302-L306) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidCameraResolutionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L308-L309`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L308-L309) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidCameraFieldOfViewError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L313-L335`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L313-L335) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Raised when camera viewing angles cannot describe a projection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `horizontal_angle` | `float` | *(required)* | Invalid horizontal viewing angle in radians. |
| `vertical_angle` | `float` | *(required)* | Invalid vertical viewing angle in radians. |

#### `InvalidCameraFieldOfViewError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L328-L332`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L328-L332) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidCameraFieldOfViewError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L334-L335`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L334-L335) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidCameraDistortionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L339-L358`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L339-L358) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Raised when distortion coefficients do not match their model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `str` | *(required)* | Distortion model whose coefficients are invalid. |
| `reason` | `str` | *(required)* | Reason the distortion value is invalid. |

#### `InvalidCameraDistortionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L354-L355`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L354-L355) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidCameraDistortionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L357-L358`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L357-L358) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidPinholeCameraModelError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L362-L376`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L362-L376) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

Raised when pinhole calibration parameters cannot describe an image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Reason the calibration is invalid. |

#### `InvalidPinholeCameraModelError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L372-L373`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L372-L373) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidPinholeCameraModelError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L375-L376`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L375-L376) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidCameraRangeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L380-L402`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L380-L402) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

Raised when a camera distance interval is empty or negative.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_distance` | `float` | *(required)* | Invalid minimum distance in meters. |
| `maximum_distance` | `float` | *(required)* | Invalid maximum distance in meters. |

#### `InvalidCameraRangeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L395-L399`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L395-L399) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidCameraRangeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L401-L402`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L401-L402) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ROSNodeNotRegisteredError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L406-L418`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L406-L418) | **Bases:** `UsageError`, `RuntimeError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Raised when shared ROS node access is requested before registration.

#### `ROSNodeNotRegisteredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L411-L412`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L411-L412) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ROSNodeNotRegisteredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L414-L418`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L414-L418) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldValidationError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L422-L431`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L422-L431) | **Bases:** `LogicalError` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 0 test

Raised when the world fails validation, e.g., when the kinematic structure is not a
tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world that failed validation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldIsNotATreeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L435-L447`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L435-L447) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Raised when the kinematic structure of the world is not a tree during validation.

#### `WorldIsNotATreeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L440-L444`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L440-L444) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldIsNotATreeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L446-L447`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L446-L447) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PartiallyAppliedWorldModificationError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L451-L498`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L451-L498) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 9 test

Raised when an exception escapes a modification block after the block already
changed the world.

The changes stay in the world, but they are neither in its modification history nor
published, so copies and synchronized worlds no longer match it.

> **Warning:**
    This always signals a bug, never a condition to handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause` | `Exception` | *(required)* | The exception that escaped the modification block. |
| `applied_modifications` | `WorldModelModificationBlock` | *(required)* | The modifications the block applied to the world before the exception. |

#### `PartiallyAppliedWorldModificationError.issue_tracker_url`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L474-L478`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L474-L478) (5 LOC)

```python
@classproperty
def issue_tracker_url(cls) -> str
```

**Explanation:** Class-level property returning `'https://github.com/cram2/cognitive_robot_abstract_machine/issues'`.

**Returns:** `str` — Where to report a failed modification block.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:497 (PartiallyAppliedWorldModificationError.suggest_correction)`

#### `PartiallyAppliedWorldModificationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L480-L490`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L480-L490) (11 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`, `len`, `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PartiallyAppliedWorldModificationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L492-L498`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L492-L498) (7 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InsufficientModificationHistoryError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L502-L525`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L502-L525) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when attempting to roll back more modification blocks than the world's
history contains.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `requested_count` | `int` | *(required)* | The number of modification blocks that were requested to be rolled back. |
| `available_count` | `int` | *(required)* | The number of modification blocks actually available in the world's history. |

#### `InsufficientModificationHistoryError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L518-L522`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L518-L522) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InsufficientModificationHistoryError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L524-L525`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L524-L525) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidRollbackVersionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L529-L551`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L529-L551) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when attempting to roll back to a version the world has not (yet) reached.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_version` | `int` | *(required)* | The version that was requested. |
| `current_version` | `int` | *(required)* | The version the world is currently at. |

#### `InvalidRollbackVersionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L544-L548`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L544-L548) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidRollbackVersionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L550-L551`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L550-L551) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RollbackBeforeClearError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L555-L579`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L555-L579) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when attempting to roll back to a version from before the world's history was
last cleared, which the history no longer holds the modifications to restore.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_version` | `int` | *(required)* | The version that was requested. |
| `version_at_last_clear` | `int` | *(required)* | The version the world was at when its history was last cleared. |

#### `RollbackBeforeClearError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L571-L576`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L571-L576) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RollbackBeforeClearError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L578-L579`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L578-L579) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldMergedWithItselfError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L583-L597`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L583-L597) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a world is asked to merge itself into itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world that was to be merged with itself. |

#### `WorldMergedWithItselfError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L593-L594`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L593-L594) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldMergedWithItselfError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L596-L597`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L596-L597) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldContainsOrphanedDegreeOfFreedom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L601-L619`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L601-L619) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when the kinematic structure of the world contains orphaned degrees of
freedom during validation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `actual_dofs` | `set[DegreeOfFreedom]` | *(required)* | The actual degrees of freedom used in connections. |

#### `WorldContainsOrphanedDegreeOfFreedom.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L612-L616`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L612-L616) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldContainsOrphanedDegreeOfFreedom.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L618-L619`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L618-L619) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldEntityWithIDBelongsToAnotherWorld`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L623-L650`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L623-L650) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when looking an id up in a world answers with an entity that reports
belonging to a different world.

A world's lookup tables are meant to hold only its own entities, so this means one
was left registered here after being added elsewhere. Only a
`semantic_digital_twin.world_description.world_entity.WorldEntityWithID` is
looked up by id, which is why an entity without one cannot reach this.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_entity` | `WorldEntityWithID` | *(required)* | The entity that was found under this world but reports another one. |

#### `WorldEntityWithIDBelongsToAnotherWorld.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L639-L644`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L639-L644) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldEntityWithIDBelongsToAnotherWorld.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L646-L650`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L646-L650) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldHasNoUniqueRootError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L654-L671`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L654-L671) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a non-empty world has none or more than one root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `possible_roots` | `list[KinematicStructureEntity]` | *(required)* | The kinematic structure entities without incoming connections that were found. |

#### `WorldHasNoUniqueRootError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L664-L668`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L664-L668) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldHasNoUniqueRootError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L670-L671`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L670-L671) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CopiedWorldDiffersFromOriginalError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L675-L693`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L675-L693) | **Bases:** `WorldValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when deepcopying a world does not reproduce the original world's entities.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `differing_entity_hashes` | `list[int]` | *(required)* | Hashes of the entities that are only in the original world or only in the copy. |

#### `CopiedWorldDiffersFromOriginalError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L685-L690`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L685-L690) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CopiedWorldDiffersFromOriginalError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L692-L693`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L692-L693) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoControlledConnectionInChainError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L697-L720`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L697-L720) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when the kinematic chain between two entities contains no controlled
connection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `KinematicStructureEntity` | *(required)* | The start of the chain. |
| `tip` | `KinematicStructureEntity` | *(required)* | The end of the chain. |

#### `NoControlledConnectionInChainError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L713-L717`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L713-L717) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoControlledConnectionInChainError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L719-L720`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L719-L720) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RobotPartBelongsToAnotherRobotError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L724-L743`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L724-L743) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a robot part refers to a robot other than the one that holds it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_part` | `AbstractRobotPart` | *(required)* | The robot part whose robot reference was checked. |
| `robot` | `AbstractRobot` | *(required)* | The robot that holds the part but is not referred to by it. |

#### `RobotPartBelongsToAnotherRobotError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L739-L740`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L739-L740) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RobotPartBelongsToAnotherRobotError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L742-L743`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L742-L743) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidConnectionLimits`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L747-L767`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L747-L767) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the lower limit is not less than the upper limit for a degree of
freedom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `PrefixedName` | *(required)* | The name of the degree of freedom. |
| `limits` | `DegreeOfFreedomLimits` | *(required)* | The invalid limits. |

#### `InvalidConnectionLimits.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L763-L764`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L763-L764) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidConnectionLimits.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L766-L767`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L766-L767) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingPositionLimits`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L771-L794`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L771-L794) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when a target position must be derived from the limits of a degree of freedom
that declares no position limits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `PrefixedName` | *(required)* | The name of the degree of freedom. |
| `limits` | `DegreeOfFreedomLimits` | *(required)* | The limits without positions. |

#### `MissingPositionLimits.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L787-L791`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L787-L791) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingPositionLimits.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L793-L794`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L793-L794) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingConnectionParentError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L798-L818`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L798-L818) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a connection is spawned without a parent kinematic structure entity.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_name` | `str \| None` | *(required)* | The name of the connection specification that was spawned without a parent. |

#### `MissingConnectionParentError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L808-L812`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L808-L812) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingConnectionParentError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L814-L818`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L814-L818) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnnormalizedScrewAxisError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L822-L845`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L822-L845) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the screw axis of a screw axis connection is not normalized: one that
rotates must rotate one radian per unit of position, and one that does not rotate
must translate one meter per unit of position.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `screw_axis` | `ScrewAxis` | *(required)* | The screw axis the connection was given. |

#### `UnnormalizedScrewAxisError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L834-L838`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L834-L838) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.screw_axis.to_np().tolist`, `self.screw_axis.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnnormalizedScrewAxisError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L840-L845`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L840-L845) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ScrewAxisWithoutTranslationError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L849-L867`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L849-L867) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a translation is asked of a screw axis connection that only rotates its
child, so that no position advances the child along the axis.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `screw_axis` | `ScrewAxis` | *(required)* | The screw axis of the connection. |

#### `ScrewAxisWithoutTranslationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L860-L864`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L860-L864) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.screw_axis.to_np().tolist`, `self.screw_axis.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ScrewAxisWithoutTranslationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L866-L867`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L866-L867) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingURDFJointAxisError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L871-L892`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L871-L892) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a movable URDF joint declares no axis to move along.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_name` | `str` | *(required)* | The name of the joint that declares no axis. |
| `joint_type` | `str` | *(required)* | The URDF type of the joint. |

#### `MissingURDFJointAxisError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L886-L887`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L886-L887) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingURDFJointAxisError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L889-L892`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L889-L892) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ZeroLengthURDFJointAxisError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L896-L910`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L896-L910) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a URDF joint declares an axis of zero length, which names no direction.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_name` | `str` | *(required)* | The name of the joint whose axis has zero length. |

#### `ZeroLengthURDFJointAxisError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L906-L907`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L906-L907) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ZeroLengthURDFJointAxisError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L909-L910`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L909-L910) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MimicDofLimitOverwriteError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L914-L931`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L914-L931) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when trying to overwrite the limits of a mimic degree of freedom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dof_name` | `PrefixedName` | *(required)* | The name of the mimic degree of freedom. |

#### `MimicDofLimitOverwriteError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L924-L928`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L924-L928) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MimicDofLimitOverwriteError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L930-L931`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L930-L931) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MismatchingWorld`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L935-L961`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L935-L961) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Raised when two entities belong to different worlds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_world` | `World` | *(required)* | The expected world. |
| `given_world` | `World` | *(required)* | The given world. |

#### `MismatchingWorld.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L950-L955`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L950-L955) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MismatchingWorld.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L957-L961`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L957-L961) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownSemanticRelationshipField`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L965-L1001`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L965-L1001) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 8 test

Raised when a field name is given that is not a field of the annotation for the kind
of semantic relationship asked about.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation` | `type[SemanticAnnotation]` | *(required)* | The annotation type whose field was asked for. |
| `field_name` | `str` | *(required)* | The field name that is not a field of the kind of relationship. |
| `relationship_type` | `type[IsSemanticRelationship]` | *(required)* | The kind of semantic relationship the field was asked for. |
| `available_fields` | `list[str]` | *(required)* | The names of the annotation's fields of that kind of relationship. |

#### `UnknownSemanticRelationshipField.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L991-L995`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L991-L995) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownSemanticRelationshipField.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L997-L1001`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L997-L1001) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoFieldAcceptsEntity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1005-L1038`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1005-L1038) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 11 test

Raised when an entity is to be related to an annotation, but no field of the
annotation for that kind of semantic relationship accepts its type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation` | `SemanticAnnotation` | *(required)* | The annotation the entity was to be related to. |
| `entity` | `Any` | *(required)* | The entity no field accepts. |
| `relationship_type` | `type[IsSemanticRelationship]` | *(required)* | The kind of semantic relationship the entity was to be related by. |

#### `NoFieldAcceptsEntity.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1026-L1031`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1026-L1031) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoFieldAcceptsEntity.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1033-L1038`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1033-L1038) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SeveralFieldsAcceptEntity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1042-L1077`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1042-L1077) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when an entity is to be related to an annotation, but several fields of the
annotation for that kind of semantic relationship accept its type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation` | `SemanticAnnotation` | *(required)* | The annotation the entity was to be related to. |
| `entity` | `Any` | *(required)* | The entity several fields accept. |
| `relationship_type` | `type[IsSemanticRelationship]` | *(required)* | The kind of semantic relationship the entity was to be related by. |
| `field_names` | `list[str]` | *(required)* | The names of the fields that accept the entity. |

#### `SeveralFieldsAcceptEntity.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1068-L1074`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1068-L1074) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`, `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SeveralFieldsAcceptEntity.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1076-L1077`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1076-L1077) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CollisionDiffersFromVisualError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1081-L1103`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1081-L1103) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a part is split off a body whose collision shapes are not its visual
shapes, such as a convex decomposition, which cutting the visual shapes would throw
away.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_name` | `PrefixedName` | *(required)* | The name of the body. |

#### `CollisionDiffersFromVisualError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1093-L1097`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1093-L1097) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CollisionDiffersFromVisualError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1099-L1103`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1099-L1103) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoSinglePartWholeRelationshipField`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1107-L1137`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1107-L1137) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when the part-whole relationship field a part goes to is chosen by the part's
type alone, but not exactly one field of the annotation holds parts of that type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation` | `type[HasRootBody]` | *(required)* | The annotation type the part is for. |
| `part_type` | `type[HasRootBody]` | *(required)* | The type of the part. |
| `matching_fields` | `list[str]` | *(required)* | The names of the annotation's part-whole relationship fields that hold parts of that type. |

#### `NoSinglePartWholeRelationshipField.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1129-L1134`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1129-L1134) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`, `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoSinglePartWholeRelationshipField.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1136-L1137`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1136-L1137) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PartWholeCardinalityError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1141-L1165`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1141-L1165) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a part specification supplies a list of parts for a singular (non-to-
many) part-whole relationship field.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation_type_name` | `str` | *(required)* | The name of the annotation type the parts were being mounted onto. |
| `field_name` | `str` | *(required)* | The singular part-whole relationship field that was given a list of parts. |

#### `PartWholeCardinalityError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1157-L1162`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1157-L1162) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PartWholeCardinalityError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1164-L1165`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1164-L1165) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PartWholeFieldInAnnotationKwargs`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1169-L1196`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1169-L1196) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when `annotation_kwargs` contains a key that names a part-whole
relationship field.

Such fields must be supplied via `part_specifications` on the annotation
specification factory so they are spawned and mounted, not passed straight to the
annotation constructor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation_type_name` | `str` | *(required)* | The name of the annotation type the keyword arguments were meant for. |
| `field_names` | `list[str]` | *(required)* | The offending `annotation_kwargs` keys that name part-whole relationship fields. |

#### `PartWholeFieldInAnnotationKwargs.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1189-L1193`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1189-L1193) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PartWholeFieldInAnnotationKwargs.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1195-L1196`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1195-L1196) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MechanicalJointAlreadyMounted`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1200-L1226`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1200-L1226) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when a mechanical joint that already connects a child is mounted onto a
different whole.

If you think a single Mechanical Joint should be able to have multiple children,
contact @LucaKro.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint` | `SemanticAnnotation` | *(required)* | The mechanical joint being mounted. |
| `main_has_root_body_annotation` | `SemanticAnnotation` | *(required)* | The annotation (the whole) the joint was being mounted onto. |

#### `MechanicalJointAlreadyMounted.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1219-L1223`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1219-L1223) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MechanicalJointAlreadyMounted.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1225-L1226`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1225-L1226) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SemanticAnnotationCircularDependencyError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1230-L1244`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1230-L1244) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a circular dependency between semantic annotations is detected.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotations` | `list[SemanticAnnotation]` | *(required)* | The list of semantic annotations that in which a circular dependency is detected. |

#### `SemanticAnnotationCircularDependencyError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1240-L1241`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1240-L1241) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SemanticAnnotationCircularDependencyError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1243-L1244`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1243-L1244) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingMovableJointError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1248-L1269`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1248-L1269) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 7 test

Raised when a part is to be moved, but nothing moves it: its root is fixed to its
parent.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation` | `SemanticAnnotation` | *(required)* | The part that has no movable joint. |

#### `MissingMovableJointError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1259-L1263`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1259-L1263) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingMovableJointError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1265-L1269`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1265-L1269) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingSemanticAnnotationError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1273-L1295`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1273-L1295) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a semantic annotation is required but missing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_class` | `type[SemanticAnnotation]` | *(required)* | The semantic annotation class that requires another semantic annotation. |
| `missing_semantic_annotation_class` | `type[SemanticAnnotation]` | *(required)* | The missing semantic annotation class. |

#### `MissingSemanticAnnotationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1288-L1292`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1288-L1292) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingSemanticAnnotationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1294-L1295`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1294-L1295) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidPlaneDimensions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1299-L1318`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1299-L1318) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 7 test

Raised when the depth of a plane is not less than its width or height.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `Scale` | *(required)* | The scale of the plane. |
| `clazz` | `type` | *(required)* | The class for which the dimensions are invalid. |

#### `InvalidPlaneDimensions.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1314-L1315`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1314-L1315) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidPlaneDimensions.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1317-L1318`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1317-L1318) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `HandleWiderThanLong`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1322-L1342`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1322-L1342) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a handle scale is wider (y) than it is long (z).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `Scale` | *(required)* | The scale the handle geometry was requested with. |

#### `HandleWiderThanLong.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1332-L1336`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1332-L1336) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `HandleWiderThanLong.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1338-L1342`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1338-L1342) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UselessConceptError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1346-L1361`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1346-L1361) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Used to indicate that the operation the user is trying to perform is not useful in
the current context, even though it might be technically possible.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Why the operation is not useful in this context. |

#### `UselessConceptError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1357-L1358`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1357-L1358) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UselessConceptError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1360-L1361`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1360-L1361) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidHingeActiveAxis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1365-L1379`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1365-L1379) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when an invalid axis is provided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis` | `Vector3` | *(required)* | The invalid axis. |

#### `InvalidHingeActiveAxis.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1375-L1376`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1375-L1376) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidHingeActiveAxis.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1378-L1379`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1378-L1379) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SemanticAnnotationNotInWorldError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1383-L1393`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1383-L1393) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation` | `SemanticAnnotation` | *(required)* |  |

#### `SemanticAnnotationNotInWorldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1386-L1390`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1386-L1390) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SemanticAnnotationNotInWorldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1392-L1393`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1392-L1393) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingWorldModificationContextError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1397-L1416`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1397-L1416) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 6 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function` | `Callable` | *(required)* |  |

#### `MissingWorldModificationContextError._public_function_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1400-L1402`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1400-L1402) (3 LOC)

```python
def _public_function_name(self) -> str
```

**Explanation:** Extracts `self.function.__name__` (falling back to `repr(self.function)`) and strips leading underscores so error-correction messages point callers to the public `World` API rather than internal `_` helpers.

**Returns:** `str`

**Implementation Details:**
- Key calls: `getattr(self.function, '__name__', repr(self.function)).lstrip`, `getattr`, `repr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:1406 (MissingWorldModificationContextError.error_message)`, `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:1411 (MissingWorldModificationContextError.suggest_correction)`

#### `MissingWorldModificationContextError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1404-L1408`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1404-L1408) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self._public_function_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingWorldModificationContextError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1410-L1416`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1410-L1416) (7 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `self._public_function_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MismatchingPublishChangesAttribute`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1420-L1443`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1420-L1443) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

Raised when trying to enter a nested world modification or state batch context with
a different publish_changes policy than the context it is nested in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `active_publish_changes` | `bool` | *(required)* | The publish_changes of the currently active context. |
| `proposed_publish_changes` | `bool` | *(required)* | The publish_changes of the context that is being entered. |

#### `MismatchingPublishChangesAttribute.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1436-L1440`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1436-L1440) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MismatchingPublishChangesAttribute.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1442-L1443`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1442-L1443) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingPublishChangesKWARG`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1447-L1458`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1447-L1458) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kwargs` | `dict[str, Any]` | *(required)* |  |

#### `MissingPublishChangesKWARG.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1450-L1455`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1450-L1455) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingPublishChangesKWARG.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1457-L1458`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1457-L1458) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StateUpdateContainsUnknownDegreesOfFreedomError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1462-L1485`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1462-L1485) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Raised when a WorldStateUpdate is received that contains one or more DOF identifiers
absent from the world state index.

This indicates a severe model/state desynchronization that must be investigated
rather than silently ignored.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unknown_identifiers` | `list[UUID]` | *(required)* | List of unknown DOF UUIDs that were attempted to update the state of. |

#### `StateUpdateContainsUnknownDegreesOfFreedomError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1476-L1482`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1476-L1482) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StateUpdateContainsUnknownDegreesOfFreedomError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1484-L1485`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1484-L1485) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StateUpdateContainsNonNumericValuesError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1489-L1507`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1489-L1507) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a received WorldStateUpdate gives a degree of freedom a value that is
not a number.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `non_numeric_states` | `list[Any]` | *(required)* | The values that are not numbers. |

#### `StateUpdateContainsNonNumericValuesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1500-L1504`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1500-L1504) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StateUpdateContainsNonNumericValuesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1506-L1507`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1506-L1507) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldHasNoSynchronizerError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1511-L1526`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1511-L1526) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the synchronizer of a world is asked for, but the world publishes its
changes nowhere.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world without a synchronizer. |

#### `WorldHasNoSynchronizerError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1522-L1523`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1522-L1523) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldHasNoSynchronizerError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1525-L1526`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1525-L1526) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldHasMultipleSynchronizersError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1530-L1553`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1530-L1553) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the synchronizer of a world is asked for, but several of them publish
its changes, leaving it undecided which stream a position would refer to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world with more than one synchronizer. |
| `synchronizer_count` | `int` | *(required)* | How many synchronizers publish the changes of the world. |

#### `WorldHasMultipleSynchronizersError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1546-L1550`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1546-L1550) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldHasMultipleSynchronizersError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1552-L1553`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1552-L1553) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldHasMultipleTfPublishersError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1557-L1577`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1557-L1577) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the tf publisher of a world is asked for, but several of them publish
its tf tree, leaving it undecided which one names its frames.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world with more than one tf publisher. |
| `publisher_count` | `int` | *(required)* | How many publishers publish the tf tree of the world. |

#### `WorldHasMultipleTfPublishersError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1573-L1574`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1573-L1574) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldHasMultipleTfPublishersError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1576-L1577`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1576-L1577) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ApplyMissedMessagesWhileWorldIsBeingModifiedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1581-L1595`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1581-L1595) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when apply_missed_messages is called while a modify_world context is active
on the synchronizer's world.

Applying missed messages requires entering a modify_world context internally, which
would conflict with any currently active modify_world context due to mismatching
publish_changes policies.

#### `ApplyMissedMessagesWhileWorldIsBeingModifiedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1591-L1592`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1591-L1592) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ApplyMissedMessagesWhileWorldIsBeingModifiedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1594-L1595`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1594-L1595) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateWorldEntityError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1599-L1611`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1599-L1611) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_entities` | `list[WorldEntity]` | *(required)* |  |

#### `DuplicateWorldEntityError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1602-L1604`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1602-L1604) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateWorldEntityError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1606-L1611`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1606-L1611) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateRobotAssignmentsError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1615-L1637`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1615-L1637) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part is assigned to multiple robots, which should not happen.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_part` | `AbstractRobotPart` | *(required)* | The robot part that is assigned to multiple robots. |
| `robots` | `list[AbstractRobot]` | *(required)* | The robots that are already assigned to the robot part. |

#### `DuplicateRobotAssignmentsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1630-L1634`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1630-L1634) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateRobotAssignmentsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1636-L1637`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1636-L1637) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ParsingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1641-L1652`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1641-L1652) | **Bases:** `DataclassException`, `Exception` | **Decorators:** `@dataclass` | **Class references:** 24 prod, 21 test

An error that happens during parsing of files.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str \| None` | `None` |  |

#### `ParsingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1648-L1649`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1648-L1649) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `semantic_digital_twin.adapters.exceptions.UnsupportedFBXAxis.error_message`, `semantic_digital_twin.adapters.exceptions.UnexpectedArrayShape.error_message`, `semantic_digital_twin.adapters.gazebo.MissingRootElement.error_message`, `semantic_digital_twin.adapters.gazebo.MalformedPose.error_message`, `semantic_digital_twin.adapters.gazebo.UnsupportedJointType.error_message`, `semantic_digital_twin.adapters.gazebo.UnsupportedGeometryType.error_message`, `semantic_digital_twin.adapters.gazebo.UnsupportedPoseReference.error_message`, `semantic_digital_twin.adapters.gazebo.UnsupportedAxisReference.error_message` (+12 more)

#### `ParsingError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1651-L1652`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1651-L1652) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `semantic_digital_twin.adapters.exceptions.UnsupportedFBXAxis.suggest_correction`, `semantic_digital_twin.adapters.exceptions.UnexpectedArrayShape.suggest_correction`, `semantic_digital_twin.adapters.gazebo.MissingRootElement.suggest_correction`, `semantic_digital_twin.adapters.gazebo.MalformedPose.suggest_correction`, `semantic_digital_twin.adapters.gazebo.UnsupportedJointType.suggest_correction`, `semantic_digital_twin.adapters.gazebo.UnsupportedGeometryType.suggest_correction`, `semantic_digital_twin.adapters.gazebo.UnsupportedPoseReference.suggest_correction`, `semantic_digital_twin.adapters.gazebo.UnsupportedAxisReference.suggest_correction` (+12 more)

### Class `PackageResolutionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1656-L1678`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1656-L1678) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 2 test

Raised when a ROS package name cannot be resolved to a directory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | `field(kw_only=True)` | The package name that could not be resolved. |
| `details` | `str \| None` | `field(kw_only=True, default=None)` | Details about why the resolution failed. |

#### `PackageResolutionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1671-L1675`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1671-L1675) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PackageResolutionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1677-L1678`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1677-L1678) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PathResolutionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1682-L1704`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1682-L1704) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 5 test

Raised when a URI cannot be resolved to a local file path.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `uri` | `str` | `field(kw_only=True)` | The URI that could not be resolved. |
| `details` | `str \| None` | `field(kw_only=True, default=None)` | Details about why the resolution failed. |

#### `PathResolutionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1697-L1701`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1697-L1701) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PathResolutionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1703-L1704`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1703-L1704) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DatasetServerError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1708-L1733`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1708-L1733) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a dataset server does not answer with what was asked of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `url` | `str` | `field(kw_only=True)` | The address that was requested. |
| `status_code` | `int` | `field(kw_only=True)` | The status the server answered with. |

#### `DatasetServerError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1723-L1724`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1723-L1724) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DatasetServerError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1726-L1733`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1726-L1733) (8 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldEntityNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1737-L1756`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1737-L1756) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 7 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name_or_hash` | `str \| PrefixedName \| int` | *(required)* |  |
| `suggestions` | `list[str \| PrefixedName]` | `field(default_factory=list)` | Names of existing world entities that closely match the searched name. |

#### `WorldEntityNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1745-L1748`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1745-L1748) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `semantic_digital_twin.exceptions.WorldEntityWithIDNotFoundError.error_message`

#### `WorldEntityNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1750-L1756`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1750-L1756) (7 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `semantic_digital_twin.exceptions.WorldEntityWithIDNotFoundError.suggest_correction`

### Class `MissingDefaultCameraError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1760-L1775`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1760-L1775) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Raised when trying to access the default camera of a robot that does not have a
default camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `type[AbstractRobot]` | *(required)* | The robot that does not have a default camera. |

#### `MissingDefaultCameraError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1771-L1772`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1771-L1772) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingDefaultCameraError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1774-L1775`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1774-L1775) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoLaserScanReceived`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1779-L1793`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1779-L1793) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when reading a lidar that has not received a scan yet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | *(required)* | The topic the lidar is waiting for a scan on. |

#### `NoLaserScanReceived.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1789-L1790`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1789-L1790) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoLaserScanReceived.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1792-L1793`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1792-L1793) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InputAlreadyAddedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1797-L1811`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1797-L1811) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when an input is added to a loop that already applies it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `synchronizer` | `InputSynchronizer` | *(required)* | The input that was added a second time. |

#### `InputAlreadyAddedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1807-L1808`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1807-L1808) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InputAlreadyAddedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1810-L1811`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1810-L1811) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AlreadyTrackedByTfFrameError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1815-L1842`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1815-L1842) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a connection is registered for tf tracking a second time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_name` | `str` | *(required)* | The name of the connection that is already tracked. |
| `tf_parent_frame` | `str` | *(required)* | The tf parent frame the connection is already tracked with. |
| `tf_child_frame` | `str` | *(required)* | The tf child frame the connection is already tracked with. |

#### `AlreadyTrackedByTfFrameError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1835-L1839`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1835-L1839) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AlreadyTrackedByTfFrameError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1841-L1842`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1841-L1842) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnboundMessageTypeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1846-L1866`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1846-L1866) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when a topic subscriber does not name the type of its messages.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subscriber_type` | `type` | *(required)* | The subscriber whose message type is unknown. |

#### `UnboundMessageTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1856-L1860`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1856-L1860) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnboundMessageTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1862-L1866`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1862-L1866) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConnectionCannotBeTrackedByTfFrameError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1870-L1887`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1870-L1887) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a connection without 6 degrees of freedom is registered for tf tracking.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `Connection` | *(required)* | The connection that cannot be tracked. |

#### `ConnectionCannotBeTrackedByTfFrameError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1880-L1884`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1880-L1884) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConnectionCannotBeTrackedByTfFrameError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1886-L1887`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1886-L1887) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidBeamCount`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1891-L1905`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1891-L1905) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when deriving a scan pattern from a beam count too small to space beams by.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `beam_count` | `int` | *(required)* | The beam count that was rejected. |

#### `InvalidBeamCount.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1901-L1902`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1901-L1902) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidBeamCount.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1904-L1905`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1904-L1905) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidScanPattern`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1909-L1928`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1909-L1928) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 3 test

Raised when a scan pattern describes a sweep a scanner cannot perform.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pattern` | `ScanPattern` | *(required)* | The pattern that was rejected. |
| `reason` | `str` | *(required)* | What about the pattern is wrong. |

#### `InvalidScanPattern.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1924-L1925`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1924-L1925) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidScanPattern.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1927-L1928`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1927-L1928) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingWorldError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1932-L1942`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1932-L1942) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Raised when trying to access a world that is None, but a world is required for the
operation.

#### `MissingWorldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1938-L1939`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1938-L1939) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingWorldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1941-L1942`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1941-L1942) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldEntityWithIDNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1946-L1957`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1946-L1957) | **Bases:** `WorldEntityNotFoundError` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name_or_hash` | `UUID` | `None` |  |

#### `WorldEntityWithIDNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1949-L1950`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1949-L1950) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.WorldEntityNotFoundError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldEntityWithIDNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1952-L1953`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1952-L1953) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.WorldEntityNotFoundError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

#### `WorldEntityWithIDNotFoundError.id`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1956-L1957`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1956-L1957) (2 LOC)

```python
@property
def id(self) -> UUID
```

**Explanation:** Property alias returning `self.name_or_hash` typed as `UUID` so callers catching `WorldEntityWithIDNotFoundError` can inspect the missing entity's identifier directly.

**Returns:** `UUID`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (56 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 260, tests: 451)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/perception.py:130 (PerceptionQuery.to_json)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:150 (TaskWithJointsUnwound.find_blocked_joint)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:209 (TaskFromEarlierPositions.build_for_trial)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:357 (RetryFromEarlierPositions.rebuild_for)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:577 (FailureDiagnoser.last_plan_runs_moving)`, `cramph/src/cramph/causal_edges.py:237 (WorldStateEdges.find_edges)` (+254 more)
- Test references: `test/coraplex_test/test_dataclasses/test_context_extensions.py:81 (test_the_robot_of_a_copied_world_is_its_own_copy)`, `test/coraplex_test/test_demonstrations.py:139 (RecordingDemonstration.populate_scene)`, `test/coraplex_test/test_demonstrations.py:209 (test_simulated_run_puts_the_robot_into_the_scene_it_builds)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:435 (test_isolation_rejected_candidate_never_touches_real_world)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:456 (test_isolation_rejected_candidate_never_touches_real_world)` (+446 more)

### Class `AlreadyBelongsToAWorldError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1961-L1972`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1961-L1972) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* |  |
| `type_trying_to_add` | `type[WorldEntity]` | *(required)* |  |

#### `AlreadyBelongsToAWorldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1965-L1969`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1965-L1969) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AlreadyBelongsToAWorldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1971-L1972`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1971-L1972) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DoesNotBelongToAWorldError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1976-L1995`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1976-L1995) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when trying to use a world entity that does not belong to any world in a
context where it must belong to a world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_entity` | `WorldEntity` | *(required)* | The world entity that does not belong to a world. |

#### `DoesNotBelongToAWorldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1987-L1988`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1987-L1988) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DoesNotBelongToAWorldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1990-L1995`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1990-L1995) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldEntityWithIDNotInKwargs`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L1999-L2028`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L1999-L2028) | **Bases:** `UntrackedObjectError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Raised when a JSON document refers to a world entity that was neither deserialized
from it nor is part of the world it is deserialized into.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `UUID` | *(required)* | The id of the world entity the document refers to. |
| `world_entity_name` | `PrefixedName \| None` | `None` | The name the reference to that entity went by when it was written.  Says which entity is meant where the id alone says nothing. `None` where the reference carries no name, and never used to look an entity up: the id is its identity. |

#### `WorldEntityWithIDNotInKwargs.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2019-L2025`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2019-L2025) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.exceptions.UntrackedObjectError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldEntityWithIDNotInKwargs.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2027-L2028`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2027-L2028) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.exceptions.UntrackedObjectError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousNameError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2031-L2035`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2031-L2035) | **Bases:** `ValueError` | **Class references:** 0 prod, 0 test

Raised when more than one semantic annotation class matches a given name with the
same score.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnresolvedNameError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2038-L2041`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2038-L2041) | **Bases:** `ValueError` | **Class references:** 0 prod, 0 test

Raised when no semantic annotation class matches a given name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RootNodeNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2045-L2059`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2045-L2059) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Raised when the root node cannot be found or is ambiguous in a scene graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `candidates` | `list[str]` | *(required)* | The candidate node names that were considered as potential roots. |

#### `RootNodeNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2055-L2056`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2055-L2056) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RootNodeNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2058-L2059`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2058-L2059) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CollisionCheckingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2063-L2066`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2063-L2066) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Base class for errors during collision checking.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InvalidCollisionCheckError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2070-L2071`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2070-L2071) | **Bases:** `CollisionCheckingError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_check` | `CollisionCheck` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NegativeCollisionCheckingDistanceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2075-L2080`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2075-L2080) | **Bases:** `InvalidCollisionCheckError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

#### `NegativeCollisionCheckingDistanceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2076-L2077`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2076-L2077) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NegativeCollisionCheckingDistanceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2079-L2080`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2079-L2080) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidBodiesInCollisionCheckError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2084-L2089`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2084-L2089) | **Bases:** `InvalidCollisionCheckError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

#### `InvalidBodiesInCollisionCheckError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2085-L2086`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2085-L2086) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidBodiesInCollisionCheckError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2088-L2089`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2088-L2089) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BodyHasNoGeometryError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2093-L2106`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2093-L2106) | **Bases:** `InvalidCollisionCheckError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

#### `BodyHasNoGeometryError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2094-L2103`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2094-L2103) (10 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `' '.join`, `body.has_collision`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `BodyHasNoGeometryError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2105-L2106`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2105-L2106) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TemporaryCollisionRulesDependOnOrder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2110-L2137`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2110-L2137) | **Bases:** `CollisionCheckingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when temporary collision rules are put in force next to others, and which
body pairs are checked at which distance would depend on which of them came first.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rules_in_force` | `list[CollisionRule]` | *(required)* | The temporary rules that were in force already. |
| `added_rules` | `list[CollisionRule]` | *(required)* | The temporary rules that were to be put in force next to them. |

#### `TemporaryCollisionRulesDependOnOrder.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2126-L2131`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2126-L2131) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TemporaryCollisionRulesDependOnOrder.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2133-L2137`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2133-L2137) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AtomicWorldModificationNotAtomic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2141-L2172`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2141-L2172) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Exception raised when atomic world modifications are overlapping.

If this exception is raised, it means that somewhere in the code a function
decorated with @atomic_world_modification triggered another function decorated with
it. This must not happen ever!

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modification` | `Callable` | *(required)* | The callable that tried to atomically modify the world. |
| `world` | `World` | *(required)* | The world where this happened. |

#### `AtomicWorldModificationNotAtomic.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2160-L2166`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2160-L2166) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AtomicWorldModificationNotAtomic.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2168-L2172`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2168-L2172) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PointOccupiedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2176-L2191`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2176-L2191) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 8 test

Error that is raised when a pose is occupied or not in the search space of a
Connectivity Graphs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point` | `Point` | *(required)* | The point that is occupied. |

#### `PointOccupiedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2187-L2188`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2187-L2188) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PointOccupiedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2190-L2191`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2190-L2191) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MultiSimError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2195-L2198`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2195-L2198) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Base class for all MultiSim-related exceptions.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QuaternionConversionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2202-L2224`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2202-L2224) | **Bases:** `MultiSimError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a rotation matrix cannot be converted to a quaternion.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rotation_matrix` | `Any` | *(required)* | The rotation matrix that could not be converted. |
| `reason` | `str` | *(required)* | The error message of the underlying conversion failure. |

#### `QuaternionConversionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2217-L2221`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2217-L2221) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `QuaternionConversionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2223-L2224`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2223-L2224) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MujocoError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2227-L2230`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2227-L2230) | **Bases:** `MultiSimError` | **Class references:** 1 prod, 0 test

Base class for all MuJoCo-related exceptions.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoEntityNotFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2233-L2246`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2233-L2246) | **Bases:** `MujocoError` | **Class references:** 13 prod, 0 test

Raised when a MuJoCo entity of a given type and name cannot be found.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_name` | `str` | *(required)* |  |
| `entity_type` | `mujoco.mjtObj` | *(required)* |  |
| `action` | `str` | `'find'` |  |

#### `MujocoEntityNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2242-L2243`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2242-L2243) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MujocoEntityNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2245-L2246`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2245-L2246) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `VideoRecordingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2250-L2255`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2250-L2255) | **Bases:** `MultiSimError` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Base class for all
`semantic_digital_twin.adapters.mujoco_video_recording.MujocoVideoRecorder`
exceptions.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VideoRecordingAlreadyStartedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2259-L2276`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2259-L2276) | **Bases:** `VideoRecordingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when
:meth:`~semantic_digital_twin.adapters.mujoco_video_recording.MujocoVide
oRecorder.start`
is called on a recorder that is already recording.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world the recorder is already recording. |

#### `VideoRecordingAlreadyStartedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2272-L2273`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2272-L2273) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `VideoRecordingAlreadyStartedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2275-L2276`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2275-L2276) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `VideoRecordingNotStartedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2280-L2297`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2280-L2297) | **Bases:** `VideoRecordingError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Raised when
:meth:`~semantic_digital_twin.adapters.mujoco_video_recording.MujocoVide
oRecorder.stop`
is called on a recorder that was never started.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world the recorder was supposed to be recording. |

#### `VideoRecordingNotStartedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2293-L2294`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2293-L2294) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `VideoRecordingNotStartedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2296-L2297`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2296-L2297) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyWorldVideoRecordingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2301-L2318`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2301-L2318) | **Bases:** `VideoRecordingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a default overview camera cannot be computed because the world has no
geometry to frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world that has no geometry. |

#### `EmptyWorldVideoRecordingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2312-L2315`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2312-L2315) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyWorldVideoRecordingError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2317-L2318`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2317-L2318) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyVideoRecordingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2322-L2338`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2322-L2338) | **Bases:** `VideoRecordingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when
`semantic_digital_twin.adapters.mujoco_video_recording.RecordedVideo.write`
is called on a recording that has no frames.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `output_path` | `Path` | *(required)* | The path the (empty) video was supposed to be written to. |

#### `EmptyVideoRecordingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2334-L2335`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2334-L2335) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyVideoRecordingError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2337-L2338`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2337-L2338) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidVideoRecordingRateError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2342-L2363`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2342-L2363) | **Bases:** `VideoRecordingError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Raised when a
`semantic_digital_twin.adapters.mujoco_video_recording.MujocoVideoRecorder`
is configured with a non-positive rate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_name` | `str` | *(required)* | The name of the misconfigured field. |
| `value` | `int` | *(required)* | The non-positive value that was given. |

#### `InvalidVideoRecordingRateError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2359-L2360`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2359-L2360) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidVideoRecordingRateError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2362-L2363`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2362-L2363) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MergedRobotAnnotationNotFound`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2367-L2393`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2367-L2393) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 1 test

Raised when merging a robot into a world produced no semantic annotation for the
branch the robot was annotated on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation_type_name` | `str` | *(required)* | The name of the robot annotation type that was expected in the merged world. |
| `annotation_root_id` | `UUID` | *(required)* | The identifier of the annotated robot's root entity. |

#### `MergedRobotAnnotationNotFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2383-L2387`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2383-L2387) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MergedRobotAnnotationNotFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2389-L2393`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2389-L2393) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConnectionsOutsideEndEffector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2397-L2424`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2397-L2424) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a gripper specification's joint state moves connections that do not
belong to the specification's end effector.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector the specification was built for. |
| `foreign_connection_names` | `list[str]` | *(required)* | The names of the connections in the joint state that are not active connections of the end effector. |

#### `ConnectionsOutsideEndEffector.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2414-L2418`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2414-L2418) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConnectionsOutsideEndEffector.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2420-L2424`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2420-L2424) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ExerciseVerificationFailed`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2428-L2443`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2428-L2443) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Raised when a solution written in a self-assessment exercise does not satisfy one of
the exercise's requirements.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `requirement` | `str` | *(required)* | The requirement that the solution failed to satisfy. |

#### `ExerciseVerificationFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2439-L2440`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2439-L2440) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ExerciseVerificationFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2442-L2443`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2442-L2443) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NothingHeld`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2447-L2464`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2447-L2464) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the grasp of a gripper that holds nothing is asked for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector that holds nothing. |

#### `NothingHeld.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2457-L2458`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2457-L2458) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NothingHeld.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2460-L2464`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2460-L2464) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoGraspGeometry`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2468-L2489`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2468-L2489) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 4 test

Raised when an object's grasps are derived from its shape, but its root body has no
shape to derive them from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graspable` | `IsGraspable` | *(required)* | The annotation whose grasps were asked for. |

#### `NoGraspGeometry.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2479-L2483`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2479-L2483) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoGraspGeometry.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2485-L2489`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2485-L2489) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspNotOnObjectError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2493-L2515`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2493-L2515) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Raised when a grasp names a place that does not reach the surface of the object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasp` | `ObjectRelativeGrasp` | *(required)* | The grasp that missed. |
| `graspable` | `IsGraspable` | *(required)* | The object it was meant for. |

#### `GraspNotOnObjectError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2508-L2509`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2508-L2509) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspNotOnObjectError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2511-L2515`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2511-L2515) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GripperAxesNotPerpendicular`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2519-L2542`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2519-L2542) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a gripper's closing axis is not perpendicular to its approach axis, so
the two cannot span a grasp frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector stating the axes. |

#### `GripperAxesNotPerpendicular.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2530-L2536`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2530-L2536) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.end_effector.approach_axis.to_np()[:3].tolist`, `self.end_effector.approach_axis.to_np`, `self.end_effector.closing_axis.to_np()[:3].tolist`, `self.end_effector.closing_axis.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GripperAxesNotPerpendicular.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2538-L2542`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2538-L2542) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MoreThanOneBodyHeld`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2546-L2572`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2546-L2572) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a gripper's tool frame has more than one body attached to it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector whose tool frame carries them. |
| `held_bodies` | `list[KinematicStructureEntity]` | *(required)* | The entities attached to that tool frame. |

#### `MoreThanOneBodyHeld.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2561-L2566`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2561-L2566) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MoreThanOneBodyHeld.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2568-L2572`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2568-L2572) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoSupportingSurfaceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2576-L2597`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2576-L2597) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when an annotation's geometry offers no surface anything could be supported
on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation` | `HasSupportingSurface` | *(required)* | The annotation that was asked for its supporting surface. |

#### `NoSupportingSurfaceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2587-L2591`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2587-L2591) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoSupportingSurfaceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2593-L2597`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2593-L2597) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateSimulatorPropertyError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2601-L2622`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2601-L2622) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Raised when an entity carries more than one simulator property of a type of which a
simulator reads exactly one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `property_type` | `type` | *(required)* | The type of property attached more than once. |

#### `DuplicateSimulatorPropertyError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2612-L2616`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2612-L2616) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateSimulatorPropertyError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2618-L2622`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2618-L2622) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SimulationNotStartedError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2626-L2643`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2626-L2643) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a simulation is advanced before it was started.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_name` | `str` | *(required)* | Name of the root of the world whose simulation was advanced too early. |

#### `SimulationNotStartedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2636-L2640`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2636-L2640) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SimulationNotStartedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2642-L2643`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2642-L2643) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SimulationAlreadyRunningError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2647-L2664`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2647-L2664) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a simulation is started while it is already running.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_name` | `str` | *(required)* | Name of the root of the world whose simulation was started twice. |

#### `SimulationAlreadyRunningError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2657-L2661`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2657-L2661) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SimulationAlreadyRunningError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2663-L2664`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2663-L2664) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SnapshotDoesNotFitSimulationError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2668-L2689`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2668-L2689) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a simulation is restored from a snapshot of a simulation that was built
from a different world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_name` | `str` | *(required)* | Name of the root of the world whose simulation the snapshot was restored into. |

#### `SnapshotDoesNotFitSimulationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2679-L2683`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2679-L2683) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SnapshotDoesNotFitSimulationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2685-L2689`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2685-L2689) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ObjectHasNoWidthWithoutCollision`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2693-L2708`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2693-L2708) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the width of an object is asked for, while the object carries no
collision geometry to measure.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_name` | `PrefixedName` | *(required)* | Name of the body whose width was asked for. |

#### `ObjectHasNoWidthWithoutCollision.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2704-L2705`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2704-L2705) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ObjectHasNoWidthWithoutCollision.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/exceptions.py:L2707-L2708`](../../../../../semantic_digital_twin/src/semantic_digital_twin/exceptions.py#L2707-L2708) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
