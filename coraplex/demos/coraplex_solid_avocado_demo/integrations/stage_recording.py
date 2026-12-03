"""
A recording of a run on Isaac Sim's stage: every body the run ever had, each shown only
while it existed and where it was at each frame, without physics, so that Isaac Sim
plays the run back smoothly on its timeline however long each step took to compute.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

from pxr import Sdf, Usd, UsdGeom, UsdPhysics

from integrations.fruit_prims import StagePath
from integrations.isaac_simulation import StageGroupPath

# %% names


class PhysicsNamePrefix(StrEnum):
    """
    The beginnings of the names of the schemas and properties physics gives a prim.
    """

    PHYSICS = "Physics"
    """
    USD's physics schemas, such as ``PhysicsRigidBodyAPI``.
    """

    PHYSX = "Physx"
    """
    PhysX's own schemas, such as ``PhysxContactReportAPI``.
    """

    PHYSICS_PROPERTY = "physics:"
    """
    The properties of USD's physics schemas, such as ``physics:kinematicEnabled``.
    """

    PHYSX_PROPERTY = "physx"
    """
    The properties of PhysX's schemas, such as ``physxRigidBody:sleepThreshold``.
    """

    PHYSICS_BINDING = "material:binding:physics"
    """
    The binding of a physics material.
    """


# %% the recording


@dataclass(kw_only=True)
class StageRecording:
    """
    Copies each prim the live stage gets under :attr:`StagePath.WORLD`, besides the
    physics scene and the joints, into a stage of its own, and samples where each body
    is and whether it exists at a steady rate of simulated time.
    """

    stage: Usd.Stage
    """
    The live stage the run is simulated on.
    """

    frames_per_second: float = 30.0
    """
    How many frames a second of simulated time is recorded in; it is played back at the
    same rate.
    """

    recording: Usd.Stage = field(init=False, default_factory=Usd.Stage.CreateInMemory)
    """
    The stage the run is recorded on.
    """

    shown_bodies: set[str] = field(init=False, default_factory=set)
    """
    The paths of the bodies the live stage had at the last frame recorded.
    """

    last_frame: int = field(init=False, default=-1)
    """
    The last frame recorded; -1 before the first.
    """

    def record(self, *, time: float) -> None:
        """
        Record the live stage as it is at a simulated time, unless the frame that time
        falls in is recorded already.

        :param time: The simulated time, in seconds since the run started.
        """
        frame = math.floor(time * self.frames_per_second)
        if frame <= self.last_frame:
            return
        self.record_frame(frame=frame)

    def record_frame(self, *, frame: int) -> None:
        """
        Record the live stage as it is now as a frame.

        :param frame: The frame, later than any recorded.
        """
        self.last_frame = frame
        self.copy_new_prims()
        world = self.stage.GetPrimAtPath(StagePath.WORLD)
        bodies = {
            str(prim.GetPath())
            for prim in world.GetChildren()
            if prim.HasAPI(UsdPhysics.RigidBodyAPI)
        }
        for path in bodies - self.shown_bodies:
            visibility = self.visibility(path=path)
            if frame > 0:
                visibility.Set(UsdGeom.Tokens.invisible, 0)
            visibility.Set(UsdGeom.Tokens.inherited, frame)
        for path in self.shown_bodies - bodies:
            self.visibility(path=path).Set(UsdGeom.Tokens.invisible, frame)
        self.shown_bodies = bodies
        for path in bodies:
            recorded = self.recording.GetPrimAtPath(path)
            for operation in UsdGeom.Xformable(
                self.stage.GetPrimAtPath(path)
            ).GetOrderedXformOps():
                recorded.GetAttribute(operation.GetName()).Set(operation.Get(), frame)

    def copy_new_prims(self) -> None:
        """
        Copy each prim right under :attr:`StagePath.WORLD` on the live stage that the
        recording does not have yet, with everything under it, as the live stage's root
        layer holds it; the physics scene and the joints are left out.
        """
        if not self.recording.GetPrimAtPath(StagePath.WORLD):
            UsdGeom.SetStageMetersPerUnit(
                self.recording, UsdGeom.GetStageMetersPerUnit(self.stage)
            )
            UsdGeom.SetStageUpAxis(self.recording, UsdGeom.GetStageUpAxis(self.stage))
            self.recording.SetDefaultPrim(
                UsdGeom.Xform.Define(self.recording, StagePath.WORLD).GetPrim()
            )
        unrecorded = {StagePath.PHYSICS, StagePath.ADHESIONS, StageGroupPath.HINGES}
        for prim in self.stage.GetPrimAtPath(StagePath.WORLD).GetChildren():
            path = prim.GetPath()
            if str(path) in unrecorded or self.recording.GetPrimAtPath(path):
                continue
            Sdf.CopySpec(
                self.stage.GetRootLayer(), path, self.recording.GetRootLayer(), path
            )

    def visibility(self, *, path: str) -> Usd.Attribute:
        """
        :param path: The path of a recorded body.
        :return: Whether the body shows, on the recording.
        """
        return UsdGeom.Imageable(
            self.recording.GetPrimAtPath(path)
        ).CreateVisibilityAttr()

    def write(self, *, path: Path, time: float) -> None:
        """
        Record the live stage as the run left it as the last frame, and write the
        recording to a file that Isaac Sim plays back on its timeline at the speed the
        run was simulated, without the physics schemas, which would let the bodies
        fall, and without the unseen colliders.

        :param path: The file; its extension, such as ``.usda`` or ``.usd``, chooses
            the format.
        :param time: The simulated time the run ended at, in seconds since it started.
        """
        self.record_frame(
            frame=max(math.ceil(time * self.frames_per_second), self.last_frame + 1)
        )
        layer = self.recording.GetRootLayer()
        layer.timeCodesPerSecond = self.frames_per_second
        layer.framesPerSecond = self.frames_per_second
        layer.startTimeCode = 0
        layer.endTimeCode = self.last_frame
        prims = list(self.recording.Traverse())
        unseen = [
            prim.GetPath()
            for prim in prims
            if UsdGeom.Imageable(prim).GetPurposeAttr().Get() == UsdGeom.Tokens.guide
        ]
        prefixes = tuple(PhysicsNamePrefix)
        for prim in prims:
            for schema in prim.GetAppliedSchemas():
                if schema.startswith(prefixes):
                    prim.RemoveAppliedSchema(schema)
            for name in prim.GetPropertyNames():
                if name.startswith(prefixes):
                    prim.RemoveProperty(name)
        for unseen_path in unseen:
            self.recording.RemovePrim(unseen_path)
        self.recording.Export(str(path))
