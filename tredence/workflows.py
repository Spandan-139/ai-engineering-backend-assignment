# app/workflows.py

from uuid import uuid4
from typing import Dict, List
from .models import Graph
from .storage import graphs


def create_default_summarization_graph() -> Graph:
    """
    Build a default Summarization + Refinement workflow:
      split_text -> generate_summaries -> merge_summaries -> refine_summary -> check_length
    """
    graph_id = str(uuid4())
    nodes: List[str] = [
        "split_text",
        "generate_summaries",
        "merge_summaries",
        "refine_summary",
        "check_length",
    ]
    edges: Dict[str, List[str]] = {
        "split_text": ["generate_summaries"],
        "generate_summaries": ["merge_summaries"],
        "merge_summaries": ["refine_summary"],
        "refine_summary": ["check_length"],
        "check_length": ["refine_summary"],  # loop
    }

    graph = Graph(
        graph_id=graph_id,
        name="summarization_workflow",
        nodes=nodes,
        edges=edges,
        start_node="split_text",
    )
    graphs[graph_id] = graph
    return graph