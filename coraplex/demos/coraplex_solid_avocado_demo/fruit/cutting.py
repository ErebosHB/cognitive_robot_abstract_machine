"""
Cutting a fruit made of solid parts - skin, flesh and pit - exactly where a knife goes
through it. Each piece cut off is a body of its own; a piece something holds is fixed in
place, a spoon's bowl scoops out what it held on its way, and a piece can be cut into
segments joined by hinges.
"""

from __future__ import annotations

import multiprocessing
import tempfile
from concurrent.futures import Future, ProcessPoolExecutor
import dataclasses
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import avocado_physics
import manifold3d
import numpy as np
import trimesh
from scipy.spatial.transform import Rotation
from typing_extensions import TYPE_CHECKING

from fruit.adhesion import Adhesion
from fruit.appearance import AvocadoAppearance, FruitLook, PartSurface
from fruit.exceptions import FruitPartNotFound, FruitPartNotSolid, PiecesNotHinged
from fruit.fruit_material import FruitMaterial
from fruit.simulation import PaintedPart, PieceBody
from fruit.texture import DrawnQuantity, FruitTexture

if TYPE_CHECKING:
    from fruit.simulation import FruitSimulation

# %% planes and knives


@dataclass(kw_only=True)
class CuttingPlane:
    """
    The plane a knife cuts along.
    """

    point: np.ndarray
    """
    A point of the plane, in metres.
    """

    normal: np.ndarray
    """
    The plane's normal.
    """

    def __post_init__(self) -> None:
        """
        Make :attr:`normal` a unit vector.
        """
        self.point = np.asarray(self.point, dtype=float)
        self.normal = np.asarray(self.normal, dtype=float)
        self.normal = self.normal / np.linalg.norm(self.normal)

    def lies_near(self, *, other: CuttingPlane, tolerance: float) -> bool:
        """
        :param other: Another plane in the same frame.
        :param tolerance: How far, in metres and in radians, it may lie from this one.
        :return: Whether it is turned and shifted from this one by no more than that.
        """
        tilt = float(np.linalg.norm(other.normal - self.normal))
        shift = abs(float((other.point - self.point) @ self.normal))
        return tilt <= tolerance and shift <= tolerance

    def seen_from(self, *, pose: BodyPose) -> CuttingPlane:
        """
        :param pose: The pose of a body in the frame this plane is given in.
        :return: This plane in the body's frame.
        """
        rotation = pose.rotation()
        return CuttingPlane(
            point=rotation.T @ (self.point - pose.position),
            normal=rotation.T @ self.normal,
        )


@dataclass(kw_only=True)
class BodyPose:
    """
    Where a free body is and how it moves.
    """

    position: np.ndarray
    """
    The position of the body's frame in the world, in metres.
    """

    quaternion: np.ndarray
    """
    The orientation of the body's frame in the world, scalar first.
    """

    velocity: np.ndarray
    """
    The velocity of the body's free joint: linear in world axes, then angular in the
    body's axes.
    """

    @classmethod
    def from_transformation(cls, *, transformation: np.ndarray) -> BodyPose:
        """
        :param transformation: The 4x4 homogeneous transformation from the body's frame
            into the world.
        :return: The body at rest there.
        """
        return cls.from_transformations(transformations=transformation[None])[0]

    @classmethod
    def from_transformations(cls, *, transformations: np.ndarray) -> list[BodyPose]:
        """
        :param transformations: The 4x4 homogeneous transformations from the frames of
            bodies into the world, stacked along the first axis.
        :return: The bodies at rest there, in the same order.
        """
        quaternions = Rotation.from_matrix(transformations[:, :3, :3]).as_quat(
            scalar_first=True
        )
        return [
            cls(
                position=transformation[:3, 3].copy(),
                quaternion=quaternion,
                velocity=np.zeros(6),
            )
            for transformation, quaternion in zip(transformations, quaternions)
        ]

    def rotation(self) -> np.ndarray:
        """
        :return: The rotation matrix of :attr:`quaternion`.
        """
        w, x, y, z = self.quaternion
        return np.array(
            [
                [
                    w * w + x * x - y * y - z * z,
                    2 * (x * y - w * z),
                    2 * (x * z + w * y),
                ],
                [
                    2 * (x * y + w * z),
                    w * w - x * x + y * y - z * z,
                    2 * (y * z - w * x),
                ],
                [
                    2 * (x * z - w * y),
                    2 * (y * z + w * x),
                    w * w - x * x - y * y + z * z,
                ],
            ]
        )

    def to_world(self, *, points: np.ndarray) -> np.ndarray:
        """
        :param points: Points in the body's frame, one row each.
        :return: The points in the world.
        """
        return points @ self.rotation().T + self.position

    def placement(self) -> np.ndarray:
        """
        :return: The 3x4 matrix that moves solids from the body's frame into the
            world.
        """
        return np.column_stack([self.rotation(), self.position])

    def transformation(self) -> np.ndarray:
        """
        :return: The 4x4 homogeneous transformation from the body's frame into the
            world.
        """
        return np.vstack([self.placement(), [0.0, 0.0, 0.0, 1.0]])

    def removal(self) -> np.ndarray:
        """
        :return: The 3x4 matrix that moves solids from the world into the body's
            frame.
        """
        rotation = self.rotation()
        return np.column_stack([rotation.T, -rotation.T @ self.position])

    def placement_in(self, *, frame: BodyPose) -> np.ndarray:
        """
        :param frame: The pose of another body.
        :return: The 3x4 matrix that moves solids from this body's frame into the
            other body's frame.
        """
        to_frame = frame.removal()
        return np.column_stack(
            [
                to_frame[:, :3] @ self.rotation(),
                to_frame[:, :3] @ self.position + to_frame[:, 3],
            ]
        )


@dataclass(kw_only=True)
class KnifeBlade:
    """
    The blade of a knife in a simulation, placed by a site in the middle of its cutting
    edge: the site's x axis runs along the edge, its y axis from the edge into the
    blade, and its z axis across the blade.
    """

    site_name: str
    """
    The name of the site on the cutting edge.
    """

    edge_length: float
    """
    The length of the cutting edge in metres.
    """

    def plane(self, *, simulation: FruitSimulation) -> CuttingPlane:
        """
        :param simulation: The simulation holding the knife.
        :return: The plane the blade lies in, in the world.
        """
        frame = simulation.site_frame(site_name=self.site_name)
        return CuttingPlane(point=frame.position, normal=frame.axes[:, 2])

    def offsets_of(
        self, *, simulation: FruitSimulation, points: np.ndarray
    ) -> np.ndarray:
        """
        :param simulation: The simulation holding the knife.
        :param points: Points in the world, one row each.
        :return: Each point's offset from the middle of the cutting edge, along the
            edge, into the blade and across it, in metres.
        """
        frame = simulation.site_frame(site_name=self.site_name)
        return (points - frame.position) @ frame.axes

    def passed(self, *, simulation: FruitSimulation, points: np.ndarray) -> np.ndarray:
        """
        :param simulation: The simulation holding the knife.
        :param points: Points of the blade's plane in the world, one row each.
        :return: For each point, whether the cutting edge has gone past it: it lies
            behind the edge, between the edge's ends.
        """
        offsets = self.offsets_of(simulation=simulation, points=points)
        return (offsets[:, 1] >= 0) & (np.abs(offsets[:, 0]) <= self.edge_length / 2)

    def room_ahead(self, *, simulation: FruitSimulation, points: np.ndarray) -> float:
        """
        :param simulation: The simulation holding the knife.
        :param points: Points of the blade's plane in the world, one row each.
        :return: How far in metres the cutting edge can still move forward before it
            reaches one of the points; infinity if none lies ahead of it.
        """
        offsets = self.offsets_of(simulation=simulation, points=points)
        ahead = (offsets[:, 1] < 0) & (np.abs(offsets[:, 0]) <= self.edge_length / 2)
        if not ahead.any():
            return float("inf")
        return float(-offsets[ahead, 1].max())


# %% sections and incisions


@dataclass(kw_only=True)
class SpoonBowl:
    """
    The bowl of a spoon on a body of a simulation: an ellipsoid round the body's frame,
    its back facing the frame's z axis and its hollow the other way.
    """

    body_name: str
    """
    The name of the body.
    """

    half_size: tuple[float, float, float]
    """
    Half the bowl's length, width and thickness along the body's axes, in metres.
    """

    reach: float = 0.02
    """
    Distance beyond its back up to which the bowl holds what it scoops, in metres.
    """

    def solid(self) -> manifold3d.Manifold:
        """
        :return: The bowl, in its body's frame.
        """
        return manifold3d.Manifold.sphere(1.0, 32).scale(list(self.half_size))

    def holding_space(self) -> manifold3d.Manifold:
        """
        :return: The bowl and what lies on its hollow side as far as :attr:`reach`,
            in its body's frame.
        """
        bowl = self.solid()
        return manifold3d.Manifold.batch_hull(
            [bowl, bowl.translate([0.0, 0.0, -self.reach])]
        )


@dataclass(kw_only=True)
class Sweep:
    """
    The space a spoon's bowl has held on its way through a piece since it went in.
    """

    space: manifold3d.Manifold
    """
    That space, in the frame of the piece's body.
    """

    last_space: manifold3d.Manifold
    """
    The space the bowl held where it was last added to :attr:`space`, in the frame
    of the piece's body.
    """

    last_centre: np.ndarray
    """
    Where the middle of the bowl was then, in the frame of the piece's body, in
    metres.
    """

    filled: bool = False
    """
    Whether the bowl has been full of the material it scoops.
    """


