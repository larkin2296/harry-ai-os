"""LangGraph mapping of the portable graph contract.

Node names reuse the canonical kernel stage identifiers so that traces
and graph structure stay comparable across runtimes.
"""

from __future__ import annotations

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from runtime.kernel.lifecycle import KERNEL_LIFECYCLE

from runtimes.langgraph.nodes import LifecycleNodes
from runtimes.langgraph.state import LifecycleState


def build_lifecycle_graph(nodes: LifecycleNodes) -> CompiledStateGraph:
    """Compile the canonical lifecycle as a linear LangGraph state graph."""

    graph = StateGraph(LifecycleState)

    for stage in KERNEL_LIFECYCLE:
        graph.add_node(stage, getattr(nodes, stage))

    graph.add_edge(START, KERNEL_LIFECYCLE[0])
    for current_stage, next_stage in zip(KERNEL_LIFECYCLE, KERNEL_LIFECYCLE[1:]):
        graph.add_edge(current_stage, next_stage)
    graph.add_edge(KERNEL_LIFECYCLE[-1], END)

    return graph.compile()
