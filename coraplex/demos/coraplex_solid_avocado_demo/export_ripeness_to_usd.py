"""
Writes a whole avocado at each stage of ripeness, side by side, to a USD file that Isaac
Sim can open: each painted as it looks at its ripeness and as soft as it is.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path

from pxr import Gf, Sdf, Usd, UsdGeom
from semantic_digital_twin.semantic_annotations.qualities.quality import RipenessStage

from cutting_demo import AvocadoCuttingDemonstration
from fruit_stage import FruitStage, StagePath
from fruit_world import FruitWorld
from texture import AvocadoTexture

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
        Write each avocado as a stage of its own, which can be opened alone, into a
        folder named after the lineup's file next to it, and the lineup to that file.

        :param path: The lineup's file; its extension, such as ``.usda`` or ``.usd``,
            chooses the format of every stage.
        """
        folder = path.parent / path.stem
        folder.mkdir(parents=True, exist_ok=True)
        avocados = {stage: self.avocado_stage(stage=stage) for stage in RipenessStage}
        [floor_height] = {avocado.floor_height for avocado in avocados.values()}
        # A stage of no pieces holds the floor, the light and the physics scene alone.
        FruitStage(fruit_world=FruitWorld(), floor_height=floor_height).write(path=path)
        lineup = Usd.Stage.Open(str(path))
        middle = (len(avocados) - 1) / 2
        for number, (stage, avocado) in enumerate(avocados.items()):
            name = stage.name.lower()
            file = folder / f"{name}{path.suffix}"
            avocado.write(path=file)
            self.place(
                lineup=lineup,
                name=name,
                file=f"./{folder.name}/{file.name}",
                offset=(number - middle) * self.spacing,
            )
        lineup.Save()

    def avocado_stage(self, *, stage: RipenessStage) -> FruitStage:
        """
        :param stage: A stage of ripeness.
        :return: The stage of a whole avocado as firm as the middle of that stage of
            ripeness, at rest on its side on the cutting board, on a floor as high as
            the board.
        """
        # The cutting demonstration lays the avocado free on its side on the board.
        demonstration = AvocadoCuttingDemonstration(
            headless=True,
            pit_seed=self.pit_seed,
            texture=self.texture,
            firmness=self.texture.firmness(ripeness=stage.value.center()),
        )
        demonstration.simulate(duration=demonstration.rest_duration)
        demonstration.update_fruit_world()
        return FruitStage(
            fruit_world=demonstration.fruit_world,
            fruit=demonstration.fruit,
            floor_height=demonstration.board_size[2],
        )

    @staticmethod
    def place(*, lineup: Usd.Stage, name: str, file: str, offset: float) -> None:
        """
        Put an avocado's own stage on the lineup's stage, moved sideways, without its
        own floor, light and physics scene.

        :param lineup: The lineup's stage.
        :param name: The name of the prim the avocado's stage goes under.
        :param file: The avocado's stage, relative to the lineup's file.
        :param offset: How far to move it along the y axis, in metres.
        """
        avocado = UsdGeom.Xform.Define(lineup, f"{StagePath.WORLD}/{name}")
        avocado.GetPrim().GetReferences().AddReference(file)
        avocado.AddTranslateOp().Set(Gf.Vec3d(0.0, offset, 0.0))
        for scenery in (
            StagePath.PHYSICS,
            StagePath.FLOOR,
            StagePath.SKY,
            StagePath.SUN,
        ):
            lineup.GetPrimAtPath(
                Sdf.Path(scenery).ReplacePrefix(
                    Sdf.Path(StagePath.WORLD), avocado.GetPath()
                )
            ).SetActive(False)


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