@dataclass(kw_only=True)
class PlaneSection:
    """
    The area a plane cuts out of solids, as the closed loops of its outline.
    """

    plane: CuttingPlane
    """
    The plane, in the frame of the solids.
    """

    in_plane_axes: np.ndarray
    """
    Two orthonormal directions in the plane, one row each, that the loops' coordinates
    are measured along from :attr:`CuttingPlane.point`.
    """

    loops: list[np.ndarray]
    """
    The loops of the outline, one point per row in metres along :attr:`in_plane_axes`.
    """

    @classmethod
    def through(
        cls, *, solids: list[manifold3d.Manifold], plane: CuttingPlane
    ) -> PlaneSection:
        """
        :param solids: Solids in one frame.
        :param plane: A plane in that frame.
        :return: The area the plane cuts out of the solids together.
        """
        helper = np.eye(3)[int(np.argmin(np.abs(plane.normal)))]
        first_axis = np.cross(plane.normal, helper)
        first_axis /= np.linalg.norm(first_axis)
        axes = np.array([first_axis, np.cross(plane.normal, first_axis), plane.normal])
        onto_plane = np.column_stack([axes, -axes @ plane.point])
        joined = manifold3d.Manifold.batch_boolean(solids, manifold3d.OpType.Add)
        loops = joined.transform(onto_plane).slice(0.0).to_polygons()
        return cls(
            plane=plane,
            in_plane_axes=axes[:2],
            loops=[np.asarray(loop, dtype=float) for loop in loops],
        )

    def to_solid_frame(self, *, coordinates: np.ndarray) -> np.ndarray:
        """
        :param coordinates: Points of the plane in metres along :attr:`in_plane_axes`,
            one row each.
        :return: The points in the frame of the solids.
        """
        return self.plane.point + coordinates @ self.in_plane_axes

    def heights_at(
        self, *, along: np.ndarray, up: np.ndarray, distances: np.ndarray
    ) -> np.ndarray:
        """
        :param along: A unit direction of :attr:`plane`, in the frame of the solids.
        :param up: A unit direction of :attr:`plane` across *along*, in the frame of the
            solids.
        :param distances: Distances along *along* from the plane's point, in metres.
        :return: For each distance, how far along *up* from the plane's point the
            outline reaches there at most; minus infinity where it does not reach.
        """
        starts = np.vstack(
            [np.empty((0, 3))]
            + [self.to_solid_frame(coordinates=loop) for loop in self.loops]
        )
        ends = np.vstack(
            [np.empty((0, 3))]
            + [
                self.to_solid_frame(coordinates=np.roll(loop, -1, axis=0))
                for loop in self.loops
            ]
        )
        start_along = (starts - self.plane.point) @ along
        run = (ends - starts) @ along
        share = (np.asarray(distances)[:, None] - start_along) / np.where(
            run == 0.0, 1.0, run
        )
        return np.where(
            (run != 0.0) & (share >= 0.0) & (share <= 1.0),
            (starts - self.plane.point) @ up + share * ((ends - starts) @ up),
            -np.inf,
        ).max(axis=1, initial=-np.inf)

    def outline_points(self) -> np.ndarray:
        """
        :return: The corners of the outline's loops in the frame of the solids, one row
            each.
        """
        return self.to_solid_frame(
            coordinates=np.vstack([np.empty((0, 2)), *self.loops])
        )

    def contains(self, *, coordinates: np.ndarray) -> np.ndarray:
        """
        :param coordinates: Points of the plane in metres along :attr:`in_plane_axes`,
            one row each.
        :return: For each point, whether it lies inside the area.
        """
        inside = np.zeros(len(coordinates), dtype=bool)
        across, up = coordinates[:, :1], coordinates[:, 1:]
        for loop in self.loops:
            start, end = loop, np.roll(loop, -1, axis=0)
            rise = end[:, 1] - start[:, 1]
            spans = (start[:, 1] > up) != (end[:, 1] > up)
            crossing = start[:, 0] + (up - start[:, 1]) * (end[:, 0] - start[:, 0]) / (
                np.where(rise == 0, 1.0, rise)
            )
            inside ^= np.count_nonzero(spans & (across < crossing), axis=1) % 2 == 1
        return inside

    def samples(self, *, spacing: float) -> np.ndarray:
        """
        :param spacing: The distance in metres between neighbouring points of the grid.
        :return: The corners of the outline and the points of a square grid inside the
            area, in the frame of the solids, one row each.
        """
        corners = np.vstack([np.empty((0, 2)), *self.loops])
        if not len(corners):
            return np.empty((0, 3))
        lowest, highest = corners.min(axis=0), corners.max(axis=0)
        grid = np.stack(
            np.meshgrid(
                np.arange(lowest[0], highest[0], spacing),
                np.arange(lowest[1], highest[1], spacing),
            ),
            axis=-1,
        ).reshape(-1, 2)
        return self.to_solid_frame(
            coordinates=np.vstack([corners, grid[self.contains(coordinates=grid)]])
        )


@dataclass(kw_only=True)
class SkinFloor:
    """
    The inside of the skin of pieces lying cut face up, along a level direction in an
    upright plane: the highest skin under each point.
    """

    pieces: list[FruitPiece]
    """
    The pieces.
    """

    spacing: float = 0.0005
    """
    The distance in metres between neighbouring points of the floor along the
    direction.
    """

    def points(
        self, *, fruit: CuttableFruit, plane: CuttingPlane, along: np.ndarray
    ) -> np.ndarray:
        """
        :param fruit: The fruit the pieces belong to.
        :param plane: An upright plane in the world.
        :param along: A level direction in the plane.
        :return: The highest points of the pieces' skin in the plane,
            :attr:`spacing` apart along the direction, in the world, one row each; none
            if the plane misses the skin.
        """
        sections = []
        for piece in self.pieces:
            pose = fruit.pose_of(piece=piece)
            section = piece.section(
                plane=plane.seen_from(pose=pose), materials={FruitMaterial.SKIN}
            )
            if section is not None:
                sections.append((pose, section))
        if not sections:
            return np.empty((0, 3))
        reach = np.concatenate(
            [
                (pose.to_world(points=section.outline_points()) - plane.point) @ along
                for pose, section in sections
            ]
        )
        distances = np.arange(reach.min(), reach.max(), self.spacing)
        heights = np.max(
            [
                section.heights_at(
                    along=pose.rotation().T @ along,
                    up=pose.rotation().T @ np.array([0.0, 0.0, 1.0]),
                    distances=distances,
                )
                for pose, section in sections
            ],
            axis=0,
        )
        crossed = np.isfinite(heights)
        points = plane.point + distances[crossed, None] * along
        points[:, 2] += heights[crossed]
        return points


@dataclass(kw_only=True)
class Incision:
    """
    A cut a blade has begun in one piece along one plane: which points of the piece's
    section the cutting edge has gone past so far.
    """

    plane: CuttingPlane
    """
    The plane of the cut, in the frame of the piece's body.
    """

    materials: frozenset[FruitMaterial]
    """
    The materials the cut goes through.
    """

    samples: np.ndarray
    """
    Points of the area of the piece the cut has to go through, in the frame of the
    piece's body, one row each.
    """

    passed: np.ndarray = field(init=False)
    """
    For each of :attr:`samples`, whether the cutting edge has gone past it.
    """

    def __post_init__(self) -> None:
        """
        Start with no point passed.
        """
        self.passed = np.zeros(len(self.samples), dtype=bool)

    def follows(self, *, plane: CuttingPlane, tolerance: float) -> bool:
        """
        :param plane: A plane in the frame of the piece's body.
        :param tolerance: How far, in metres and in radians, the plane may lie from the
            plane of this cut.
        :return: Whether a blade in that plane carries on with this cut.
        """
        return self.plane.lies_near(other=plane, tolerance=tolerance)


# %% parts and pieces


@dataclass(kw_only=True)
class MassDistribution:
    """
    The mass of a rigid body and how it is spread.
    """

    mass: float
    """
    The mass in kilograms.
    """

    centre: np.ndarray
    """
    The centre of mass in the body's frame, in metres.
    """

    inertia: np.ndarray
    """
    The inertia matrix about :attr:`centre`, in the body's axes.
    """


@dataclass(kw_only=True)
class ContactPatch:
    """
    Where two shapes press together: one patch, however many contacts the simulation
    reports in it.
    """

    body_names: frozenset[str]
    """
    The names of the bodies of the two shapes.
    """

    force: float = 0.0
    """
    The normal force the geoms press together with over the patch, in newtons.
    """

    weighted_position: np.ndarray = field(default_factory=lambda: np.zeros(3))
    """
    The sum of the position of each contact in the patch, in the world, in metres,
    times its normal force.
    """

    def add_contact(self, *, force: float, position: np.ndarray) -> None:
        """
        :param force: The normal force of a contact in the patch, in newtons.
        :param position: Where the contact is, in the world, in metres.
        """
        self.force += force
        self.weighted_position += force * position

    @property
    def centre(self) -> np.ndarray:
        """
        :return: Where the patch presses, in the world, in metres: the position of its
            contacts, weighted by their normal forces.
        """
        return self.weighted_position / self.force


@dataclass(kw_only=True)
class Bruise:
    """
    A place where a press has bruised a fruit's flesh.
    """

    point: np.ndarray
    """
    Where, in the frame of the fruit, in metres.
    """

    pressure: float
    """
    The contact pressure of the press, in pascals.
    """

    reach: float = 0.004
    """
    Depth into the fruit the bruise reaches from :attr:`point`, in metres.
    """

    def region(self) -> manifold3d.Manifold:
        """
        :return: The ball the bruise reaches through, in the frame of the fruit.
        """
        return manifold3d.Manifold.sphere(self.reach, 12).translate(self.point.tolist())

    def affects(self, *, part: FruitPart) -> bool:
        """
        :param part: A part of a piece of the fruit.
        :return: Whether the bruise reaches into the part.
        """
        return (part.solid ^ self.region()).volume() > 0.0


@dataclass(kw_only=True)
class FruitPart:
    """
    The part of one piece of fruit that is of one material.
    """

    material: FruitMaterial
    """
    What the part is made of.
    """

    solid: manifold3d.Manifold
    """
    The part's shape, in the frame of its piece's body.
    """

    geom_class: str
    """
    The MuJoCo default class giving the part's geom its looks, density and contacts.
    """

    density: float
    """
    The material's density in kilograms per cubic metre.
    """

    collides_as_is: bool
    """
    Whether the part's geom collides itself, not through its piece's convex shapes.
    """

    @staticmethod
    def solid_of(*, mesh: trimesh.Trimesh) -> manifold3d.Manifold:
        """
        :param mesh: A closed triangle mesh.
        :return: The solid it encloses.
        :raises FruitPartNotSolid: If the mesh does not enclose a volume.
        """
        solid = manifold3d.Manifold(
            manifold3d.Mesh(
                np.asarray(mesh.vertices, dtype=np.float32),
                np.asarray(mesh.faces, dtype=np.uint32),
            )
        )
        if solid.status() != manifold3d.Error.NoError or solid.is_empty():
            raise FruitPartNotSolid(
                vertex_count=len(mesh.vertices), face_count=len(mesh.faces)
            )
        return solid

    @staticmethod
    def triangle_mesh_of(*, solid: manifold3d.Manifold) -> trimesh.Trimesh:
        """
        :param solid: A solid.
        :return: Its surface.
        """
        mesh = solid.to_mesh()
        return trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)

    @staticmethod
    def touching_regions(
        *, parts: list[FruitPart], negligible_volume: float
    ) -> list[manifold3d.Manifold]:
        """
        :param parts: Parts in one frame.
        :param negligible_volume: The volume in cubic metres below which a region is a
            numerical leftover between parts that share a surface.
        :return: The separate solids the parts form together, parts that touch joined.
        """
        joined = manifold3d.Manifold.batch_boolean(
            [part.solid for part in parts], manifold3d.OpType.Add
        )
        return [
            region
            for region in joined.decompose()
            if region.volume() > negligible_volume
        ]

    def __getstate__(self) -> tuple[SolidMesh, dict[str, object]]:
        """
        :return: The solid as its mesh, which can be sent to another process, and the
            other fields.
        """
        return SolidMesh.from_solid(solid=self.solid), {
            name: value
            for name, value in self.__dict__.items()
            if value is not self.solid
        }

    def __setstate__(self, state: tuple[SolidMesh, dict[str, object]]) -> None:
        """
        :param state: What :meth:`__getstate__` returned, the solid rebuilt from its mesh.
        """
        solid, others = state
        self.__dict__.update(others)
        self.solid = solid.to_solid()

    def within(self, *, region: manifold3d.Manifold) -> FruitPart:
        """
        :param region: A solid in the frame of the part's piece.
        :return: What of this part lies in the region.
        """
        return FruitPart(
            material=self.material,
            solid=self.solid ^ region,
            geom_class=self.geom_class,
            density=self.density,
            collides_as_is=self.collides_as_is,
        )

    def moved_whole(self) -> FruitPart:
        """
        :return: A copy of this part for another piece.
        """
        return self.within(region=self.solid)

    def mass_distribution(self) -> MassDistribution:
        """
        :return: The part's mass and how it is spread, in the frame of its piece.
        """
        mesh = self.triangle_mesh_of(solid=self.solid)
        mesh.density = self.density
        return MassDistribution(
            mass=mesh.mass, centre=mesh.center_mass, inertia=mesh.moment_inertia
        )


