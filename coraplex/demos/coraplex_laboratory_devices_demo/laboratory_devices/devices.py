"""
The laboratory devices #174 to #185 of ``private_meshes`` the demo shows, each with
where its model lies and how the scene holds it.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

import mujoco

# %% how a device is set up


@dataclass(frozen=True)
class DeviceSetup:
    """
    Where a device's model lies among the laboratory models of ``private_meshes``, and
    how the scene holds the device.
    """

    model_folder: str
    """
    The folder of the device's model among the laboratory models.
    """

    model_file_name: str
    """
    The URDF in :attr:`model_folder` that describes the device.
    """

    holding_height: float
    """
    How high above the floor the model's origin is held, in metres: zero for a device
    that stands on the floor, more for a tool held upright as in a stand.
    """

    contents_holder: str | None
    """
    The link that holds the pieces the device's ``contents.json`` lists, each fixed in
    its pose; ``None`` for a device without contents.
    """

    loose_piece_file_name: str | None = None
    """
    A URDF in :attr:`model_folder` each piece is shown as instead of the one
    ``contents.json`` names, as a loose part welded into the holder whose links and
    joints carry the piece's name; ``None`` to fix the pieces in their places.
    """

    seated_pieces_touch: bool = True
    """
    Whether a loose piece touches other parts while its weld holds it in its holder. A
    rack's 96 tips would touch the rack and each other in some 2000 places and slow the
    simulation twenty-fold, so they touch nothing until the viewer releases their welds.
    """

    constraint_solver: mujoco.mjtSolver = mujoco.mjtSolver.mjSOL_NEWTON
    """
    The solver of the physics' constraints: Newton's method, or conjugate gradients for
    a rack's 96 welded tips, which they hold as well in a ninth of the time, building no
    matrix over the tips' 576 degrees of freedom. Conjugate gradients let a turning cap
    of the gantry autosampler blow its scene apart.
    """


# %% the devices


class LaboratoryDevice(DeviceSetup, Enum):
    """
    The laboratory devices #174 to #185, and the autosampler #185 again with the syringe
    #183 in its holder.
    """

    BOTTLE_TOP_DISPENSER = ("bottle_top_dispenser", "model.urdf", 0.0, None)
    LABORATORY_BOTTLE = ("laboratory_bottle", "model.urdf", 0.0, None)
    ADJUSTABLE_PIPETTE = ("adjustable_pipette", "model.urdf", 0.1, None)
    PIPETTE_TIP_RACK = (
        "pipette_tip_rack",
        "model.urdf",
        0.0,
        "pipette_tip_rack_body",
        "piece.urdf",
        False,
        mujoco.mjtSolver.mjSOL_CG,
    )
    REFILL_TIP_RACK = (
        "refill_tip_rack",
        "model.urdf",
        0.0,
        "refill_tip_rack_insert",
        "piece.urdf",
        False,
        mujoco.mjtSolver.mjSOL_CG,
    )
    TWIST_BUTTON_PIPETTE = ("twist_button_pipette", "model.urdf", 0.1, None)
    SAMPLE_CUP = ("sample_cup", "model.urdf", 0.0, None)
    DISPOSABLE_SYRINGE = ("disposable_syringe", "model.urdf", 0.05, None)
    SYRINGE_FILTER = ("syringe_filter", "model.urdf", 0.05, None)
    AUTOSAMPLER_SYRINGE = ("autosampler_syringe", "model.urdf", 0.05, None)
    BENCH_METER = ("bench_meter", "model.urdf", 0.0, None)
    GANTRY_AUTOSAMPLER = (
        "gantry_autosampler",
        "model.urdf",
        0.0,
        "gantry_autosampler_tray_front",
        "vial.urdf",
    )
    GANTRY_AUTOSAMPLER_WITH_SYRINGE = (
        "gantry_autosampler",
        "with_syringe.urdf",
        0.0,
        "gantry_autosampler_tray_front",
        "vial.urdf",
    )

    @property
    def command_line_name(self) -> str:
        """
        :return: The name the device is chosen by on the demo's command line.
        """
        return self._name_.lower()

    @classmethod
    def from_command_line_name(cls, *, name: str) -> LaboratoryDevice:
        """
        :param name: The name of a device, as :attr:`command_line_name` gives it.
        :return: The device of that name.
        """
        return cls[name.upper()]
