"""
A cuttable fruit's simulation in MuJoCo.

MuJoCo cannot change a body while it simulates, so changes edit the scene's
specification and compile it again.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from enum import StrEnum

import avocado_physics
import mujoco
import mujoco.viewer
import numpy as np
import trimesh
from typing_extensions import TYPE_CHECKING

from fruit.cutting import BodyPose, ContactPatch, FruitPart
from fruit.exceptions import (
    FruitPartNotFound,
    TooManyWaysOfPassing,
    UnstableSimulation,
)
from fruit.fruit_material import FruitMaterial
from fruit.simulation import (
    Frame,
    FruitSimulation,
    PaintedPart,
    PieceBody,
    SimulationViewer,
    Wrench,
)

if TYPE_CHECKING:
    from fruit.adhesion import Adhesion
    from fruit.appearance import FruitLook
    from fruit.texture import FruitTexture

# %% names


class ShownTissue(StrEnum):
    """
    Tissue a piece's body shows besides its parts; the value ends the name of the geom
    showing it and of the material drawing it.
    """

    BRUISE = "bruise"


# %% the simulation


@dataclass(kw_only=True)
class MuJoCoFruitSimulation(FruitSimulation):
    """
    A fruit in a MuJoCo scene.

    The geom named after the fruit's body and a :class:`FruitMaterial` is the part of that material; the fruit's other geoms are
    the convex shapes it collides through.

    .. warning:: Every :meth:`commit_changes` replaces :attr:`model` and :attr:`data`.
    """

    spec: mujoco.MjSpec
    """
    The scene; :attr:`model` was compiled from it.
    """

    model: mujoco.MjModel
    """
    The compiled scene.
    """

    data: mujoco.MjData
    """
    The simulation state of :attr:`model`.
    """

    contact_impedance: float = 0.9
    """
    Share of a light press a contact resists at once; the rest as it sinks in.
    """

    crushed_impedance: float = 0.99
    """
    Share of a press a contact resists at once beyond the standard press's depth.
    """

    softness_weight: float = 1000.0
    """
    How much the fruit's contact time constant and impedance outweigh those of what it
    touches where MuJoCo mixes the two, as its ``solmix``; high, so the fruit's govern.
    """

    fastest_contact_steps: int = 2
    """
    Fewest simulation steps a contact takes, the least MuJoCo keeps stable.
    """

    collision_class: str = field(init=False, default="")
    """
    The name of the default class of the convex shapes the fruit's pieces collide
    through, once :meth:`fruit_parts` has read the fruit.
    """

    meshes: dict[str, list[str]] = field(init=False, default_factory=dict)
    """
    The names of the meshes of each piece's body, by the body's name.
    """

    centres: dict[str, np.ndarray] = field(init=False, default_factory=dict)
    """
    The centre of mass of each piece's body in the piece's frame, by the body's name:

    where MuJoCo's body has its frame, so that its free joint turns about it.
    """

    kept_poses: dict[str, BodyPose] = field(init=False, default_factory=dict)
    """
    Where each held or gripped body is kept, by the body's name: it keeps its free
    joint, but every step puts it there, at rest, until it is released.
    """

    structure_changed: bool = field(init=False, default=False)
    """
    Whether :attr:`spec` has changed since :attr:`model` was compiled from it.
    """

    fruit_touching_geoms: dict[str, list[str]] = field(default_factory=dict)
    """
    The names of the geoms of each led body that touch the fruit's pieces though nothing
    else, by the body's name.
    """

    passing: dict[str, frozenset[str]] = field(init=False, default_factory=dict)
    """
    The names of the pieces' bodies each led body passes through, by its name, as
    :meth:`let_bodies_pass` last gave them.
    """

    passing_bit_count: int = 30
    """
    How many bits of a geom's contact type and affinity tell apart the sets of pieces
    led bodies pass through; the lowest bit, below them, is for every other contact.
    """

    def __post_init__(self) -> None:
        """
        Bring the state's positions in line with the scene.
        """
        mujoco.mj_forward(self.model, self.data)

    # %% time

    @property
    def time_step(self) -> float:
        return float(self.model.opt.timestep)

    @property
    def time(self) -> float:
        return float(self.data.time)

    def step(self) -> None:
        """
        See :meth:`FruitSimulation.step`; afterwards the bodies' poses and velocities
        are those of the new state.
        """
        step_end = self.time + self.time_step
        self.put_kept_bodies()
        mujoco.mj_step(self.model, self.data)
        self.put_kept_bodies()
        diverged = (
            mujoco.mjtWarning.mjWARN_BADQPOS,
            mujoco.mjtWarning.mjWARN_BADQVEL,
            mujoco.mjtWarning.mjWARN_BADQACC,
        )
        if any(self.data.warning[warning].number for warning in diverged):
            raise UnstableSimulation(simulation_time=step_end)
        mujoco.mj_kinematics(self.model, self.data)
        mujoco.mj_comPos(self.model, self.data)
        mujoco.mj_comVel(self.model, self.data)

    def put_kept_bodies(self) -> None:
        """
        Put every held or gripped body where it is kept, at rest.
        """
        for body_name, pose in self.kept_poses.items():
            self.put_free_body(body_name=body_name, pose=pose)

    # %% the whole fruit

    def fruit_parts(self, *, body_name: str) -> list[FruitPart]:
        """
        Read the fruit's parts and remember the class of its convex shapes and the
        meshes of its body; see :meth:`FruitSimulation.fruit_parts`.
        """
        body = self.spec.body(body_name)
        if body is None:
            raise FruitPartNotFound(part_name=body_name)
        part_names = {f"{body_name}_{material}": material for material in FruitMaterial}
        parts, mesh_names, collision_classes = [], set(), []
        for geom in body.geoms:
            mesh_names.add(geom.meshname)
            if geom.name not in part_names:
                collision_classes.append(geom.classname.name)
                continue
            geom_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_GEOM, geom.name)
            parts.append(
                FruitPart(
                    material=part_names[geom.name],
                    solid=FruitPart.solid_of(
                        mesh=self.mesh_in_body_frame(geom_id=geom_id)
                    ),
                    geom_class=geom.classname.name,
                    density=geom.classname.geom.density,
                    collides_as_is=bool(self.model.geom_contype[geom_id]),
                )
            )
        if not (parts and collision_classes):
            raise FruitPartNotFound(part_name=f"{body_name}_{FruitMaterial.FLESH}")
        self.collision_class = collision_classes[0]
        self.meshes[body_name] = sorted(mesh_names)
        self.set_passing_contacts()
        return parts

    def paint_fruit(
        self, *, body_name: str, look: FruitLook, parts: list[PaintedPart]
    ) -> None:
        """
        Add a material drawing bruised flesh besides; see
        :meth:`FruitSimulation.paint_fruit`.
        """
        bruise_material = self.spec.add_material(
            name=self.bruise_material_name(parts=parts)
        )
        look.add_textures(
            spec=self.spec,
            material_names={
                painted.part.material: self.spec.find_default(
                    painted.part.geom_class
                ).geom.material
                for painted in parts
            },
            bruise_material_name=bruise_material.name,
        )
        surfaces = {
            f"{body_name}_{painted.part.material}": painted.surface for painted in parts
        }
        for geom in self.spec.body(body_name).geoms:
            if geom.name not in surfaces:
                continue
            unpainted = self.spec.mesh(geom.meshname)
            inertia = unpainted.inertia
            self.spec.delete(unpainted)
            painted = surfaces[geom.name].add_mesh(spec=self.spec, name=geom.meshname)
            painted.inertia = inertia
        self.model, self.data = self.spec.recompile(self.model, self.data)
        self.set_passing_contacts()
        mujoco.mj_forward(self.model, self.data)

    def bruise_material_name(self, *, parts: list[PaintedPart]) -> str:
        """
        :param parts: The parts of a piece of the fruit, its flesh among them.
        :return: The name of the scene's material drawing the fruit's bruised flesh.
        """
        flesh = next(
            painted.part
            for painted in parts
            if painted.part.material == FruitMaterial.FLESH
        )
        return (
            f"{self.spec.find_default(flesh.geom_class).geom.material}_"
            f"{ShownTissue.BRUISE}"
        )

    def soften_fruit(
        self, *, body_name: str, mass: float, texture: FruitTexture
    ) -> None:
        """
        Set the time constant and impedance of the contacts of the fruit's convex shapes
        and of their default class, outweighing those of what they touch by
        :attr:`softness_weight`; see :meth:`FruitSimulation.soften_fruit`.
        """
        time_constant = self.contact_time_constant(mass=mass, texture=texture)
        geoms = [self.spec.find_default(self.collision_class).geom] + [
            geom
            for geom in self.spec.body(body_name).geoms
            if geom.classname.name == self.collision_class
        ]
        for geom in geoms:
            geom.solref = [time_constant, 1.0]
            geom.solmix = self.softness_weight
            geom.solimp[:3] = [
                self.contact_impedance,
                self.crushed_impedance,
                texture.texture.press_depth,
            ]
        self.model, self.data = self.spec.recompile(self.model, self.data)
        self.set_passing_contacts()
        mujoco.mj_forward(self.model, self.data)

    def contact_time_constant(self, *, mass: float, texture: FruitTexture) -> float:
        """
        :param mass: The mass of a body of the fruit, in kilograms.
        :param texture: How firm the fruit is.
        :return: How fast in seconds the contacts of the body's convex shapes push it
            back out, so that a steady press sinks into it as far per newton as the
            standard press does into the whole fruit, however light the body; no faster
            than :attr:`fastest_contact_steps` allow.
        """
        return float(
            avocado_physics.contact_time_constant(
                mass=mass,
                firmness=texture.firmness,
                press_depth=texture.texture.press_depth,
                impedance=self.contact_impedance,
                shortest=self.fastest_contact_steps * self.time_step,
            )
        )

    @property
    def sliding_friction(self) -> float:
        return float(self.spec.find_default(self.collision_class).geom.friction[0])

    def part_colour(self, *, part: FruitPart) -> np.ndarray:
        material = self.spec.find_default(part.geom_class).geom.material
        return np.array(self.spec.material(material).rgba, dtype=float)

    def collision_meshes(self, *, body_name: str) -> list[trimesh.Trimesh]:
        body_id = self.body_id(body_name=body_name)
        first_geom = self.model.body_geomadr[body_id]
        return [
            self.mesh_in_body_frame(geom_id=geom_id)
            for geom_id in range(
                first_geom, first_geom + self.model.body_geomnum[body_id]
            )
            if self.model.geom_contype[geom_id] or self.model.geom_conaffinity[geom_id]
        ]

    def mesh_in_body_frame(self, *, geom_id: int) -> trimesh.Trimesh:
        """
        :param geom_id: The id of a mesh geom of :attr:`model`.
        :return: The geom's mesh in the frame of its body, as :meth:`body_pose` gives it.
        """
        model = self.model
        mesh_id = model.geom_dataid[geom_id]
        vertices = model.mesh_vert[model.mesh_vertadr[mesh_id] :][
            : model.mesh_vertnum[mesh_id]
        ]
        faces = model.mesh_face[model.mesh_faceadr[mesh_id] :][
            : model.mesh_facenum[mesh_id]
        ]
        rotation = np.zeros(9)
        mujoco.mju_quat2Mat(rotation, model.geom_quat[geom_id])
        body_name = mujoco.mj_id2name(
            model, mujoco.mjtObj.mjOBJ_BODY, model.geom_bodyid[geom_id]
        )
        return trimesh.Trimesh(
            vertices @ rotation.reshape(3, 3).T
            + model.geom_pos[geom_id]
            + self.body_frame_offset(body_name=body_name),
            faces,
        )

    # %% bodies

    def body_frame_offset(self, *, body_name: str) -> np.ndarray:
        """
        :param body_name: The name of a body.
        :return: Where MuJoCo's body has its frame, in the frame :meth:`body_pose`
            gives; zero for a body that is no piece.
        """
        return self.centres.get(body_name, np.zeros(3))

    def frame_shift(self, *, body_name: str, quaternion: np.ndarray) -> np.ndarray:
        """
        :param body_name: The name of a body.
        :param quaternion: The orientation of its frame.
        :return: The vector from its frame, as :meth:`body_pose` gives it, to MuJoCo's
            body frame, in the world's axes.
        """
        rotation = np.zeros(9)
        mujoco.mju_quat2Mat(rotation, quaternion)
        return rotation.reshape(3, 3) @ self.body_frame_offset(body_name=body_name)

    def body_id(self, *, body_name: str) -> int:
        """
        :param body_name: The name of a body.
        :return: Its id in :attr:`model`; -1 if it has none.
        """
        return mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_BODY, body_name)

    def body_pose(self, *, body_name: str) -> BodyPose:
        """
        See :meth:`FruitSimulation.body_pose`; the velocity is that of the body's free
        joint.
        """
        body_id = self.body_id(body_name=body_name)
        first_dof = self.model.body_dofadr[body_id]
        quaternion = self.data.xquat[body_id].copy()
        shift = self.frame_shift(body_name=body_name, quaternion=quaternion)
        velocity = np.zeros(6)
        if (
            self.moves_freely(body_name=body_name)
            and self.model.body_dofnum[body_id] == 6
        ):
            velocity = self.data.qvel[first_dof : first_dof + 6].copy()
            turning = self.data.xmat[body_id].reshape(3, 3) @ velocity[3:]
            velocity[:3] -= np.cross(turning, shift)
        return BodyPose(
            position=self.data.xpos[body_id] - shift,
            quaternion=quaternion,
            velocity=velocity,
        )

    def centre_of_mass(self, *, body_name: str) -> np.ndarray:
        return self.data.xipos[self.body_id(body_name=body_name)].copy()

    def moves_freely(self, *, body_name: str) -> bool:
        return (
            bool(self.model.body_dofnum[self.body_id(body_name=body_name)] > 0)
            and body_name not in self.kept_poses
        )

    def body_mass(self, *, body_name: str) -> float:
        return float(self.model.body_mass[self.body_id(body_name=body_name)])

    def body_inertia(self, *, body_name: str) -> np.ndarray:
        body_id = self.body_id(body_name=body_name)
        axes = self.data.ximat[body_id].reshape(3, 3)
        return axes @ np.diag(self.model.body_inertia[body_id]) @ axes.T

    def point_velocity(self, *, body_name: str, point: np.ndarray) -> np.ndarray:
        body_id = self.body_id(body_name=body_name)
        velocity = np.zeros(6)
        mujoco.mj_objectVelocity(
            self.model, self.data, mujoco.mjtObj.mjOBJ_BODY, body_id, velocity, 0
        )
        return velocity[3:] + np.cross(velocity[:3], point - self.data.xipos[body_id])

    def site_frame(self, *, site_name: str) -> Frame:
        site_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_SITE, site_name)
        if site_id < 0:
            raise FruitPartNotFound(part_name=site_name)
        return Frame(
            position=self.data.site_xpos[site_id].copy(),
            axes=self.data.site_xmat[site_id].reshape(3, 3).copy(),
        )

    def mocap_id(self, *, body_name: str) -> int:
        """
        :param body_name: The name of a body led by hand.
        :return: Its index among the mocap bodies.
        """
        return int(self.model.body_mocapid[self.body_id(body_name=body_name)])

    def led_body_pose(self, *, body_name: str) -> BodyPose:
        if body_name in self.kept_poses:
            kept = self.kept_poses[body_name]
            return BodyPose(
                position=kept.position.copy(),
                quaternion=kept.quaternion.copy(),
                velocity=np.zeros(6),
            )
        mocap_id = self.mocap_id(body_name=body_name)
        quaternion = self.data.mocap_quat[mocap_id].copy()
        return BodyPose(
            position=self.data.mocap_pos[mocap_id]
            - self.frame_shift(body_name=body_name, quaternion=quaternion),
            quaternion=quaternion,
            velocity=np.zeros(6),
        )

    def move_led_body(
        self, *, body_name: str, position: np.ndarray, quaternion: np.ndarray
    ) -> None:
        if body_name in self.kept_poses:
            self.kept_poses[body_name] = BodyPose(
                position=np.array(position, dtype=float),
                quaternion=np.array(quaternion, dtype=float),
                velocity=np.zeros(6),
            )
            return
        mocap_id = self.mocap_id(body_name=body_name)
        self.data.mocap_pos[mocap_id] = position + self.frame_shift(
            body_name=body_name, quaternion=quaternion
        )
        self.data.mocap_quat[mocap_id] = quaternion

    def put_free_body(self, *, body_name: str, pose: BodyPose) -> None:
        joint_id = self.model.body_jntadr[self.body_id(body_name=body_name)]
        first_position = self.model.jnt_qposadr[joint_id]
        first_dof = self.model.jnt_dofadr[joint_id]
        shift = self.frame_shift(body_name=body_name, quaternion=pose.quaternion)
        turning = pose.rotation() @ pose.velocity[3:]
        self.data.qpos[first_position : first_position + 3] = pose.position + shift
        self.data.qpos[first_position + 3 : first_position + 7] = pose.quaternion
        self.data.qvel[first_dof : first_dof + 3] = pose.velocity[:3] + np.cross(
            turning, shift
        )
        self.data.qvel[first_dof + 3 : first_dof + 6] = pose.velocity[3:]

    def apply_wrench(
        self, *, body_name: str, force: np.ndarray, torque: np.ndarray
    ) -> None:
        body_id = self.body_id(body_name=body_name)
        self.data.xfrc_applied[body_id, :3] += force
        self.data.xfrc_applied[body_id, 3:] += torque

    def clear_wrench(self, *, body_name: str) -> None:
        body_id = self.body_id(body_name=body_name)
        if body_id >= 0:
            self.data.xfrc_applied[body_id] = 0.0

    def contact_patches(self, *, ignored_bodies: frozenset[str]) -> list[ContactPatch]:
        """
        See :meth:`FruitSimulation.contact_patches`; one patch per pair of geoms,
        however many contacts MuJoCo reports between them.
        """
        patches: dict[tuple[int, int], ContactPatch] = {}
        force = np.zeros(6)
        for contact_id in range(self.data.ncon):
            contact = self.data.contact[contact_id]
            geoms = tuple(sorted(int(geom_id) for geom_id in contact.geom))
            body_names = frozenset(
                mujoco.mj_id2name(
                    self.model,
                    mujoco.mjtObj.mjOBJ_BODY,
                    self.model.geom_bodyid[geom_id],
                )
                for geom_id in geoms
            )
            if body_names <= ignored_bodies:
                continue
            mujoco.mj_contactForce(self.model, self.data, contact_id, force)
            if force[0] <= 0:
                continue
            if geoms not in patches:
                patches[geoms] = ContactPatch(body_names=body_names)
            patches[geoms].add_contact(force=float(force[0]), position=contact.pos)
        return list(patches.values())

    # %% tools passing through pieces

    @property
    def fruit_touching_bodies(self) -> frozenset[str]:
        return frozenset(self.fruit_touching_geoms)

    def let_bodies_pass(self, *, passing: dict[str, frozenset[str]]) -> None:
        self.passing = dict(passing)
        self.set_passing_contacts()

    def set_passing_contacts(self) -> None:
        """
        Set the contacts in :attr:`model` so each led body touching the fruit passes
        through the pieces :attr:`passing` gives it and touches every other piece, its
        geoms and the pieces' contact bits set as MuJoCo filters contacts by them.

        :raises TooManyWaysOfPassing: If more sets are passed through than
            :attr:`passing_bit_count` tells apart.
        """
        if not self.fruit_touching_geoms:
            return
        passed = sorted(
            {
                self.passing.get(body_name, frozenset())
                for body_name in self.fruit_touching_geoms
            },
            key=sorted,
        )
        if len(passed) > self.passing_bit_count:
            raise TooManyWaysOfPassing(
                set_count=len(passed), limit=self.passing_bit_count
            )
        bits = {pieces: 2 << number for number, pieces in enumerate(passed)}
        model = self.model
        for body_name, geom_names in self.fruit_touching_geoms.items():
            bit = bits[self.passing.get(body_name, frozenset())]
            for geom_name in geom_names:
                geom = model.geom(geom_name).id
                model.geom_contype[geom] = bit
                model.geom_conaffinity[geom] = 0
                model.body_contype[model.geom_bodyid[geom]] = bit
        for body_name in self.meshes:
            affinity = 1 + sum(
                bit for pieces, bit in bits.items() if body_name not in pieces
            )
            for geom in self.colliding_geoms(body_name=body_name):
                model.geom_conaffinity[geom] = affinity
                model.body_conaffinity[model.geom_bodyid[geom]] = affinity

    def colliding_geoms(self, *, body_name: str) -> list[int]:
        """
        :param body_name: The name of a body.
        :return: The ids of its geoms that touch other geoms; none if it is gone.
        """
        body = self.body_id(body_name=body_name)
        if body < 0:
            return []
        first = self.model.body_geomadr[body]
        return [
            geom
            for geom in range(first, first + self.model.body_geomnum[body])
            if self.model.geom_contype[geom]
        ]

    def bodies_reached_into(
        self, *, body_name: str, body_names: frozenset[str]
    ) -> frozenset[str]:
        model, data = self.model, self.data
        tool_geoms = [
            model.geom(geom_name).id
            for geom_name in self.fruit_touching_geoms.get(body_name, [])
        ]
        return frozenset(
            name
            for name in body_names
            if any(
                np.linalg.norm(data.geom_xpos[tool] - data.geom_xpos[geom])
                < model.geom_rbound[tool] + model.geom_rbound[geom]
                and mujoco.mj_geomDistance(model, data, tool, geom, 0.0, None) < 0.0
                for tool in tool_geoms
                for geom in self.colliding_geoms(body_name=name)
            )
        )

    # %% changing the bodies

    def add_piece_body(self, *, body: PieceBody) -> None:
        """
        Add a body with a mesh geom for each part, for each convex shape and for its
        bruised flesh, which collides with nothing; see
        :meth:`FruitSimulation.add_piece_body`.
        """
        distribution = body.distribution
        inertia = distribution.inertia
        self.centres[body.name] = np.asarray(distribution.centre, dtype=float)
        added = self.spec.worldbody.add_body(
            name=body.name,
            pos=body.pose.position
            + self.frame_shift(body_name=body.name, quaternion=body.pose.quaternion),
            quat=body.pose.quaternion,
            mass=distribution.mass,
            ipos=np.zeros(3),
            fullinertia=[
                inertia[0, 0],
                inertia[1, 1],
                inertia[2, 2],
                inertia[0, 1],
                inertia[0, 2],
                inertia[1, 2],
            ],
            explicitinertial=True,
        )
        added.add_freejoint(name=f"{body.name}_free")
        if body.held:
            self.kept_poses[body.name] = BodyPose(
                position=np.array(body.pose.position, dtype=float),
                quaternion=np.array(body.pose.quaternion, dtype=float),
                velocity=np.zeros(6),
            )
        self.structure_changed = True
        surfaces = [
            (
                f"{body.name}_{painted.part.material}",
                painted.part.geom_class,
                painted.surface,
            )
            for painted in body.parts
        ]
        surfaces.extend(
            (f"{body.name}_collision_{number}", self.collision_class, surface)
            for number, surface in enumerate(body.collision_surfaces)
        )
        self.meshes[body.name] = []
        for name, geom_class, surface in surfaces:
            surface.add_mesh(spec=self.spec, name=name)
            self.meshes[body.name].append(name)
            added.add_geom(
                self.spec.find_default(geom_class),
                name=name,
                type=mujoco.mjtGeom.mjGEOM_MESH,
                meshname=name,
                pos=-self.centres[body.name],
            )
        if body.bruised_flesh is not None:
            name = f"{body.name}_{ShownTissue.BRUISE}"
            body.bruised_flesh.add_mesh(spec=self.spec, name=name)
            self.meshes[body.name].append(name)
            flesh_class = next(
                painted.part.geom_class
                for painted in body.parts
                if painted.part.material == FruitMaterial.FLESH
            )
            added.add_geom(
                self.spec.find_default(flesh_class),
                name=name,
                type=mujoco.mjtGeom.mjGEOM_MESH,
                meshname=name,
                material=self.bruise_material_name(parts=body.parts),
                contype=0,
                conaffinity=0,
                pos=-self.centres[body.name],
            )
        if body.texture is None:
            return
        time_constant = self.contact_time_constant(
            mass=distribution.mass, texture=body.texture
        )
        for geom in added.geoms:
            if geom.classname.name == self.collision_class:
                geom.solref = [time_constant, 1.0]

    def remove_body(self, *, body_name: str) -> None:
        self.spec.delete(self.spec.body(body_name))
        self.structure_changed = True
        self.centres.pop(body_name, None)
        self.kept_poses.pop(body_name, None)
        for mesh_name in self.meshes.pop(body_name, []):
            self.spec.delete(self.spec.mesh(mesh_name))

    def hold_bodies(self, *, body_names: list[str]) -> None:
        for body_name in body_names:
            if not self.moves_freely(body_name=body_name):
                continue
            pose = self.body_pose(body_name=body_name)
            pose.velocity = np.zeros(6)
            self.kept_poses[body_name] = pose
            self.put_free_body(body_name=body_name, pose=pose)

    def grip_bodies(self, *, body_names: list[str]) -> None:
        self.hold_bodies(body_names=body_names)

    def release_bodies(self, *, body_names: list[str]) -> None:
        for body_name in body_names:
            self.kept_poses.pop(body_name, None)

    def add_adhesion(self, *, adhesion: Adhesion) -> None:
        self.structure_changed = True
        weld = [
            *(adhesion.anchor - self.body_frame_offset(body_name=adhesion.holder)),
            *(adhesion.anchor - self.body_frame_offset(body_name=adhesion.held)),
            1.0,
            0.0,
            0.0,
            0.0,
            1.0,
        ]
        self.spec.add_equality(
            type=mujoco.mjtEq.mjEQ_WELD,
            objtype=mujoco.mjtObj.mjOBJ_BODY,
            name=adhesion.name,
            name1=adhesion.held,
            name2=adhesion.holder,
            data=np.pad(weld, (0, mujoco.mjNEQDATA - len(weld))),
            solref=[adhesion.time_constant, 1.0],
        )
        self.spec.add_exclude(
            name=adhesion.name, bodyname1=adhesion.held, bodyname2=adhesion.holder
        )

    def remove_adhesion(self, *, adhesion: Adhesion) -> None:
        weld_id = mujoco.mj_name2id(
            self.model, mujoco.mjtObj.mjOBJ_EQUALITY, adhesion.name
        )
        if weld_id >= 0:
            self.data.eq_active[weld_id] = False
        self.spec.delete(self.spec.equality(adhesion.name))
        self.spec.delete(self.spec.exclude(adhesion.name))
        self.structure_changed = True

    def adhesion_load(self, *, adhesion: Adhesion) -> Wrench:
        weld_id = mujoco.mj_name2id(
            self.model, mujoco.mjtObj.mjOBJ_EQUALITY, adhesion.name
        )
        data = self.data
        rows = (data.efc_type[: data.nefc] == mujoco.mjtConstraint.mjCNSTR_EQUALITY) & (
            data.efc_id[: data.nefc] == weld_id
        )
        load = np.zeros(6)
        forces = data.efc_force[: data.nefc][rows]
        load[: len(forces)] = forces
        return Wrench(force=load[:3], torque=load[3:])

    def add_hinge(
        self,
        *,
        first: str,
        second: str,
        anchors: list[np.ndarray],
        time_constant: float,
    ) -> None:
        """
        Join the bodies by one connect equality per anchor; see
        :meth:`FruitSimulation.add_hinge`.
        """
        for anchor in anchors:
            self.spec.add_equality(
                type=mujoco.mjtEq.mjEQ_CONNECT,
                objtype=mujoco.mjtObj.mjOBJ_BODY,
                name1=first,
                name2=second,
                data=np.pad(
                    [
                        *(anchor - self.body_frame_offset(body_name=first)),
                        *(anchor - self.body_frame_offset(body_name=second)),
                    ],
                    (0, mujoco.mjNEQDATA - 6),
                ),
                solref=[time_constant, 1.0],
            )
        self.spec.add_exclude(bodyname1=first, bodyname2=second)
        self.structure_changed = True

    def hinge_anchors(self, *, first: str, second: str) -> list[np.ndarray]:
        model = self.model
        body_ids = (self.body_id(body_name=first), self.body_id(body_name=second))
        return [
            model.eq_data[equality][:3] + self.body_frame_offset(body_name=first)
            for equality in range(model.neq)
            if model.eq_type[equality] == mujoco.mjtEq.mjEQ_CONNECT
            and (model.eq_obj1id[equality], model.eq_obj2id[equality]) == body_ids
        ]

    def commit_changes(self, *, placed: dict[str, BodyPose]) -> None:
        """
        Compile :attr:`spec`, if it has changed, into a new :attr:`model` and
        :attr:`data` that carry on from the old state; see
        :meth:`FruitSimulation.commit_changes`.
        """
        if self.structure_changed:
            self.model, self.data = self.spec.recompile(self.model, self.data)
            self.set_passing_contacts()
            self.data.eq_active[:] = self.model.eq_active0
            self.structure_changed = False
        self.put_kept_bodies()
        for body_name, pose in placed.items():
            if self.moves_freely(body_name=body_name):
                self.put_free_body(body_name=body_name, pose=pose)
        mujoco.mj_forward(self.model, self.data)

    def open_viewer(self, *, camera_target: np.ndarray) -> MuJoCoViewer:
        return MuJoCoViewer(simulation=self, camera_target=camera_target)


# %% the viewer


@dataclass(kw_only=True)
class MuJoCoViewer(SimulationViewer):
    """
    MuJoCo's passive viewer, showing a fruit's simulation.

    .. warning:: Only one may be open at a time: a second one crashes the process.
    """

    simulation: MuJoCoFruitSimulation
    """
    The simulation shown.
    """

    camera_target: np.ndarray
    """
    The point the camera looks at, in metres.
    """

    camera_distance: float = 0.6
    """
    Distance of the camera from :attr:`camera_target`, in metres.
    """

    camera_azimuth: float = 120.0
    """
    Direction the camera looks from, about the vertical, in degrees.
    """

    camera_elevation: float = -30.0
    """
    Angle the camera looks down at, in degrees.
    """

    poll_interval: float = 0.01
    """
    Time between checks whether a closed window is gone, in seconds.
    """

    handle: mujoco.viewer.Handle = field(init=False)
    """
    The viewer's window.
    """

    shown_model: mujoco.MjModel = field(init=False)
    """
    The model the window shows.
    """

    model_sent_whole: mujoco.MjModel | None = field(init=False, default=None)
    """
    The model a drawing last sent the window whole; the drawings after it send the
    simulation's state alone while the window shows that model.
    """

    def __post_init__(self) -> None:
        """
        Open the window and point the camera at :attr:`camera_target`.
        """
        self.handle = mujoco.viewer.launch_passive(
            self.simulation.model, self.simulation.data
        )
        self.shown_model = self.simulation.model
        self.handle.cam.lookat = self.camera_target
        self.handle.cam.distance = self.camera_distance
        self.handle.cam.azimuth = self.camera_azimuth
        self.handle.cam.elevation = self.camera_elevation

    def is_open(self) -> bool:
        return self.handle.is_running()

    def show_changes(self) -> None:
        if not self.is_open() or self.shown_model is self.simulation.model:
            return
        self.handle._sim().load(self.simulation.model, self.simulation.data, "")
        self.shown_model = self.simulation.model

    def draw(self) -> None:
        self.handle.sync(state_only=self.model_sent_whole is self.shown_model)
        self.model_sent_whole = self.shown_model

    def close(self) -> None:
        """
        Close the window and wait until it is gone, as Python exiting while it still
        draws crashes the process.
        """
        self.handle.close()
        while self.handle._sim() is not None:
            time.sleep(self.poll_interval)
