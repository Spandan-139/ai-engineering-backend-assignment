# app/engine.py

from typing import Any
from .models import Graph, Run
from .registry import node_registry


def execute_graph(graph: Graph, run: Run, max_steps: int = 100) -> None:
    """
    Execute the graph from run.current_node until completion or max_steps.
    Modifies run.state, run.finished, run.log, run.current_node in place.
    """
    steps = 0
    while not run.finished and run.current_node is not None:
        if steps >= max_steps:
            run.finished = True
            run.state["execution_error"] = "max_steps_exceeded"
            break

        node_id = run.current_node
        node_func = node_registry.get(node_id)
        if node_func is None:
            raise ValueError(f"Node '{node_id}' is not registered.")

        before_state = dict(run.state)

        try:
            next_node = node_func(run.state)
        except Exception as e:
            run.finished = True
            run.state["execution_error"] = str(e)
            run.log.append({
                "node": node_id,
                "error": str(e),
                "state_before": before_state,
                "state_after": dict(run.state),
            })
            break

        run.log.append({
            "node": node_id,
            "state_before": before_state,
            "state_after": dict(run.state),
            "next_node": next_node,
        })

        if next_node is None:
            run.finished = True
            run.current_node = None
        else:
            allowed_successors = graph.edges.get(node_id, [])
            if allowed_successors and next_node not in allowed_successors:
                run.finished = True
                run.state["execution_error"] = (
                    f"Invalid transition {node_id} -> {next_node}. "
                    f"Allowed: {allowed_successors}"
                )
                break
            run.current_node = next_node

        steps += 1