@dataclass(eq=False, kw_only=True)
class FruitPiece:
    """
    One rigid piece of a fruit: a free body holding one part of each material it has.

    Two pieces are equal only if they are the same piece.
    """

    body_name: str
    """
    The name of the piece's body.
    """

    parts: list[FruitPart]
    """
    The parts the piece is made of.
    """

    negligible_volume: float = 1e-9
    """
    The volume in cubic metres below which a solid is a numerical leftover.
    """

    surface_tolerance: float = 1e-5
    """
    Distance within which a plane touches the piece instead of crossing it, in metres.
    """

    outline: trimesh.Trimesh = field(init=False)
    """
    The surface of the whole piece, in the frame of its body.
    """

    distribution: MassDistribution | None = field(init=False, default=None)
    """
    The piece's mass and how it is spread, once :meth:`mass_distribution` has worked it
    out.
    """

    def __post_init__(self) -> None:
        """
        Set :attr:`outline` from :attr:`parts`.
        """
        self.outline = FruitPart.triangle_mesh_of(
            solid=manifold3d.Manifold.compose(
                FruitPart.touching_regions(
                    parts=self.parts, negligible_volume=self.negligible_volume
                )
            )
        )

    def materials(self) -> set[FruitMaterial]:
        """
        :return: The materials the piece has a part of.
        """
        return {part.material for part in self.parts}

    def part_of(self, *, material: FruitMaterial) -> FruitPart:
        """
        :param material: A material.
        :return: The piece's part of that material.
        :raises FruitPartNotFound: If the piece has none.
        """
        for part in self.parts:
            if part.material == material:
                return part
        raise FruitPartNotFound(part_name=f"{self.body_name}_{material}")

    def parts_of(self, *, materials: frozenset[FruitMaterial]) -> list[FruitPart]:
        """
        :param materials: Materials.
        :return: The piece's parts of those materials.
        """
        return [part for part in self.parts if part.material in materials]

    def volume(self) -> float:
        """
        :return: The volume of the piece's parts in cubic metres.
        """
        return sum(part.solid.volume() for part in self.parts)

    def mass_distribution(self) -> MassDistribution:
        """
        :return: The piece's mass and how it is spread, in the frame of its body.
        """
        if self.distribution is not None:
            return self.distribution
        distributions = [part.mass_distribution() for part in self.parts]
        mass = sum(distribution.mass for distribution in distributions)
        centre = (
            sum(
                distribution.mass * distribution.centre
                for distribution in distributions
            )
            / mass
        )
        inertia = np.zeros((3, 3))
        for distribution in distributions:
            offset = distribution.centre - centre
            inertia += distribution.inertia + distribution.mass * (
                offset @ offset * np.eye(3) - np.outer(offset, offset)
            )
        self.distribution = MassDistribution(mass=mass, centre=centre, inertia=inertia)
        return self.distribution

    def section(
        self, *, plane: CuttingPlane, materials: set[FruitMaterial]
    ) -> PlaneSection | None:
        """
        :param plane: A plane in the frame of the piece's body.
        :param materials: The materials whose parts the section goes through.
        :return: The area the plane cuts out of the piece's parts of those materials;
            None if it misses them or only touches them.
        """
        solids = [part.solid for part in self.parts if part.material in materials]
        if not solids:
            return None
        vertices = np.vstack(
            [solid.to_mesh().vert_properties[:, :3] for solid in solids]
        )
        heights = (vertices - plane.point) @ plane.normal
        if min(heights.max(), -heights.min()) < self.surface_tolerance:
            return None
        section = PlaneSection.through(solids=solids, plane=plane)
        return section if section.loops else None


# %% the shapes a cut makes


class SolidMeshField(StrEnum):
    """
    The arrays of a solid's triangle mesh in double precision, as manifold3d names them.
    """

    VERTICES = "vert_properties"
    TRIANGLES = "tri_verts"
    MERGED_FROM = "merge_from_vert"
    MERGED_TO = "merge_to_vert"
    RUN_STARTS = "run_index"
    RUN_ORIGINAL_IDS = "run_original_id"
    RUN_TRANSFORMS = "run_transform"
    RUN_FLAGS = "run_flags"
    FACE_IDS = "face_id"
    HALFEDGE_TANGENTS = "halfedge_tangent"


@dataclass(kw_only=True)
class SolidMesh:
    """
    A solid as the arrays of its triangle mesh, which, unlike the solid, can be sent to
    another process and turned back into the very same solid there.
    """

    arrays: dict[SolidMeshField, np.ndarray]
    """
    The mesh's arrays; an empty one where the solid has none of that kind.
    """

    tolerance: float
    """
    The distance in metres within which manifold3d's booleans treat the solid's
    triangles as coplanar and its edges as negligible.
    """

    @classmethod
    def from_solid(cls, *, solid: manifold3d.Manifold) -> SolidMesh:
        """
        :param solid: A solid.
        :return: Its mesh, holding everything it is made of.
        """
        mesh = solid.to_mesh64()
        return cls(
            arrays={
                array_field: np.array(getattr(mesh, array_field))
                for array_field in SolidMeshField
            },
            tolerance=solid.get_tolerance(),
        )

    def to_solid(self) -> manifold3d.Manifold:
        """
        :return: The solid the mesh was taken from.
        """
        return manifold3d.Manifold(
            manifold3d.Mesh64(
                **{
                    array_field.value: (array if array.size else None)
                    for array_field, array in self.arrays.items()
                }
            )
        ).set_tolerance(self.tolerance)


