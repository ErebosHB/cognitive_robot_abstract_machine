"""
What a fruit's MuJoCo scene holds besides the fruit's pieces, such as the cutting board,
the knife, the spoon and the poles, as bodies of a
:class:`semantic_digital_twin.world.World`, each where the simulation has it, so that a
viewer of the world sees the tools at work on the pieces.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import mujoco
import numpy as np
import trimesh
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix
from scipy.spatial.transform import Rotation
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.world import Body, World
from semantic_digital_twin.world_description.connections import Connection6DoF
from semantic_digital_twin.world_description.geometry import (
    Box,
    Color,
    Cylinder,
    Mesh,
    Scale,
    Shape,
    Sphere,
)
from semantic_digital_twin.world_description.shape_collection import ShapeCollection
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from fruit.cutting import CuttableFruit

# %% the equipment


@dataclass(kw_only=True)
class MirroredEquipment:
    """
    Gives a world a body of its own for each visible geom of a fruit's scene outside the
    fruit's pieces, so each keeps its colour, moved where its geom is at each update.

    Planes are left out, as viewers bring their own floors.
    """

    hidden_group: int = 3
    """
    The lowest geom group a MuJoCo viewer hides by default.
    """

    sphere_subdivisions: int = 3
    """
    How often the icosahedron an ellipsoid is drawn from is subdivided.
    """

    connections: dict[str, Connection6DoF] = field(init=False, default_factory=dict)
    """
    The connection of each mirrored geom's body to the world's root, by the body's name.
    """

    def update(self, *, world: World, root: Body, fruit: CuttableFruit) -> None:
        """
        Give the world a body for each visible geom of the fruit's scene that is not of
        the fruit and has none yet, and put each such body where its geom is. The
        world's state is changed without notice; the caller notifies.

        :param world: The world.
        :param root: Its root, the frame of the scene.
        :param fruit: The fruit, whose scene holds the geoms, simulated in MuJoCo.
        """
        model, data = fruit.simulation.model, fruit.simulation.data
        geoms = {
            self.body_name(model=model, geom_id=geom_id): geom_id
            for geom_id in range(model.ngeom)
            if self.is_mirrored(model=model, geom_id=geom_id, fruit=fruit)
        }
        new = [name for name in geoms if name not in self.connections]
        if new:
            with world.modify_world():
                for name in new:
                    self.connections[name] = self.add_geom(
                        world=world,
                        root=root,
                        name=name,
                        model=model,
                        geom_id=geoms[name],
                    )
                self.place(world=world, geoms=geoms, data=data)
        self.place(world=world, geoms=geoms, data=data)

    def place(
        self, *, world: World, geoms: dict[str, int], data: mujoco.MjData
    ) -> None:
        """
        Put each mirrored geom's body where its geom is, without notice of the change;
        inside a change of the world's model, so a new body is never seen elsewhere.

        :param world: The world.
        :param geoms: The geom of each mirrored body, by the body's name.
        :param data: The state of the fruit's scene.
        """
        state = world.state
        for name, geom_id in geoms.items():
            position = data.geom_xpos[geom_id]
            x, y, z, w = Rotation.from_matrix(
                data.geom_xmat[geom_id].reshape(3, 3)
            ).as_quat()
            for dof, value in zip(
                self.connections[name].passive_dofs, [*position, x, y, z, w]
            ):
                state[dof.id].position = value

    def is_mirrored(
        self, *, model: mujoco.MjModel, geom_id: int, fruit: CuttableFruit
    ) -> bool:
        """
        :param model: The fruit's scene.
        :param geom_id: A geom of it.
        :param fruit: The fruit.
        :return: Whether the geom is visible, not a plane and not of the fruit.
        """
        body_name = mujoco.mj_id2name(
            model, mujoco.mjtObj.mjOBJ_BODY, model.geom_bodyid[geom_id]
        )
        return (
            model.geom_type[geom_id] != mujoco.mjtGeom.mjGEOM_PLANE
            and model.geom_group[geom_id] < self.hidden_group
            and self.rgba(model=model, geom_id=geom_id)[3] > 0.0
            and not (body_name or "").startswith(fruit.body_name)
        )

    @staticmethod
    def body_name(*, model: mujoco.MjModel, geom_id: int) -> str:
        """
        :param model: A scene.
        :param geom_id: A geom of it.
        :return: The name of the geom's body in the world: the geom's own name, else its
            body's name and its number among the body's geoms.
        """
        name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, geom_id)
        if name:
            return name
        body_id = model.geom_bodyid[geom_id]
        body_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, body_id)
        return f"{body_name or 'world'}_geom_{geom_id - model.body_geomadr[body_id]}"

    @staticmethod
    def rgba(*, model: mujoco.MjModel, geom_id: int) -> np.ndarray:
        """
        :param model: A scene.
        :param geom_id: A geom of it.
        :return: The geom's colour: its material's if it has one, else its own.
        """
        material_id = model.geom_matid[geom_id]
        if material_id >= 0:
            return model.mat_rgba[material_id]
        return model.geom_rgba[geom_id]

    def add_geom(
        self,
        *,
        world: World,
        root: Body,
        name: str,
        model: mujoco.MjModel,
        geom_id: int,
    ) -> Connection6DoF:
        """
        :param world: The world, being modified.
        :param root: Its root.
        :param name: The name of the geom's body.
        :param model: The scene.
        :param geom_id: The geom.
        :return: The connection of the geom's new body to the root.
        """
        body = Body(name=PrefixedName(name))
        shape = self.shape_of(model=model, geom_id=geom_id, body=body)
        body.visual = ShapeCollection([shape], reference_frame=body)
        world.add_kinematic_structure_entity(body)
        connection = Connection6DoF.create_with_dofs(
            world=world, parent=root, child=body
        )
        world.add_connection(connection)
        return connection

    def shape_of(self, *, model: mujoco.MjModel, geom_id: int, body: Body) -> Shape:
        """
        :param model: The scene.
        :param geom_id: A geom of it, not a plane.
        :param body: The body the shape goes to, at the geom's frame.
        :return: The geom's shape and colour: a box, sphere or cylinder as such, any
            other geom as a mesh that carries its colour, as viewers draw a mesh file in
            its own colours.
        """
        origin = HomogeneousTransformationMatrix(reference_frame=body)
        rgba = self.rgba(model=model, geom_id=geom_id)
        color = Color.from_rgba(*(float(channel) for channel in rgba))
        size = model.geom_size[geom_id]
        match model.geom_type[geom_id]:
            case mujoco.mjtGeom.mjGEOM_BOX:
                return Box(
                    origin=origin,
                    scale=Scale(*(float(2 * half) for half in size)),
                    color=color,
                )
            case mujoco.mjtGeom.mjGEOM_SPHERE:
                return Sphere(origin=origin, radius=float(size[0]), color=color)
            case mujoco.mjtGeom.mjGEOM_CYLINDER:
                return Cylinder(
                    origin=origin,
                    width=float(2 * size[0]),
                    height=float(2 * size[1]),
                    color=color,
                )
        surface = self.surface_of(model=model, geom_id=geom_id)
        surface.visual.face_colors = np.round(np.asarray(rgba) * 255).astype(np.uint8)
        shape = Mesh.from_trimesh(surface, origin=origin)
        shape.color = color
        return shape

    def surface_of(self, *, model: mujoco.MjModel, geom_id: int) -> trimesh.Trimesh:
        """
        :param model: The scene.
        :param geom_id: A capsule, ellipsoid or mesh geom of it.
        :return: The geom's surface in its own frame.
        :raises NotImplementedError: For a geom of another type.
        """
        size = model.geom_size[geom_id]
        match model.geom_type[geom_id]:
            case mujoco.mjtGeom.mjGEOM_CAPSULE:
                return trimesh.creation.capsule(
                    height=2 * size[1], radius=size[0], count=[24, 24]
                )
            case mujoco.mjtGeom.mjGEOM_ELLIPSOID:
                surface = trimesh.creation.icosphere(
                    subdivisions=self.sphere_subdivisions
                )
                surface.apply_scale(size)
                return surface
            case mujoco.mjtGeom.mjGEOM_MESH:
                mesh_id = model.geom_dataid[geom_id]
                first_vertex = model.mesh_vertadr[mesh_id]
                first_face = model.mesh_faceadr[mesh_id]
                return trimesh.Trimesh(
                    vertices=model.mesh_vert[
                        first_vertex : first_vertex + model.mesh_vertnum[mesh_id]
                    ],
                    faces=model.mesh_face[
                        first_face : first_face + model.mesh_facenum[mesh_id]
                    ],
                    process=False,
                )
        raise NotImplementedError(
            f"Geoms of type {mujoco.mjtGeom(model.geom_type[geom_id]).name} are not "
            f"mirrored."
        )
