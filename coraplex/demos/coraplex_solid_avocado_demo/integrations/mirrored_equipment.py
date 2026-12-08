"""
What a fruit's scene holds besides the fruit's pieces, such as the cutting board, the
poles, the knife and the spoon, as bodies of a
:class:`semantic_digital_twin.world.World`, each where the simulation has it, so that a
viewer of the world sees the tools at work on the pieces.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import trimesh
from demos.studio import (
    StudioBox,
    StudioCapsule,
    StudioEllipsoid,
    StudioMesh,
    StudioScene,
    StudioShape,
)
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix3Dimensional,
)
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.world import Body, World
from semantic_digital_twin.world_description.connections import Connection6DoF
from semantic_digital_twin.world_description.geometry import (
    Box,
    Color,
    Mesh,
    Scale,
    Shape,
)
from semantic_digital_twin.world_description.shape_collection import ShapeCollection
from typing_extensions import TYPE_CHECKING

from integrations.exceptions import ShapeNotMirrored

if TYPE_CHECKING:
    from fruit.cutting import CuttableFruit

# %% the equipment


@dataclass(kw_only=True)
class MirroredEquipment:
    """
    Gives a world a body for each shape fixed in a fruit's scene and for each tool led
    by hand, its shapes coloured as their materials, and puts each tool's body where the
    simulation has the tool at each update.
    """

    scene: StudioScene
    """
    The scene, as its studio built it in the fruit's simulation.
    """

    sphere_subdivisions: int = 3
    """
    How often the icosahedron an ellipsoid is drawn from is subdivided.
    """

    capsule_sections: int = 24
    """
    How many sections a capsule is drawn with, around its axis and over each round end.
    """

    tool_connections: dict[str, Connection6DoF] = field(
        init=False, default_factory=dict
    )
    """
    The connection of each tool's body to the world's root, by the tool's name.
    """

    fixed_shape_bodies: list[Body] = field(init=False, default_factory=list)
    """
    The body of each shape fixed in the scene, in the order of the scene's shapes.
    """

    def update(self, *, world: World, root: Body, fruit: CuttableFruit) -> None:
        """
        Give the world the bodies of the scene's shapes and tools if it has none yet,
        and put each tool's body where the tool is. The world's state is changed without
        notice; the caller notifies.

        :param world: The world.
        :param root: Its root, the frame of the scene.
        :param fruit: The fruit, whose simulation leads the tools.
        """
        if not self.fixed_shape_bodies and not self.tool_connections:
            with world.modify_world():
                for index, shape in enumerate(self.scene.shapes):
                    connection = self.add_body(
                        world=world,
                        root=root,
                        name=shape.name or f"fixed_shape_{index}",
                        shapes=[shape],
                    )
                    self.place(
                        world=world,
                        connection=connection,
                        position=np.zeros(3),
                        quaternion=np.array([1.0, 0.0, 0.0, 0.0]),
                    )
                    self.fixed_shape_bodies.append(connection.child)
                for tool in self.scene.tools:
                    self.tool_connections[tool.name] = self.add_body(
                        world=world, root=root, name=tool.name, shapes=tool.shapes
                    )
                self.place_tools(world=world, fruit=fruit)
        self.place_tools(world=world, fruit=fruit)

    def place_tools(self, *, world: World, fruit: CuttableFruit) -> None:
        """
        Put each tool's body where the simulation has the tool, without notice of the
        change.

        :param world: The world.
        :param fruit: The fruit, whose simulation leads the tools.
        """
        for name, connection in self.tool_connections.items():
            pose = fruit.simulation.led_body_pose(body_name=name)
            self.place(
                world=world,
                connection=connection,
                position=pose.position,
                quaternion=pose.quaternion,
            )

    @staticmethod
    def place(
        *,
        world: World,
        connection: Connection6DoF,
        position: np.ndarray,
        quaternion: np.ndarray,
    ) -> None:
        """
        :param world: The world.
        :param connection: The connection of a mirrored body to the world's root.
        :param position: Where to put the body's frame, in the frame of the root.
        :param quaternion: How to turn the body, as w, x, y and z.
        """
        w, x, y, z = quaternion
        state = world.state
        for dof, value in zip(connection.passive_dofs, [*position, x, y, z, w]):
            state[dof.id].position = value

    def add_body(
        self, *, world: World, root: Body, name: str, shapes: list[StudioShape]
    ) -> Connection6DoF:
        """
        :param world: The world, being modified.
        :param root: Its root.
        :param name: The name of the new body.
        :param shapes: What the body looks like, in its frame.
        :return: The connection of the new body to the root.
        """
        body = Body(name=PrefixedName(name=name))
        body.visual = ShapeCollection(
            shapes=[self.shape_of(shape=shape, body=body) for shape in shapes],
            reference_frame=body,
        )
        world.add_kinematic_structure_entity(kinematic_structure_entity=body)
        connection = Connection6DoF.create_with_dofs(
            world=world, parent=root, child=body
        )
        world.add_connection(connection=connection)
        return connection

    def shape_of(self, *, shape: StudioShape, body: Body) -> Shape:
        """
        :param shape: A shape of the scene, in the frame of the body it belongs to.
        :param body: The body.
        :return: The shape in its material's colour: a box as such, any other shape as a
            mesh that carries the colour, as viewers draw a mesh file in its own colours.
        """
        rgba = shape.material.colour
        red, green, blue, opacity = rgba
        color = Color.from_red_green_blue(
            red=red, green=green, blue=blue, opacity=opacity
        )
        if isinstance(shape, StudioBox):
            x, y, z = shape.centre
            length, width, height = (2 * half for half in shape.half_size)
            return Box(
                origin=HomogeneousTransformationMatrix3Dimensional.from_xyz_rpy(
                    x=x, y=y, z=z, reference_frame=body
                ),
                scale=Scale(x=length, y=width, z=height),
                color=color,
            )
        surface = self.surface_of(shape=shape)
        surface.visual.face_colors = np.round(np.asarray(rgba) * 255).astype(np.uint8)
        mesh = Mesh.from_trimesh(
            mesh=surface,
            origin=HomogeneousTransformationMatrix3Dimensional(reference_frame=body),
        )
        mesh.color = color
        return mesh

    def surface_of(self, *, shape: StudioShape) -> trimesh.Trimesh:
        """
        :param shape: An ellipsoid, capsule or mesh of the scene.
        :return: Its surface, in the frame it is given in, apart from the shape's own.
        :raises ShapeNotMirrored: For a shape of another kind.
        """
        match shape:
            case StudioEllipsoid():
                surface = trimesh.creation.icosphere(
                    subdivisions=self.sphere_subdivisions
                )
                surface.apply_scale(shape.half_size)
                surface.apply_translation(shape.centre)
                return surface
            case StudioCapsule():
                along = shape.end - shape.start
                surface = trimesh.creation.capsule(
                    height=float(np.linalg.norm(along)),
                    radius=shape.radius,
                    count=[self.capsule_sections, self.capsule_sections],
                )
                pose = trimesh.geometry.align_vectors([0.0, 0.0, 1.0], along)
                pose[:3, 3] = (shape.start + shape.end) / 2
                surface.apply_transform(pose)
                return surface
            case StudioMesh():
                return shape.surface.copy()
        raise ShapeNotMirrored(shape_kind=type(shape).__name__)
