"""
Writes the catalog of runs for cramera's Runs tab: each solid avocado demonstration, run
by this Python in this folder and saved under the name the tab gives it.

Point
``CRAMERA_SCENE_RUNS`` at the file before starting ``cramera``.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from cramera_protocol.scene_runs import SceneRun, SceneRunCatalog, SceneRunPlaceholder

from demos.demonstrations import Demonstration

DEMO_FOLDER = Path(__file__).resolve().parents[1]
"""
The folder the demonstrations are run in, as their imports start from it.
"""

IDENTIFIER_PREFIX = "solid_avocado_"
"""
What the identifier of each run, and so the name of each recording, begins with.
"""

# %% catalog


def catalog() -> SceneRunCatalog:
    """
    :return: A run for each demonstration, served to cramera live at real time without
        MuJoCo's viewer, with a new seed each time, and saved when it ends; Python's
        warnings stay out of the output the tab shows of a failed run.
    """
    return SceneRunCatalog(
        runs=[
            SceneRun(
                identifier=f"{IDENTIFIER_PREFIX}{demonstration}",
                label=f"Solid avocado: {demonstration}",
                command=[
                    "env",
                    f"--chdir={DEMO_FOLDER}",
                    "PYTHONWARNINGS=ignore",
                    sys.executable,
                    "-m",
                    "integrations.publish_on_cramera",
                    str(demonstration),
                    "--no-wait",
                    "--name",
                    SceneRunPlaceholder.RECORDING.value,
                ],
            )
            for demonstration in Demonstration
        ]
    )


def main(destination: Path) -> None:
    """
    :param destination: The catalog file to write.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(catalog().to_json(), indent=2) + "\n")
    print(f"Wrote {len(catalog().runs)} runs to {destination}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Write the catalog of solid avocado runs for cramera's Runs tab."
    )
    parser.add_argument("destination", type=Path, help="the catalog file to write")
    main(parser.parse_args().destination)