@dataclass(kw_only=True)
class CutGeometry:
    """
    The shapes a fruit's pieces are cut into and collide through, worked out from the
    pieces' parts and the whole fruit alone, so that another process can work them out
    ahead of a cut.
    """

    material: manifold3d.Manifold
    """
    Everything the whole fruit is made of, in the fruit's frame, which every piece
    keeps.
    """

    core: np.ndarray
    """
    The point in the fruit's frame the regions of collision shapes spread out from.
    """

    reach: float
    """
    A distance in metres from :attr:`core` beyond which there is no fruit.
    """

    refinements: int
    """
    Most times the region of a collision shape is divided again.
    """

    negligible_volume: float
    """
    Volume below which a solid counts as empty, in cubic metres.
    """

    smallest_piece_volume: float
    """
    Volume a cut has to cut off for it to make a piece, in cubic metres.
    """

    look: FruitLook | None = None
    """
    How the fruit looks, which paints the meshes of its pieces' parts; None for parts
    shown as they are.
    """

    def __getstate__(self) -> tuple[SolidMesh, dict[str, object]]:
        """
        :return: The solid as its mesh, which can be sent to another process, and the
            other fields.
        """
        return SolidMesh.from_solid(solid=self.material), {
            name: value
            for name, value in self.__dict__.items()
            if value is not self.material
        }

    def __setstate__(self, state: tuple[SolidMesh, dict[str, object]]) -> None:
        """
        :param state: What :meth:`__getstate__` returned, the solid rebuilt from its mesh.
        """
        material, others = state
        self.__dict__.update(others)
        self.material = material.to_solid()

    def split_groups(
        self,
        *,
        parts: list[FruitPart],
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
    ) -> list[list[FruitPart]]:
        """
        :param parts: The parts of a piece of the fruit.
        :param plane: A plane in the frame of the piece's body.
        :param materials: The materials to cut; the parts of others stay whole and
            together, in the group on the side of the plane holding most of them.
        :return: The parts of each piece the plane cuts the piece into, each in one
            piece of material; none if it leaves the piece whole or cuts off less than
            :attr:`smallest_piece_volume`.
        """
        offset = float(plane.point @ plane.normal)
        sides: tuple[list[FruitPart], list[FruitPart]] = ([], [])
        uncut = [part for part in parts if part.material not in materials]
        if uncut:
            halves = manifold3d.Manifold.compose(
                [part.solid for part in uncut]
            ).split_by_plane(plane.normal.tolist(), offset)
            larger = int(halves[1].volume() > halves[0].volume())
            sides[larger].extend(part.moved_whole() for part in uncut)
        for part in parts:
            if part.material not in materials:
                continue
            halves = part.solid.split_by_plane(plane.normal.tolist(), offset)
            for side, half in zip(sides, halves):
                if half.volume() > self.negligible_volume:
                    side.append(dataclasses.replace(part, solid=half))
        if not (sides[0] and sides[1]):
            return []
        groups = [
            group
            for side in sides
            for group in self.connected_groups(parts=side, materials=materials)
        ]
        if any(
            sum(part.solid.volume() for part in group) < self.smallest_piece_volume
            for group in groups
        ):
            return []
        return groups

    def collision_shapes(self, *, parts: list[FruitPart]) -> list[trimesh.Trimesh]:
        """
        :param parts: The parts of a piece of the fruit.
        :return: Convex shapes that together fill the parts that do not collide as they
            are, in the frame of the piece's body, and that stay out of the material of
            other pieces.
        """
        shaped = [part for part in parts if not part.collides_as_is]
        if not shaped:
            return []
        solid = manifold3d.Manifold.compose(
            FruitPart.touching_regions(
                parts=shaped, negligible_volume=self.negligible_volume
            )
        )
        others = manifold3d.Manifold.compose(
            [part.solid for part in parts if part.collides_as_is]
        )
        foreign = self.material - solid - others
        return [
            FruitPart.triangle_mesh_of(solid=shape)
            for shape in self.convex_cover(
                solid=solid,
                foreign=foreign,
                directions=None,
                refinements=self.refinements,
            )
        ]

    def connected_groups(
        self, *, parts: list[FruitPart], materials: frozenset[FruitMaterial]
    ) -> list[list[FruitPart]]:
        """
        :param parts: Parts in one frame.
        :param materials: The materials being cut.
        :return: The parts grouped into those that hang together: a part of a material
            being cut is divided among the groups it reaches into, and the others go
            whole, together, to the group that surrounds most of them.
        """
        cut = [part for part in parts if part.material in materials]
        uncut = [part for part in parts if part.material not in materials]
        regions = FruitPart.touching_regions(
            parts=cut, negligible_volume=self.negligible_volume
        )
        if len(regions) <= 1:
            return [parts]
        groups = [
            [
                share
                for share in (part.within(region=region) for part in cut)
                if share.solid.volume() > self.negligible_volume
            ]
            for region in regions
        ]
        if not uncut:
            return groups
        enclosed = manifold3d.Manifold.compose([part.solid for part in uncut])
        surrounded = [(enclosed ^ region.hull()).volume() for region in regions]
        groups[int(np.argmax(surrounded))].extend(part.moved_whole() for part in uncut)
        return groups

    def convex_cover(
        self,
        *,
        solid: manifold3d.Manifold,
        foreign: manifold3d.Manifold,
        directions: np.ndarray | None,
        refinements: int,
    ) -> list[manifold3d.Manifold]:
        """
        :param solid: A solid in the fruit's frame.
        :param foreign: The material the cover has to stay out of.
        :param directions: The three unit vectors from :attr:`core` that bound the
            region holding *solid*, one row each; None if it is not bounded.
        :param refinements: How many times the region may still be divided.
        :return: Convex shapes that cover *solid*: its convex hull where that stays out
            of *foreign*, else the covers of what lies in each part of the region.
        """
        hull = solid.hull()
        if not refinements or (hull ^ foreign).volume() <= self.negligible_volume:
            return [hull]
        if directions is None:
            icosahedron = trimesh.creation.icosahedron()
            regions = icosahedron.vertices[icosahedron.faces]
            regions /= np.linalg.norm(regions, axis=-1, keepdims=True)
        else:
            middles = directions + np.roll(directions, -1, axis=0)
            middles /= np.linalg.norm(middles, axis=-1, keepdims=True)
            regions = np.array(
                [
                    [directions[0], middles[0], middles[2]],
                    [directions[1], middles[1], middles[0]],
                    [directions[2], middles[2], middles[1]],
                    middles,
                ]
            )
        cover = []
        for region in regions:
            cone = manifold3d.Manifold.hull_points(
                np.vstack([self.core, self.core + self.reach * region])
            )
            inside = solid ^ cone
            if inside.volume() > self.negligible_volume:
                cover.extend(
                    self.convex_cover(
                        solid=inside,
                        foreign=foreign ^ cone,
                        directions=region,
                        refinements=refinements - 1,
                    )
                )
        return cover

    def prepare_cut(
        self,
        *,
        parts: list[FruitPart],
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
        first_id: int,
        folder: Path,
    ) -> PreparedCut:
        """
        Work out, in a process of its own, what a cut along a plane makes of a piece.

        :param parts: The parts of the piece.
        :param plane: The plane, in the frame of the piece's body.
        :param materials: The materials to cut.
        :param first_id: The first of the ids of new surfaces the process has to give
            out, which the process asking keeps for it.
        :param folder: Where to write the meshes of the pieces, a folder not there yet.
        :return: The parts of each piece the cut makes, with its convex shapes and its
            meshes written.
        """
        next_id = manifold3d.Manifold.reserve_ids(1)
        if next_id < first_id - 1:
            manifold3d.Manifold.reserve_ids(first_id - 1 - next_id)
        groups = self.split_groups(parts=parts, plane=plane, materials=materials)
        last_id = manifold3d.Manifold.reserve_ids(1)
        collision_shapes = [self.collision_shapes(parts=group) for group in groups]
        return PreparedCut(
            plane=plane,
            materials=materials,
            groups=groups,
            collision_shapes=collision_shapes,
            mesh_files=[
                self.write_meshes(
                    parts=group, shapes=shapes, folder=folder / str(index)
                )
                for index, (group, shapes) in enumerate(zip(groups, collision_shapes))
            ],
            last_id=last_id,
        )

    def write_meshes(
        self, *, parts: list[FruitPart], shapes: list[trimesh.Trimesh], folder: Path
    ) -> PieceMeshFiles:
        """
        :param parts: The parts of a piece of the fruit.
        :param shapes: The piece's convex shapes.
        :param folder: Where to write the files, a folder not there yet.
        :return: The files written: each part's surface as :attr:`look` paints it, and
            the convex hull of each shape and of each part that collides as it is.
        """
        folder.mkdir(parents=True)
        hulls = [shape.convex_hull for shape in shapes] + [
            FruitPart.triangle_mesh_of(solid=part.solid).convex_hull
            for part in parts
            if part.collides_as_is
        ]
        files = PieceMeshFiles(
            collision=[
                folder / f"{MeshFileName.COLLISION}_{number}.{MeshFileName.FORMAT}"
                for number in range(len(hulls))
            ],
            parts={
                part.material: folder / f"{part.material}.{MeshFileName.FORMAT}"
                for part in parts
            },
        )
        for hull, path in zip(hulls, files.collision):
            hull.export(str(path), file_type=MeshFileName.FORMAT)
        for part in parts:
            surface = (
                FruitPart.triangle_mesh_of(solid=part.solid)
                if self.look is None
                else self.look.part_surface(
                    material=part.material, solid=part.solid
                ).painted_mesh(tissue=self.look.tissues[part.material])
            )
            surface.export(
                str(files.parts[part.material]), file_type=MeshFileName.FORMAT
            )
        return files


class MeshFileName(StrEnum):
    """
    The parts of the names of the mesh files written for a piece ahead of its cut.
    """

    COLLISION = "collision"
    """
    The start of the name of the convex hull of one of the piece's convex shapes.
    """

    FORMAT = "glb"
    """
    The format the meshes are written in, as their extension.
    """


@dataclass(kw_only=True)
class PieceMeshFiles:
    """
    The mesh files written for a piece ahead of the cut that makes it.
    """

    collision: list[Path]
    """
    The convex hull of each of the piece's convex shapes, then of each part that
    collides as it is.
    """

    parts: dict[FruitMaterial, Path]
    """
    The surface of each part, painted as the fruit looks, by the part's material.
    """


@dataclass(kw_only=True)
class PreparedCut:
    """
    What a cut along a plane makes of a piece, worked out ahead of the cut.
    """

    plane: CuttingPlane
    """
    The plane, in the frame of the piece's body.
    """

    materials: frozenset[FruitMaterial]
    """
    The materials cut.
    """

    groups: list[list[FruitPart]]
    """
    The parts of each piece the cut makes; none if it leaves the piece whole.
    """

    collision_shapes: list[list[trimesh.Trimesh]]
    """
    The convex shapes of each of those pieces.
    """

    mesh_files: list[PieceMeshFiles]
    """
    The mesh files written for each of those pieces.
    """

    last_id: int
    """
    The last id of a surface the parts of the pieces may carry.
    """


@dataclass(kw_only=True)
class PendingCut:
    """
    A cut being worked out in another process.
    """

    plane: CuttingPlane
    """
    The plane, in the frame of the piece's body.
    """

    materials: frozenset[FruitMaterial]
    """
    The materials cut.
    """

    first_id: int
    """
    The first id of a surface the work may give out.
    """

    result: Future[PreparedCut]
    """
    What the work comes to.
    """


@dataclass(kw_only=True)
class CutPreparation:
    """
    Works out in another process what a begun cut will make of a piece, while the blade
    goes on through it, so that the cut itself takes only adding the pieces' bodies.
    """

    ids_per_cut: int = 1 << 20
    """
    How many ids of new surfaces the other process may give out for one cut, most of
    them for the solids its convex shapes are worked out from.
    """

    plane_tolerance: float = 1e-6
    """
    How far, in metres and in radians, the plane of a cut may lie from the plane it was
    worked out for and still use what was worked out.
    """

    worker: ProcessPoolExecutor = field(init=False)
    """
    The other process, forked from a server that imported only this module, so that it
    starts at once without importing what the program running the fruit imports.
    """

    pending: dict[str, PendingCut] = field(init=False, default_factory=dict)
    """
    The cut being worked out for each piece, by the name of the piece's body.
    """

    mesh_folder: Path = field(
        init=False,
        default_factory=lambda: Path(tempfile.mkdtemp(prefix="avocado_piece_meshes_")),
    )
    """
    The folder the meshes of the pieces cuts make are written into, which outlives the
    process.
    """

    def __post_init__(self) -> None:
        """
        Start the other process right away, so that it is ready by the first cut.
        """
        context = multiprocessing.get_context("forkserver")
        context.set_forkserver_preload([CutPreparation.__module__])
        self.worker = ProcessPoolExecutor(max_workers=1, mp_context=context)
        self.worker.submit(CutPreparation.ready)

    @staticmethod
    def ready() -> bool:
        """
        :return: That the process running it has started and imported this module.
        """
        return True

    def begin(
        self,
        *,
        geometry: CutGeometry,
        piece: FruitPiece,
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
    ) -> None:
        """
        Start working out a cut of a piece, in place of any begun for it before.

        :param geometry: Works out the shapes.
        :param piece: The piece.
        :param plane: The plane of the cut, in the frame of the piece's body.
        :param materials: The materials cut.
        """
        earlier = self.pending.pop(piece.body_name, None)
        if earlier is not None:
            earlier.result.cancel()
        first_id = manifold3d.Manifold.reserve_ids(self.ids_per_cut)
        self.pending[piece.body_name] = PendingCut(
            plane=plane,
            materials=materials,
            first_id=first_id,
            result=self.worker.submit(
                geometry.prepare_cut,
                parts=piece.parts,
                plane=plane,
                materials=materials,
                first_id=first_id,
                folder=self.mesh_folder / str(first_id),
            ),
        )

    def take(
        self,
        *,
        piece: FruitPiece,
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
    ) -> PreparedCut | None:
        """
        :param piece: A piece being cut.
        :param plane: The plane of the cut, in the frame of the piece's body.
        :param materials: The materials cut.
        :return: What the cut makes, worked out ahead, waiting for the work to end if it
            has not; None if no cut along that plane through those materials was begun
            for the piece.
        """
        pending = self.pending.pop(piece.body_name, None)
        if pending is None:
            return None
        if pending.materials != materials or not pending.plane.lies_near(
            other=plane, tolerance=self.plane_tolerance
        ):
            pending.result.cancel()
            return None
        prepared = pending.result.result()
        if prepared.last_id >= pending.first_id + self.ids_per_cut:
            return None
        return prepared

    def close(self) -> None:
        """
        Stop the other process, dropping the work not begun yet.
        """
        self.worker.shutdown(wait=False, cancel_futures=True)


