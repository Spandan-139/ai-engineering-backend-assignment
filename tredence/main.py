# app/main.py

from uuid import uuid4
from fastapi import FastAPI, HTTPException

from .models import (
    GraphCreateRequest,
    GraphCreateResponse,
    GraphRunRequest,
    GraphRunResponse,
    RunStateResponse,
    Run,
)
from .storage import graphs, runs
from .engine import execute_graph
from .workflows import create_default_summarization_graph
from .registry import node_registry

# IMPORTANT: Import tools/nodes so their decorators run and register them
from . import tools_summarization  # noqa: F401
from . import nodes_summarization  # noqa: F401

app = FastAPI(title="AI Engineering – Minimal Workflow Engine (Modular)")


@app.post("/graph/create", response_model=GraphCreateResponse)
def create_graph(req: GraphCreateRequest):
    """
    Create a graph from JSON description.
    """
    # Validate nodes are registered
    for node_id in req.nodes:
        if node_id not in node_registry:
            raise HTTPException(
                status_code=400,
                detail=f"Node '{node_id}' is not registered."
            )

    if req.start_node not in req.nodes:
        raise HTTPException(
            status_code=400,
            detail="start_node must be one of the nodes."
        )

    edges_dict = {}
    for edge in req.edges:
        edges_dict.setdefault(edge.from_node, []).append(edge.to_node)

    graph_id = str(uuid4())
    from .models import Graph  # local import to avoid circular issues

    graph = Graph(
        graph_id=graph_id,
        name=req.name,
        nodes=req.nodes,
        edges=edges_dict,
        start_node=req.start_node,
    )
    graphs[graph_id] = graph
    return GraphCreateResponse(graph_id=graph_id)


@app.post("/graph/run", response_model=GraphRunResponse)
def run_graph(req: GraphRunRequest):
    """
    Run a graph from the given initial state (sync execution).
    """
    graph = graphs.get(req.graph_id)
    if not graph:
        raise HTTPException(status_code=404, detail="Graph not found.")

    run_id = str(uuid4())
    run = Run(
        run_id=run_id,
        graph_id=req.graph_id,
        current_node=graph.start_node,
        state=dict(req.initial_state),
        finished=False,
        log=[],
    )
    runs[run_id] = run

    execute_graph(graph, run)

    return GraphRunResponse(
        run_id=run_id,
        final_state=run.state,
        log=run.log,
    )


@app.get("/graph/state/{run_id}", response_model=RunStateResponse)
def get_run_state(run_id: str):
    """
    Get the current state/log of a run.
    """
    run = runs.get(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found.")

    return RunStateResponse(
        run_id=run.run_id,
        graph_id=run.graph_id,
        current_node=run.current_node,
        state=run.state,
        finished=run.finished,
        log=run.log,
    )


@app.on_event("startup")
def startup_event():
    """
    On startup, create a default summarization workflow so you can test immediately.
    """
    graph = create_default_summarization_graph()
    print(f"Default summarization graph created with id: {graph.graph_id}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)