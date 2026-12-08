"""
The demonstrations with the solid avocado, to be chosen by name.
"""

from __future__ import annotations

from enum import StrEnum

from demos.cutting_demo import AvocadoCuttingDemonstration
from demos.mujoco_studio import MuJoCoStudio
from demos.scooping_demo import AvocadoScoopingDemonstration
from demos.skin_peeling_demo import SkinPeelingDemonstration
from integrations.fruit_world import FruitWorld
from demos.slicing_demo import AvocadoSlicingDemonstration
from demos.solid_avocado_demonstration import SolidAvocadoDemonstration
from demos.studio import Studio
from demos.tracy_cutting_demo import TracyCuttingDemonstration

# %% the demonstrations


class Demonstration(StrEnum):
    """
    The demonstrations with the solid avocado.
    """

    CUTTING = "cutting"
    PEELING = "peeling"
    SLICING = "slicing"
    SCOOPING = "scooping"
    TRACY_CUTTING = "tracy_cutting"

    def create(
        self,
        *,
        headless: bool,
        playback_speed: float = 1.0,
        pit_seed: int | None,
        firmness: float | None = None,
        fruit_world: FruitWorld | None = None,
        paced: bool = False,
        studio: Studio | None = None,
        prepares_cuts: bool = False,
    ) -> SolidAvocadoDemonstration:
        """
        :param headless: Whether to run without a viewer.
        :param playback_speed: Simulated seconds shown per second in the viewer.
        :param pit_seed: The seed of the avocado's random pit; None draws one.
        :param firmness: How firm the avocado is, in newtons; None draws a firmness
            from the seed.
        :param fruit_world: The world the pieces are kept in; None for a world of the
            pieces alone.
        :param paced: Whether a run without a viewer keeps to the playback speed too.
        :param studio: Builds the scene in the simulator to run in; None for MuJoCo.
        :param prepares_cuts: Whether begun cuts are worked out in another process while
            the blade goes on.
        :return: The demonstration, set up but not run yet.
        """
        match self:
            case Demonstration.CUTTING:
                demonstration_type = AvocadoCuttingDemonstration
            case Demonstration.PEELING:
                demonstration_type = SkinPeelingDemonstration
            case Demonstration.SLICING:
                demonstration_type = AvocadoSlicingDemonstration
            case Demonstration.SCOOPING:
                demonstration_type = AvocadoScoopingDemonstration
            case Demonstration.TRACY_CUTTING:
                demonstration_type = TracyCuttingDemonstration
        return demonstration_type(
            headless=headless,
            playback_speed=playback_speed,
            pit_seed=pit_seed,
            firmness=firmness,
            fruit_world=FruitWorld() if fruit_world is None else fruit_world,
            paced=paced,
            studio=MuJoCoStudio() if studio is None else studio,
            prepares_cuts=prepares_cuts,
        )