# %% the fruit in a simulation


@dataclass(kw_only=True)
class CuttableFruit:
    """
    A fruit of solid parts in a simulation that is whole until it is cut.

    It starts as the body :attr:`body_name`. A cut cuts the parts' solids and puts a
    body for each piece in place of the body cut.

    .. warning:: A simulation may rebuild its scene at every cut, release and hold, so
        that a viewer showing it has to be shown the changes.
    """

    simulation: FruitSimulation
    """
    The simulation the fruit is in.
    """

    body_name: str
    """
    The name of the body of the whole fruit, with the prefix it was attached with.
    """

    holders: list[manifold3d.Manifold] = field(default_factory=list)
    """
    Solids in the world, such as the tips of poles stuck into the fruit, that hold in
    place every piece reaching into them.
    """

    uncuttable: frozenset[FruitMaterial] = frozenset({FruitMaterial.PIT})
    """
    The materials a knife does not cut: such a part stays whole, in the piece on the
    side of the plane holding most of it.
    """

    uncuttable_margin: float = 0.0015
    """
    Distance from an uncuttable part within which a blade need not pass, in metres.
    """

    smallest_piece_volume: float = 1e-7
    """
    Volume below which a cut cuts nothing off, in cubic metres.
    """

    negligible_volume: float = 1e-9
    """
    Volume below which a solid is a numerical leftover, in cubic metres.
    """

    refinements: int = 3
    """
    Most times the region of a collision shape is divided again.
    """

    sample_spacing: float = 0.002
    """
    Distance between the section's points a blade has to pass, in metres.
    """

    incision_tolerance: float = 2e-3
    """
    Drift of a blade's plane from a begun cut that still carries it on, in metres.
    """

    sweep_spacing: float = 0.002
    """
    Distance a spoon's bowl moves between the places its way is taken at, in metres.
    """

    full_bowl: float = 0.9
    """
    Share of the bowl scooped material fills at least once the bowl is in the piece.
    """

    emerging_bowl: float = 0.5
    """
    Share of a full bowl the scoop fills at most when it comes away.
    """

    loosening_share: float = 0.5
    """
    Share of a piece's volume a spoon's bowl has to have passed under for the piece to
    come loose from what it sticks to.
    """

    sweeps: dict[str, Sweep] = field(init=False, default_factory=dict)
    """
    The way a spoon's bowl has taken through each piece, by the name of the piece's
    body.
    """

    hinge_time_constant: float = 0.004
    """
    Time constant of the constraints of hinges between pieces, in seconds.
    """

    texture: FruitTexture | None = None
    """
    How firm the fruit is and how its material behaves; None for a fruit whose pit
    sticks to nothing and whose flesh bruises nowhere.
    """

    appearance: AvocadoAppearance | None = None
    """
    How the fruit looks; None for a fruit whose parts each have one plain colour.
    """

    touching_distance: float = 0.001
    """
    Distance within which the parts of two pieces touch, in metres.
    """

    contact_radius: float = 0.03
    """
    Radius of curvature of the fruit's surface where it is pressed, in metres.
    """

    sections: dict[tuple[str, FruitMaterial], PlaneSection | None] = field(
        init=False, default_factory=dict
    )
    """
    The section through the part of each material of each piece in the plane a blade
    lay in when it last asked which material it is in, by the name of the piece's body
    and the material; None where the plane missed the part.
    """

    adhesions: list[Adhesion] = field(init=False, default_factory=list)
    """
    The pieces that stick together now.
    """

    scoops: list[str] = field(init=False, default_factory=list)
    """
    The names of the bodies of the pieces a spoon's bowl has scooped out, which take
    in the room the bowl swept and so lie in the bowl.
    """

    bruises: list[Bruise] = field(init=False, default_factory=list)
    """
    Where the fruit's flesh has been bruised so far.
    """

    incisions: dict[str, Incision] = field(init=False, default_factory=dict)
    """
    The cut a blade has begun in each piece, by the name of the piece's body.
    """

    material: manifold3d.Manifold = field(init=False)
    """
    Everything the whole fruit is made of, in the fruit's frame, which every piece
    keeps.
    """

    core: np.ndarray = field(init=False)
    """
    The point in the fruit's frame the regions of collision shapes spread out from: the
    middle of the parts no knife cuts, around which the fruit is hollow without them.
    """

    reach: float = field(init=False)
    """
    A distance in metres from :attr:`core` beyond which there is no fruit.
    """

    pieces: list[FruitPiece] = field(init=False)
    """
    The pieces the fruit is in now.
    """

    pieces_made: int = field(init=False, default=0)
    """
    How many pieces cuts have made so far, which numbers the next one.
    """

    prepares_cuts: bool = False
    """
    Whether what a begun cut will make is worked out in another process while the blade
    goes on through the piece.
    """

    look: FruitLook | None = field(init=False, default=None)
    """
    How this fruit looks, painted for its seed and ripeness, if it has an
    :attr:`appearance`.
    """

    geometry: CutGeometry = field(init=False)
    """
    Works out the shapes cuts make of the pieces.
    """

    cut_preparation: CutPreparation | None = field(init=False, default=None)
    """
    Works out begun cuts in another process, if :attr:`prepares_cuts`.
    """

    prepared_collision_shapes: dict[str, list[trimesh.Trimesh]] = field(
        init=False, default_factory=dict
    )
    """
    The convex shapes worked out ahead for each piece a cut has just made, by the name
    of the piece's body, until its body is added.
    """

    prepared_mesh_files: dict[str, PieceMeshFiles] = field(
        init=False, default_factory=dict
    )
    """
    The mesh files written ahead for each piece a cut has made, by the name of the
    piece's body, until a world of the pieces takes them.
    """

    def __post_init__(self) -> None:
        """
        Read the whole fruit, the first of :attr:`pieces`, from :attr:`simulation`,
        paint it if it has an :attr:`appearance`, hold it if it reaches into a holder,
        and let the convex shapes the pieces collide through give under a press as the
        whole fruit does, as soft as :attr:`texture` makes it.

        :raises FruitPartNotFound: If the body, its parts or its collision shapes are
            missing.
        """
        parts = self.simulation.fruit_parts(body_name=self.body_name)
        whole = FruitPiece(
            body_name=self.body_name,
            parts=parts,
            negligible_volume=self.negligible_volume,
        )
        self.pieces = [whole]
        self.material = manifold3d.Manifold.compose(
            FruitPart.touching_regions(
                parts=parts, negligible_volume=self.negligible_volume
            )
        )
        lowest, highest = whole.outline.bounds
        cores = [part for part in parts if part.material in self.uncuttable]
        core_bounds = [
            FruitPart.triangle_mesh_of(solid=core.solid).bounds for core in cores
        ] or [np.array([lowest, highest])]
        self.core = np.mean(core_bounds, axis=(0, 1))
        self.reach = 2 * float(np.linalg.norm(highest - lowest))
        if self.appearance is not None:
            self.paint(appearance=self.appearance)
        self.geometry = CutGeometry(
            material=self.material,
            core=self.core,
            reach=self.reach,
            refinements=self.refinements,
            negligible_volume=self.negligible_volume,
            smallest_piece_volume=self.smallest_piece_volume,
            look=self.look,
        )
        if self.prepares_cuts:
            self.cut_preparation = CutPreparation()
        if self.reaches_holder(piece=whole, pose=self.pose_of(piece=whole)):
            self.simulation.hold_bodies(body_names=[self.body_name])
            self.simulation.commit_changes(placed={})
        if self.texture is not None:
            self.simulation.soften_fruit(
                body_name=self.body_name,
                mass=whole.mass_distribution().mass,
                texture=self.texture,
            )

    def paint(self, *, appearance: AvocadoAppearance) -> None:
        """
        Paint the whole fruit as it looks for its seed and ripeness: set :attr:`look`
        and show its parts with their paintings.

        :param appearance: How avocados look.
        """
        whole = self.pieces[0]
        if self.texture is None:
            ripening, seed = appearance.unknown_ripening, appearance.seed
        else:
            ripening, seed = self.texture.ripeness.value.lower, self.texture.seed
        self.look = FruitLook.from_solids(
            appearance=appearance,
            solids={part.material: part.solid for part in whole.parts},
            ripening=ripening,
            generator=DrawnQuantity.APPEARANCE.generator(seed=seed),
        )
        self.simulation.paint_fruit(
            body_name=self.body_name,
            look=self.look,
            parts=[
                PaintedPart(part=part, surface=self.part_surface(part=part))
                for part in whole.parts
            ],
        )

    def part_surface(
        self, *, part: FruitPart, bruised: manifold3d.Manifold | None = None
    ) -> PartSurface:
        """
        :param part: A part of a piece of this fruit.
        :param bruised: Where the part is shown as bruised instead, in the fruit's
            frame; None for nowhere.
        :return: The part's surface, painted as :attr:`look` paints it if there is one,
            leaving out where it is bruised.
        """
        if self.look is None:
            return PartSurface.from_triangle_mesh(
                mesh=FruitPart.triangle_mesh_of(solid=part.solid)
            )
        solid = part.solid if bruised is None else part.solid - bruised
        return self.look.part_surface(material=part.material, solid=solid)

    def bruised_region(self, *, piece: FruitPiece) -> manifold3d.Manifold | None:
        """
        :param piece: A piece of this fruit.
        :return: The balls :attr:`bruises` reach through, in the fruit's frame; None
            where they reach none of the piece's flesh, or the fruit is not painted, so
            nothing shows bruised.
        """
        if self.look is None or not self.bruises:
            return None
        region = manifold3d.Manifold.batch_boolean(
            [bruise.region() for bruise in self.bruises], manifold3d.OpType.Add
        )
        flesh = [part for part in piece.parts if part.material == FruitMaterial.FLESH]
        if all((part.solid ^ region).is_empty() for part in flesh):
            return None
        return region

    def bruised_flesh_surface(
        self, *, piece: FruitPiece, region: manifold3d.Manifold
    ) -> PartSurface:
        """
        :param piece: A painted piece of this fruit.
        :param region: The balls its bruises reach through, in the fruit's frame.
        :return: The surface of the piece's flesh within them, painted as flesh.
        """
        flesh = manifold3d.Manifold.batch_boolean(
            [
                part.solid
                for part in piece.parts
                if part.material == FruitMaterial.FLESH
            ],
            manifold3d.OpType.Add,
        )
        return self.look.part_surface(
            material=FruitMaterial.FLESH, solid=flesh ^ region
        )

    # %% state

    def pose_of(self, *, piece: FruitPiece) -> BodyPose:
        """
        :param piece: A piece of this fruit.
        :return: Where its body is and how it moves.
        """
        return self.simulation.body_pose(body_name=piece.body_name)

    def is_held(self, *, piece: FruitPiece) -> bool:
        """
        :param piece: A piece of this fruit.
        :return: Whether it is fixed in place or led by hand instead of free to move.
        """
        return not self.simulation.moves_freely(body_name=piece.body_name)

    def reaches_holder(self, *, piece: FruitPiece, pose: BodyPose) -> bool:
        """
        :param piece: A piece of this fruit.
        :param pose: Where its body is.
        :return: Whether the piece reaches into one of :attr:`holders` there.
        """
        placement = pose.placement()
        return any(
            (part.solid.transform(placement) ^ holder).volume() > self.negligible_volume
            for part in piece.parts
            for holder in self.holders
        )

    def piece_with(self, *, material: FruitMaterial) -> FruitPiece:
        """
        :param material: A material of which the fruit has a single part.
        :return: The piece holding that part.
        :raises FruitPartNotFound: If no piece has a part of the material.
        """
        for piece in self.pieces:
            if material in piece.materials():
                return piece
        raise FruitPartNotFound(part_name=f"{self.body_name}_{material}")

    # %% cutting

    def materials_cut(
        self, *, materials: frozenset[FruitMaterial] | None
    ) -> frozenset[FruitMaterial]:
        """
        :param materials: The materials a blade is to cut; every material if None.
        :return: Those of them a knife can cut.
        """
        return frozenset(FruitMaterial if materials is None else materials) - (
            self.uncuttable
        )

    def cut(
        self,
        *,
        plane: CuttingPlane,
        pieces: list[FruitPiece] | None = None,
        materials: frozenset[FruitMaterial] | None = None,
    ) -> list[FruitPiece]:
        """
        Cut pieces of the fruit in two along a plane. A held piece's pieces stay held
        when the cut leaves a material a knife could cut whole. For a fruit with a
        :attr:`texture`, those then stick to the piece they touch, as scored skin does,
        and a piece touching the pit in another sticks to it, as halves round a pit do.

        :param plane: The plane to cut along, in the world.
        :param pieces: The pieces to cut; every piece if None.
        :param materials: The materials to cut; every one a knife can cut if None.
        :return: The pieces the cut made; none if the plane misses the fruit.
        """
        materials = self.materials_cut(materials=materials)
        leaves_material_whole = materials != self.materials_cut(materials=None)
        made: dict[str, BodyPose] = {}
        pieces_made: list[FruitPiece] = []
        for piece in list(self.pieces if pieces is None else pieces):
            pose = self.pose_of(piece=piece)
            successors = self.successors(
                piece=piece, plane=plane.seen_from(pose=pose), materials=materials
            )
            if successors:
                stuck = leaves_material_whole and self.is_held(piece=piece)
                self.replace(piece=piece, successors=successors, pose=pose, stuck=stuck)
                for holder in successors:
                    pits = holder.parts_of(materials=self.uncuttable)
                    for held in successors:
                        if (
                            pits
                            and held is not holder
                            and self.touches(first=held.parts, second=pits)
                        ):
                            self.stick(
                                adhesion=self.stuck_to_pit(
                                    held=held, holder=holder, pit=pits[0]
                                )
                            )
                if stuck:
                    self.stick_peel(pieces=successors, materials=materials)
                made.update((successor.body_name, pose) for successor in successors)
                pieces_made.extend(successors)
        if made:
            self.simulation.commit_changes(placed=made)
        return pieces_made

    def successors(
        self,
        *,
        piece: FruitPiece,
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
    ) -> list[FruitPiece]:
        """
        :param piece: A piece of this fruit.
        :param plane: A plane in the frame of the piece's body.
        :param materials: The materials to cut.
        :return: The pieces the plane cuts *piece* into, as :meth:`split` makes them,
            from what :attr:`cut_preparation` worked out ahead where it did, their
            convex shapes kept for their bodies.
        """
        prepared = (
            None
            if self.cut_preparation is None
            else self.cut_preparation.take(
                piece=piece, plane=plane, materials=materials
            )
        )
        if prepared is None:
            return self.split(piece=piece, plane=plane, materials=materials)
        successors = [self.new_piece(parts=group) for group in prepared.groups]
        for successor, shapes, files in zip(
            successors, prepared.collision_shapes, prepared.mesh_files
        ):
            self.prepared_collision_shapes[successor.body_name] = shapes
            self.prepared_mesh_files[successor.body_name] = files
        return successors

    def close(self) -> None:
        """
        Stop working out cuts in another process, if :attr:`prepares_cuts`.
        """
        if self.cut_preparation is not None:
            self.cut_preparation.close()

    def cut_with(
        self,
        *,
        blade: KnifeBlade,
        pieces: list[FruitPiece] | None = None,
        materials: frozenset[FruitMaterial] | None = None,
    ) -> list[FruitPiece]:
        """
        Carry on with the blade's cut into each piece, and cut along the blade's plane
        every piece whose section through the materials cut the cutting edge has, since
        the blade entered that plane, gone past everywhere.

        :param blade: The blade of a knife in :attr:`simulation`.
        :param pieces: The pieces the blade may cut; every piece if None.
        :param materials: The materials the blade cuts; every one a knife can cut if
            None.
        :return: The pieces the cut made.
        """
        plane = blade.plane(simulation=self.simulation)
        cut_through = []
        for piece in self.pieces if pieces is None else pieces:
            pose = self.pose_of(piece=piece)
            incision = self.incision_into(
                piece=piece, plane=plane.seen_from(pose=pose), materials=materials
            )
            if incision is None:
                continue
            incision.passed |= blade.passed(
                simulation=self.simulation,
                points=pose.to_world(points=incision.samples),
            )
            if incision.passed.all():
                cut_through.append(piece)
        return (
            self.cut(plane=plane, pieces=cut_through, materials=materials)
            if cut_through
            else []
        )

    def incision_into(
        self,
        *,
        piece: FruitPiece,
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial] | None = None,
    ) -> Incision | None:
        """
        :param piece: A piece of this fruit.
        :param plane: The plane of a blade, in the frame of the piece's body.
        :param materials: The materials the blade cuts; every one a knife can cut if
            None.
        :return: The blade's cut into the piece: the one begun along that plane through
            those materials, else a new one; None if the plane misses them.
        """
        materials = self.materials_cut(materials=materials)
        incision = self.incisions.get(piece.body_name)
        if (
            incision is not None
            and incision.materials == materials
            and incision.follows(plane=plane, tolerance=self.incision_tolerance)
        ):
            return incision
        section = piece.section(plane=plane, materials=set(materials))
        if section is None:
            self.incisions.pop(piece.body_name, None)
            return None
        incision = Incision(
            plane=plane,
            materials=materials,
            samples=self.reachable(
                piece=piece,
                plane=plane,
                samples=section.samples(spacing=self.sample_spacing),
            ),
        )
        self.incisions[piece.body_name] = incision
        if self.cut_preparation is not None:
            self.cut_preparation.begin(
                geometry=self.geometry, piece=piece, plane=plane, materials=materials
            )
        return incision

    def reachable(
        self, *, piece: FruitPiece, plane: CuttingPlane, samples: np.ndarray
    ) -> np.ndarray:
        """
        :param piece: A piece of this fruit.
        :param plane: The plane of a blade, in the frame of the piece's body.
        :param samples: Points of the piece's section in that plane, one row each.
        :return: Those of the points the blade can reach: not within
            :attr:`uncuttable_margin` of a part no knife cuts, which the blade keeps
            clear of and the flesh round which comes away with the cut.
        """
        section = piece.section(plane=plane, materials=set(self.uncuttable))
        if section is None or not len(samples):
            return samples
        coordinates = (samples - plane.point) @ section.in_plane_axes.T
        corners = np.vstack(section.loops)
        nearest = np.linalg.norm(
            coordinates[:, None, :] - corners[None, :, :], axis=-1
        ).min(axis=1)
        return samples[
            ~(
                section.contains(coordinates=coordinates)
                | (nearest < self.uncuttable_margin)
            )
        ]

    def section_outline(
        self,
        *,
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
        pieces: list[FruitPiece] | None = None,
    ) -> np.ndarray:
        """
        :param plane: A plane in the world.
        :param materials: The materials whose parts the section goes through.
        :param pieces: The pieces whose parts the section goes through; every piece if
            None.
        :return: The corners of the outline the plane cuts out of the parts of those
            materials, in the world, one row each; none if it goes through none.
        """
        outlines = [np.empty((0, 3))]
        for piece in self.pieces if pieces is None else pieces:
            pose = self.pose_of(piece=piece)
            section = piece.section(
                plane=plane.seen_from(pose=pose), materials=set(materials)
            )
            if section is not None:
                outlines.append(pose.to_world(points=section.outline_points()))
        return np.vstack(outlines)

    def separate(self, *, piece: FruitPiece, material: FruitMaterial) -> FruitPiece:
        """
        Take the part of one material out of a piece, as a piece of its own that lies
        where it was; both stay held if the piece was.

        :param piece: A piece of this fruit.
        :param material: The material of the part to take out.
        :return: The piece holding only that part; *piece* itself if it has no other.
        """
        part = piece.part_of(material=material)
        if len(piece.parts) == 1:
            return piece
        pose = self.pose_of(piece=piece)
        separated = self.new_piece(parts=[part.moved_whole()])
        remaining = self.new_piece(
            parts=[other.moved_whole() for other in piece.parts if other is not part]
        )
        self.replace(
            piece=piece,
            successors=[separated, remaining],
            pose=pose,
            stuck=self.is_held(piece=piece),
        )
        if material in self.uncuttable:
            self.stick(
                adhesion=self.stuck_to_pit(held=separated, holder=remaining, pit=part)
            )
        self.simulation.commit_changes(
            placed={separated.body_name: pose, remaining.body_name: pose}
        )
        return separated

    def scoop_with(
        self,
        *,
        bowl: SpoonBowl,
        pieces: list[FruitPiece] | None = None,
        materials: frozenset[FruitMaterial] | None = None,
    ) -> list[FruitPiece]:
        """
        Follow the bowl's way through each piece, and carve out of a piece what the
        bowl held on that way once it comes out again, having been full; see
        :meth:`carve`.

        :param bowl: The bowl of a spoon in :attr:`simulation`.
        :param pieces: The pieces the bowl may scoop; every piece if None.
        :param materials: The materials it scoops; every one a knife can cut if None.
        :return: The scoops carved out.
        """
        materials = self.materials_cut(materials=materials)
        bowl_pose = self.simulation.body_pose(body_name=bowl.body_name)
        scooped = []
        for piece in list(self.pieces if pieces is None else pieces):
            pose = self.pose_of(piece=piece)
            bowl_in_piece = bowl_pose.placement_in(frame=pose)
            centre = bowl_in_piece[:, 3]
            sweep = self.sweeps.get(piece.body_name)
            if sweep is not None and (
                np.linalg.norm(centre - sweep.last_centre) < self.sweep_spacing
            ):
                continue
            lowest, highest = piece.outline.bounds
            if sweep is None and not np.all(
                np.abs(centre - (lowest + highest) / 2)
                <= (highest - lowest) / 2 + max(bowl.half_size)
            ):
                continue
            filling = self.filling(
                piece=piece,
                bowl=bowl.solid().transform(bowl_in_piece),
                materials=materials,
            )
            space = bowl.holding_space().transform(bowl_in_piece)
            if sweep is None:
                if filling > 0:
                    self.sweeps[piece.body_name] = Sweep(
                        space=space, last_space=space, last_centre=centre
                    )
                continue
            sweep.space += manifold3d.Manifold.batch_hull([sweep.last_space, space])
            sweep.last_space, sweep.last_centre = space, centre
            sweep.filled |= filling >= self.full_bowl
            if filling >= self.emerging_bowl or (filling > 0 and not sweep.filled):
                continue
            del self.sweeps[piece.body_name]
            if not sweep.filled:
                continue
            carved = self.carve(
                piece=piece,
                region=sweep.space.transform(pose.placement()),
                materials=materials,
            )
            if carved is not None:
                scooped.append(carved)
                self.scoops.append(carved.body_name)
        return scooped

    def bowl_blocked(
        self,
        *,
        bowl: SpoonBowl,
        pose: BodyPose,
        materials: frozenset[FruitMaterial] | None = None,
    ) -> bool:
        """
        :param bowl: The bowl of a spoon.
        :param pose: Where the bowl's body would be.
        :param materials: The materials the spoon scoops; every one a knife can cut if
            None.
        :return: Whether the bowl would reach there into a part of any other material,
            which stops it as the pit stops a knife's edge.
        """
        materials = self.materials_cut(materials=materials)
        solid = bowl.solid().transform(pose.placement())
        for piece in self.pieces:
            local = solid.transform(self.pose_of(piece=piece).removal())
            lowest, highest = piece.outline.bounds
            bounds = np.array(local.bounding_box())
            if np.any(bounds[:3] > highest) or np.any(bounds[3:] < lowest):
                continue
            if any(
                (part.solid ^ local).volume() > self.negligible_volume
                for part in piece.parts
                if part.material not in materials
            ):
                return True
        return False

    def filling(
        self,
        *,
        piece: FruitPiece,
        bowl: manifold3d.Manifold,
        materials: frozenset[FruitMaterial],
    ) -> float:
        """
        :param piece: A piece of this fruit.
        :param bowl: A spoon's bowl, in the frame of the piece's body.
        :param materials: The materials the spoon scoops.
        :return: The share of the bowl's volume the piece's parts of those materials
            fill.
        """
        return (
            sum(
                (part.solid ^ bowl).volume()
                for part in piece.parts
                if part.material in materials
            )
            / bowl.volume()
        )

    def carve(
        self,
        *,
        piece: FruitPiece,
        region: manifold3d.Manifold,
        materials: frozenset[FruitMaterial] | None = None,
    ) -> FruitPiece | None:
        """
        Take what of a piece lies in a region out of it, as a free piece of its own,
        the way a spoon scoops; what is left stays where it was, held if the piece was.

        :param piece: A piece of this fruit.
        :param region: A solid in the world.
        :param materials: The materials to take; every one a knife can cut if None.
        :return: The piece taken out; None if it would be smaller than
            :attr:`smallest_piece_volume`.
        """
        materials = self.materials_cut(materials=materials)
        pose = self.pose_of(piece=piece)
        local = region.transform(pose.removal())
        taken = [
            share
            for share in (
                part.within(region=local)
                for part in piece.parts
                if part.material in materials
            )
            if share.solid.volume() > self.negligible_volume
        ]
        if sum(part.solid.volume() for part in taken) < self.smallest_piece_volume:
            return None
        left = [
            part.within(region=part.solid - local)
            if part.material in materials
            else part
            for part in piece.parts
        ]
        rest = [
            self.new_piece(parts=group)
            for group in self.geometry.connected_groups(
                parts=[
                    part
                    for part in left
                    if part.solid.volume() > self.negligible_volume
                ],
                materials=materials,
            )
        ]
        carved = self.new_piece(parts=taken)
        self.replace(
            piece=piece, successors=rest, pose=pose, stuck=self.is_held(piece=piece)
        )
        self.add_body(piece=carved, pose=pose, held=False)
        self.pieces.append(carved)
        self.simulation.commit_changes(
            placed={
                carved.body_name: pose,
                **{remaining.body_name: pose for remaining in rest},
            }
        )
        return carved

    def hinge(
        self, *, piece: FruitPiece, planes: list[CuttingPlane]
    ) -> list[FruitPiece]:
        """
        Cut a piece along planes into segments, each joined to the next by a hinge
        along their cut, so that it bends there as a peel does; the segments stay held
        if the piece was. A plane that does not cut the rest in two is passed over.

        :param piece: A piece of this fruit.
        :param planes: Planes in the world, in order along their common normal.
        :return: The segments, in that order.
        """
        pose = self.pose_of(piece=piece)
        materials = self.materials_cut(materials=None)
        segments, cuts, rest = [], [], piece
        for plane in planes:
            local = plane.seen_from(pose=pose)
            successors = self.split(piece=rest, plane=local, materials=materials)
            ahead = [
                successor
                for successor in successors
                if (successor.mass_distribution().centre - local.point) @ local.normal
                > 0
            ]
            if len(successors) != 2 or len(ahead) != 1:
                continue
            segments.extend(
                successor for successor in successors if successor not in ahead
            )
            cuts.append(local)
            rest = ahead[0]
        if not segments:
            return [piece]
        segments.append(rest)
        self.replace(
            piece=piece, successors=segments, pose=pose, stuck=self.is_held(piece=piece)
        )
        for behind, ahead, cut in zip(segments, segments[1:], cuts):
            corners = PlaneSection.through(
                solids=[part.solid for part in behind.parts + ahead.parts], plane=cut
            ).outline_points()
            middle = corners.mean(axis=0)
            longest = np.linalg.svd(corners - middle)[2][0]
            reach = (corners - middle) @ longest
            self.simulation.add_hinge(
                first=behind.body_name,
                second=ahead.body_name,
                anchors=[middle + end * longest for end in (reach.min(), reach.max())],
                time_constant=self.hinge_time_constant,
            )
        self.simulation.commit_changes(
            placed={segment.body_name: pose for segment in segments}
        )
        return segments

    def hinge_ends(self, *, first: FruitPiece, second: FruitPiece) -> list[np.ndarray]:
        """
        :param first: A piece.
        :param second: The piece joined to it by :meth:`hinge`.
        :return: The two ends of the line the hinge between them turns about, in the
            world, in metres, where *first* holds them.
        :raises PiecesNotHinged: If the pieces are not joined by a hinge.
        """
        anchors = self.simulation.hinge_anchors(
            first=first.body_name, second=second.body_name
        )
        if len(anchors) != 2:
            raise PiecesNotHinged(
                first_piece=first.body_name, second_piece=second.body_name
            )
        pose = self.pose_of(piece=first)
        return list(pose.to_world(points=np.array(anchors)))

    def split(
        self,
        *,
        piece: FruitPiece,
        plane: CuttingPlane,
        materials: frozenset[FruitMaterial],
    ) -> list[FruitPiece]:
        """
        :param piece: A piece of this fruit.
        :param plane: A plane in the frame of the piece's body.
        :param materials: The materials to cut; the parts of others stay whole and
            together, in the piece on the side of the plane holding most of them.
        :return: The pieces the plane cuts *piece* into, each in one piece of material;
            none if it leaves the piece whole or cuts off less than
            :attr:`smallest_piece_volume`.
        """
        return [
            self.new_piece(parts=group)
            for group in self.geometry.split_groups(
                parts=piece.parts, plane=plane, materials=materials
            )
        ]

    def new_piece(self, *, parts: list[FruitPart]) -> FruitPiece:
        """
        :param parts: The parts of a piece a cut makes.
        :return: The piece, named after the fruit and numbered.
        """
        self.pieces_made += 1
        return FruitPiece(
            body_name=f"{self.body_name}_piece_{self.pieces_made}",
            parts=parts,
            negligible_volume=self.negligible_volume,
        )

    def materials_along(
        self, *, piece: FruitPiece, plane: CuttingPlane, points: np.ndarray
    ) -> dict[FruitMaterial, np.ndarray]:
        """
        :param piece: A piece of this fruit.
        :param plane: A plane in the world, such as a blade's.
        :param points: Points of the plane in the world, one row each, such as along a
            cutting edge.
        :return: For each material of the piece, which of the points lie in its part;
            the section through each part is worked out again only once the plane has
            drifted from it by more than :attr:`incision_tolerance`.
        """
        pose = self.pose_of(piece=piece)
        local_plane = plane.seen_from(pose=pose)
        local_points = (points - pose.position) @ pose.rotation()
        lowest, highest = piece.outline.bounds
        nearby = np.all((local_points >= lowest) & (local_points <= highest), axis=1)
        inside = {}
        for material in piece.materials():
            inside[material] = np.zeros(len(points), dtype=bool)
            if not nearby.any():
                continue
            key = (piece.body_name, material)
            section = self.sections.get(key)
            if section is None or not section.plane.lies_near(
                other=local_plane, tolerance=self.incision_tolerance
            ):
                section = piece.section(plane=local_plane, materials={material})
                self.sections[key] = section
            if section is None:
                continue
            coordinates = (local_points[nearby] - section.plane.point) @ (
                section.in_plane_axes.T
            )
            inside[material][nearby] = section.contains(coordinates=coordinates)
        return inside

    # %% sticking and bruising

    def stick_peel(
        self, *, pieces: list[FruitPiece], materials: frozenset[FruitMaterial]
    ) -> None:
        """
        Let each of the pieces a cut through some materials only made that is of those
        materials only stick to one of them it touches that has other materials, as a
        strip of skin scored off the flesh sticks to it until peeled; nothing happens
        for a fruit without a :attr:`texture`.

        :param pieces: The pieces one cut made of one held piece.
        :param materials: The materials the cut went through.
        """
        if self.texture is None:
            return
        for held in pieces:
            if not held.materials() <= materials:
                continue
            holder = next(
                (
                    other
                    for other in pieces
                    if not other.materials() <= materials
                    and self.touches(first=held.parts, second=other.parts)
                ),
                None,
            )
            if holder is None:
                continue
            lowest, highest = held.outline.bounds
            limits = avocado_physics.peel_adhesion_limits(
                peel_strength=self.texture.peel_strength,
                strip_width=float(np.sort(highest - lowest)[1]),
            )
            self.stick(
                adhesion=Adhesion(
                    held=held.body_name,
                    holder=holder.body_name,
                    through=materials,
                    anchor=held.mass_distribution().centre,
                    break_force=float(limits.force),
                    break_torque=float(limits.torque),
                    time_constant=self.hinge_time_constant,
                )
            )

    def piece_named(self, *, body_name: str) -> FruitPiece:
        """
        :param body_name: The name of the body of a piece of this fruit.
        :return: The piece.
        :raises FruitPartNotFound: If no piece has a body of that name.
        """
        for piece in self.pieces:
            if piece.body_name == body_name:
                return piece
        raise FruitPartNotFound(part_name=body_name)

    def touches(self, *, first: list[FruitPart], second: list[FruitPart]) -> bool:
        """
        :param first: Parts of pieces of this fruit.
        :param second: Other parts of them.
        :return: Whether one of the first lies within :attr:`touching_distance` of one
            of the second, as they lay in the fruit.
        """
        return any(
            mine.solid.min_gap(theirs.solid, self.touching_distance)
            < self.touching_distance
            for mine in first
            for theirs in second
        )

    def stuck_to_pit(
        self, *, held: FruitPiece, holder: FruitPiece, pit: FruitPart
    ) -> Adhesion | None:
        """
        :param held: A piece that sticks to the pit or the flesh round it.
        :param holder: The piece it sticks to.
        :param pit: The pit, in one of the two pieces.
        :return: The adhesion between them, as strong as the fruit's flesh holds its
            pit; None if the fruit has no :attr:`texture`.
        """
        if self.texture is None:
            return None
        lowest, highest = FruitPart.triangle_mesh_of(solid=pit.solid).bounds
        limits = avocado_physics.pit_adhesion_limits(
            release_torque=self.texture.release_torque,
            pit_radius=float(np.min(highest - lowest)) / 2,
        )
        return Adhesion(
            held=held.body_name,
            holder=holder.body_name,
            through=self.uncuttable,
            anchor=(lowest + highest) / 2,
            break_force=float(limits.force),
            break_torque=float(limits.torque),
            time_constant=self.hinge_time_constant,
        )

    def stick(self, *, adhesion: Adhesion | None) -> None:
        """
        Let two pieces stick together from the next commit of :attr:`simulation`'s
        changes on.

        :param adhesion: How they stick; nothing happens if None.
        """
        if adhesion is None:
            return
        self.simulation.add_adhesion(adhesion=adhesion)
        self.adhesions.append(adhesion)

    def break_adhesions(self) -> list[Adhesion]:
        """
        Let go of every adhesion that carries more than it can or has been stretched
        apart, after a step, and let the pieces it held touch again.

        .. warning:: When an adhesion between pieces of which one moves under forces
            breaks, :attr:`simulation`'s changes are committed, as after a cut.

        :return: The adhesions that broke.
        """
        broken = [
            adhesion
            for adhesion in self.adhesions
            if adhesion.is_breaking(simulation=self.simulation)
        ]
        for adhesion in broken:
            self.simulation.remove_adhesion(adhesion=adhesion)
            self.adhesions.remove(adhesion)
        if any(
            not self.is_held(piece=self.piece_named(body_name=name))
            for adhesion in broken
            for name in (adhesion.held, adhesion.holder)
        ):
            self.simulation.commit_changes(placed={})
        return broken

    def loosen(
        self, *, region: manifold3d.Manifold, pieces: list[FruitPiece]
    ) -> list[FruitPiece]:
        """
        Let those of the pieces of which a region holds at least
        :attr:`loosening_share` let go of everything they stick to, as dice of flesh do
        of the skin once a spoon has passed under them.

        :param region: A solid in the world, such as the space a spoon's bowl held.
        :param pieces: The pieces that may come loose.
        :return: The pieces that came loose.
        """
        loosened = []
        for piece in pieces:
            local = region.transform(self.pose_of(piece=piece).removal())
            held = sum((part.solid ^ local).volume() for part in piece.parts)
            if held < self.loosening_share * piece.volume():
                continue
            for adhesion in [
                adhesion
                for adhesion in self.adhesions
                if piece.body_name in (adhesion.held, adhesion.holder)
            ]:
                self.simulation.remove_adhesion(adhesion=adhesion)
                self.adhesions.remove(adhesion)
            loosened.append(piece)
        return loosened

    def record_bruises(self) -> list[Bruise]:
        """
        Record where a contact patch with something other than this fruit's pieces,
        whose convex shapes may overlap where they bridge a cavity, presses a piece
        harder than its flesh bears, after a step; a bruise next to one already recorded
        deepens that one.

        :return: The bruises recorded or deepened.
        """
        if self.texture is None:
            return []
        pieces = {piece.body_name: piece for piece in self.pieces}
        recorded = []
        for patch in self.simulation.contact_patches(ignored_bodies=frozenset(pieces)):
            touched = [pieces.get(name) for name in patch.body_names]
            pressure = self.texture.contact_pressure(
                force=patch.force, radius=self.contact_radius
            )
            if pressure <= self.texture.bruising_pressure:
                continue
            for piece in touched:
                if piece is None or FruitMaterial.FLESH not in piece.materials():
                    continue
                point = self.pose_of(piece=piece).removal() @ np.append(
                    patch.centre, 1.0
                )
                bruise = next(
                    (
                        known
                        for known in self.bruises
                        if np.linalg.norm(known.point - point) <= known.reach
                    ),
                    None,
                )
                if bruise is None:
                    bruise = Bruise(point=point, pressure=pressure)
                    self.bruises.append(bruise)
                bruise.pressure = max(bruise.pressure, pressure)
                recorded.append(bruise)
        return recorded

    # %% rebuilding the model

    def replace(
        self,
        *,
        piece: FruitPiece,
        successors: list[FruitPiece],
        pose: BodyPose,
        stuck: bool,
    ) -> None:
        """
        Put the bodies of new pieces into :attr:`simulation` in place of a piece's body. Each
        new piece goes on sticking to whatever the piece stuck to, where a part of what
        held them together touches a part of another material of the other.

        :param piece: The piece to take out.
        :param successors: The pieces to put in.
        :param pose: Where their bodies go.
        :param stuck: Whether they stay held even where they reach into no holder.
        """
        self.incisions.pop(piece.body_name, None)
        for material in piece.materials():
            self.sections.pop((piece.body_name, material), None)
        carried = [
            adhesion
            for adhesion in self.adhesions
            if piece.body_name in (adhesion.held, adhesion.holder)
        ]
        for adhesion in carried:
            self.simulation.remove_adhesion(adhesion=adhesion)
            self.adhesions.remove(adhesion)
        self.simulation.remove_body(body_name=piece.body_name)
        for successor in successors:
            self.add_body(
                piece=successor,
                pose=pose,
                held=stuck or self.reaches_holder(piece=successor, pose=pose),
            )
        index = self.pieces.index(piece)
        self.pieces[index : index + 1] = successors
        for adhesion in carried:
            held = adhesion.held == piece.body_name
            other = self.piece_named(
                body_name=adhesion.holder if held else adhesion.held
            )
            others = frozenset(FruitMaterial) - adhesion.through
            for successor in successors:
                if self.touches(
                    first=successor.parts_of(materials=adhesion.through),
                    second=other.parts_of(materials=others),
                ) or self.touches(
                    first=successor.parts_of(materials=others),
                    second=other.parts_of(materials=adhesion.through),
                ):
                    names = (successor.body_name, other.body_name)
                    self.stick(
                        adhesion=adhesion.joining(
                            held=names[not held], holder=names[held]
                        )
                    )

    def add_body(self, *, piece: FruitPiece, pose: BodyPose, held: bool) -> None:
        """
        Add a body for a piece to :attr:`simulation`, showing its parts, its flesh
        brown where :attr:`bruises` reach it, and colliding through its convex shapes,
        which give under a press as :attr:`texture` makes them.

        :param piece: The piece.
        :param pose: Where the body goes.
        :param held: Whether the body is fixed there instead of free.
        """
        bruised = self.bruised_region(piece=piece)
        self.simulation.add_piece_body(
            body=PieceBody(
                name=piece.body_name,
                pose=pose,
                held=held,
                distribution=piece.mass_distribution(),
                parts=[
                    PaintedPart(
                        part=part,
                        surface=self.part_surface(
                            part=part,
                            bruised=(
                                bruised
                                if part.material == FruitMaterial.FLESH
                                else None
                            ),
                        ),
                    )
                    for part in piece.parts
                ],
                collision_surfaces=[
                    PartSurface.from_triangle_mesh(mesh=hull)
                    for hull in self.collision_shapes(piece=piece)
                ],
                texture=self.texture,
                bruised_flesh=(
                    None
                    if bruised is None
                    else self.bruised_flesh_surface(piece=piece, region=bruised)
                ),
            )
        )

    def collision_shapes(self, *, piece: FruitPiece) -> list[trimesh.Trimesh]:
        """
        :param piece: A piece of this fruit.
        :return: Convex shapes that together fill the parts of the piece that do not
            collide as they are, in the frame of the piece's body, and that stay out of
            the material of other pieces; those worked out ahead of the cut if they were.
        """
        prepared = self.prepared_collision_shapes.pop(piece.body_name, None)
        if prepared is not None:
            return prepared
        return self.geometry.collision_shapes(parts=piece.parts)

    def release(self, *, pieces: list[FruitPiece]) -> None:
        """
        Let held or gripped pieces move freely from where they are.

        :param pieces: Pieces of this fruit.
        """
        placed = {
            piece.body_name: self.pose_of(piece=piece)
            for piece in pieces
            if self.is_held(piece=piece)
        }
        self.simulation.release_bodies(body_names=list(placed))
        self.simulation.commit_changes(placed=placed)

    def hold(self, *, pieces: list[FruitPiece]) -> None:
        """
        Fix free pieces in place where they are, as when pushed onto a holder.

        :param pieces: Pieces of this fruit.
        """
        self.simulation.hold_bodies(body_names=[piece.body_name for piece in pieces])
        self.simulation.commit_changes(placed={})

    def grip(self, *, pieces: list[FruitPiece]) -> None:
        """
        Hold pieces where they are, as a hand does: from then on each moves only where
        its body is led, until it is released.

        :param pieces: Pieces of this fruit.
        """
        self.simulation.grip_bodies(body_names=[piece.body_name for piece in pieces])
        self.simulation.commit_changes(placed={})
