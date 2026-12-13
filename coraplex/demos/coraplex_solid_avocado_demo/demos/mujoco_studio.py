"""
The solid avocado demonstrations' scene built in MuJoCo: the avocado's model, attached
to the studio's sky, floor and lights, with the board, poles and tools added.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import mujoco
import numpy as np
from fruit.mujoco_simulation import MuJoCoFruitSimulation
from krrood.patterns.classproperty import classproperty
from krrood.patterns.path_enumeration import PathEnumeration

from demos.avocado_model import AvocadoMeshes
from demos.exceptions import StudioShapeNotBuilt
from demos.studio import (
    SceneName,
    SimulatorName,
    Studio,
    StudioBox,
    StudioCapsule,
    StudioEllipsoid,
    StudioMaterial,
    StudioMesh,
    StudioScene,
    StudioShape,
)

# %% files and names


class SceneFile(PathEnumeration):
    """
    The MuJoCo files the studio is built from, in this repository.
    """

    STUDIO = Path(__file__).resolve().parents[1] / "resources" / "studio.xml"
    """
    The sky, floor, lights and materials the scene is shown with.
    """


class StudioFileName(StrEnum):
    """
    The names :attr:`SceneFile.STUDIO` gives and is attached with.
    """

    SCENERY = "scenery"
    """
    The body of the studio that holds its floor and lights.
    """

    PREFIX = "studio_"
    """
    What the names of the studio's parts begin with in the scene.
    """


# %% the studio


@dataclass(kw_only=True)
class MuJoCoStudio(Studio):
    """
    Builds the scene as a MuJoCo specification and compiles it, with sleeping bodies
    enabled so that pieces at rest cost nothing to simulate.
    """

    site_group: int = 4
    """
    The group of the tools' sites, one MuJoCo's viewer hides unless asked to show it,
    as a site marks a point for the demonstrations alone.
    """

    unseen_shape_group: int = 3
    """
    The group of the geoms of shapes not shown, one MuJoCo's viewer hides unless asked
    to show it.
    """

    @classproperty
    def simulator_name(cls) -> SimulatorName:
        return SimulatorName.MUJOCO

    def build(self, *, scene: StudioScene) -> MuJoCoFruitSimulation:
        spec = AvocadoMeshes().spec()
        if scene.random_pit is not None:
            scene.random_pit.apply_to(
                spec=spec, body_name=SceneName.AVOCADO, seed=scene.pit_seed
            )
        spec.option.enableflags |= mujoco.mjtEnableBit.mjENBL_SLEEP
        studio = mujoco.MjSpec.from_file(str(SceneFile.STUDIO))
        spec.worldbody.add_frame(pos=[0.0, 0.0, scene.floor_height]).attach_body(
            studio.body(StudioFileName.SCENERY), StudioFileName.PREFIX, ""
        )
        for material in StudioMaterial:
            spec.material(material).rgba = material.colour
        for shape in scene.shapes:
            self.add_shape(spec=spec, body=spec.worldbody, shape=shape)
        avocado = spec.body(SceneName.AVOCADO)
        avocado.pos = scene.avocado_pose.position
        avocado.quat = scene.avocado_pose.quaternion
        fruit_touching_geoms = {}
        for tool in scene.tools:
            body = spec.worldbody.add_body(
                name=tool.name,
                mocap=True,
                pos=list(tool.position),
                quat=list(tool.quaternion),
            )
            for site_name in tool.site_names:
                body.add_site(name=site_name, group=self.site_group)
            for shape in tool.shapes:
                geom = self.add_shape(spec=spec, body=body, shape=shape)
                if shape.touches_fruit and not shape.collides:
                    geom.name = geom.name or f"{tool.name}_{len(body.geoms)}"
                    fruit_touching_geoms.setdefault(tool.name, []).append(geom.name)
        model = spec.compile()
        simulation = MuJoCoFruitSimulation(
            spec=spec,
            model=model,
            data=mujoco.MjData(model),
            fruit_touching_geoms=fruit_touching_geoms,
        )
        simulation.let_bodies_pass(passing={})
        return simulation

    def add_shape(
        self, *, spec: mujoco.MjSpec, body: mujoco.MjsBody, shape: StudioShape
    ) -> mujoco.MjsGeom:
        """
        :param spec: The specification the body belongs to, which a mesh is added to.
        :param body: The body to give a geom.
        :param shape: The shape of the geom, in the body's frame.
        :return: The geom.
        :raises StudioShapeNotBuilt: For a kind of shape MuJoCo has no geom for here.
        """
        options = {"material": shape.material}
        if shape.name is not None:
            options["name"] = shape.name
        if not shape.collides:
            options.update(contype=0, conaffinity=0)
        if not shape.shown:
            options["group"] = self.unseen_shape_group
        if shape.friction is not None:
            options["friction"] = list(shape.friction)
        match shape:
            case StudioBox():
                return body.add_geom(
                    type=mujoco.mjtGeom.mjGEOM_BOX,
                    size=list(shape.half_size),
                    pos=list(shape.centre),
                    **options,
                )
            case StudioEllipsoid():
                return body.add_geom(
                    type=mujoco.mjtGeom.mjGEOM_ELLIPSOID,
                    size=list(shape.half_size),
                    pos=list(shape.centre),
                    **options,
                )
            case StudioCapsule():
                return body.add_geom(
                    type=mujoco.mjtGeom.mjGEOM_CAPSULE,
                    fromto=[*shape.start, *shape.end],
                    size=[shape.radius, 0, 0],
                    **options,
                )
            case StudioMesh():
                mesh = spec.add_mesh(
                    name=f"studio_mesh_{len(spec.meshes)}",
                    uservert=np.asarray(shape.surface.vertices, dtype=float).ravel(),
                    userface=np.asarray(shape.surface.faces, dtype=int).ravel(),
                    inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL,
                )
                return body.add_geom(
                    type=mujoco.mjtGeom.mjGEOM_MESH, meshname=mesh.name, **options
                )
            case _:
                raise StudioShapeNotBuilt(
                    shape_kind=type(shape).__name__,
                    studio_kind=type(self).__name__,
                )
