"""
A sofa demonstration that records what it would run instead of running it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from typing_extensions import Callable

from coraplex.sofa_demonstrations import SofaDemonstration
from cramph.context import StatechartContext
from cramph.node import StatechartNode
from cramph.statechart import Statechart
from semantic_digital_twin.world import World

# %% recording the runs


class DrivenBy(StrEnum):
    """
    What drives the robot apart from the plan.
    """

    PUMAS = "pumas"
    """
    The Pumas navigation.
    """


@dataclass(kw_only=True)
class RunRecording(SofaDemonstration):
    """
    Records the kinds of nodes of every run instead of running them.
    """

    performed: list[list[type[StatechartNode]] | DrivenBy] = field(default_factory=list)
    """
    The kinds of nodes of each run, and the drives between them, in order.
    """

    run_nodes: list[list[StatechartNode]] = field(default_factory=list)
    """
    The nodes of each run, in order.
    """

    def execute_statechart(
        self,
        world: World,
        build_statechart: Callable[[StatechartContext], Statechart],
    ) -> None:
        """
        Record the nodes in the sequence of the statechart and their kinds.
        """
        context = StatechartContext.with_extensions(
            world=world, extensions=self.build_context_extensions(world=world)
        )
        [sequence] = build_statechart(context).top_level_nodes
        self.performed.append([type(node) for node in sequence.nodes])
        self.run_nodes.append(list(sequence.nodes))
