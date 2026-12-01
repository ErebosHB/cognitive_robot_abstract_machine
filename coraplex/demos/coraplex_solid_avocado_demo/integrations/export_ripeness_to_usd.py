"""
Writes a whole avocado at each stage of ripeness, side by side, to a USD file that Isaac
Sim can open: each painted as it looks at its ripeness and as soft as it is.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path

from demos.cutting_demo import AvocadoCuttingDemonstration
from fruit.texture import AvocadoTexture
from pxr import Gf, Sdf, Usd, UsdGeom
from semantic_digital_twin.semantic_annotations.qualities.quality import RipenessStage

from integrations.fruit_stage import FruitStage, StagePath
from integrations.fruit_world import FruitWorld

# %% the lineup


@dataclass(kw_only=True)
class RipenessLineup:
    """
    A whole avocado as firm as the middle of each stage of ripeness, at rest on its
    side, in a row from unripe to overripe on one floor.

    All grow from one seed, so only their ripeness tells them apart.
    """

    pit_seed: int = 0
    """
    The seed of every avocado's random pit and of how it looks.
    """

    texture: AvocadoTexture = field(default_factory=AvocadoTexture)
    """
    How an avocado's texture follows its ripeness.
    """

    spacing: float = 0.1
    """
    How far apart the middles of neighbouring avocados lie, in metres.
    """

    def write(self, *, path: Path) -> None:
        """
        Write each avocado, at rest on the cutting board, as a stage of its own into a
        folder named after the lineup's file next to it, and the lineup to that file:
        each avocado's stage under a prim named after its stage of ripeness, moved along
        the y axis, without its own floor, light and physics scene.

        :param path: The lineup's file; its extension, such as ``.usda`` or ``.usd``,
            chooses the format of every stage.
        """
        folder = path.parent / path.stem
        folder.mkdir(parents=True, exist_ok=True)
        avocados = {}
        for stage in RipenessStage:
            demonstration = AvocadoCuttingDemonstration(
                headless=True,
                pit_seed=self.pit_seed,
                texture=self.texture,
                firmness=self.texture.firmness(ripeness=stage.value.center()),
            )
            demonstration.simulate(duration=demonstration.rest_duration)
            demonstration.update_fruit_world()
            avocados[stage] = FruitStage(
                fruit_world=demonstration.fruit_world,
                fruit=demonstration.fruit,
                floor_height=demonstration.board_size[2],
            )
        [floor_height] = {avocado.floor_height for avocado in avocados.values()}
        FruitStage(fruit_world=FruitWorld(), floor_height=floor_height).write(path=path)
        lineup = Usd.Stage.Open(str(path))
        middle = (len(avocados) - 1) / 2
        for number, (stage, avocado) in enumerate(avocados.items()):
            name = stage.name.lower()
            file = folder / f"{name}{path.suffix}"
            avocado.write(path=file)
            prim = UsdGeom.Xform.Define(lineup, f"{StagePath.WORLD}/{name}")
            prim.GetPrim().GetReferences().AddReference(f"./{folder.name}/{file.name}")
            prim.AddTranslateOp().Set(
                Gf.Vec3d(0.0, (number - middle) * self.spacing, 0.0)
            )
            for scenery in (
                StagePath.PHYSICS,
                StagePath.FLOOR,
                StagePath.SKY,
                StagePath.SUN,
            ):
                lineup.GetPrimAtPath(
                    Sdf.Path(scenery).ReplacePrefix(
                        Sdf.Path(StagePath.WORLD), prim.GetPath()
                    )
                ).SetActive(False)
        lineup.Save()


# %% entry point


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Write a whole avocado at each stage of ripeness, side by side, "
        "to USD."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("avocado_ripeness.usda"),
        help="the USD file to write",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=RipenessLineup.pit_seed,
        help="the seed of every avocado's random pit and of how it looks",
    )
    arguments = parser.parse_args()
    RipenessLineup(pit_seed=arguments.seed).write(path=arguments.output)
    print(
        f"Wrote a whole avocado at each stage of ripeness, from seed {arguments.seed}, "
        f"to {arguments.output}, and each avocado's own stage into "
        f"{arguments.output.parent / arguments.output.stem}."
    )
