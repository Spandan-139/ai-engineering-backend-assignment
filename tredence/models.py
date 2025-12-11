# app/models.py

from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class EdgeModel(BaseModel):
    from_node: str
    to_node: str


class GraphCreateRequest(BaseModel):
    name: str
    nodes: List[str]
    edges: List[EdgeModel]
    start_node: str


class GraphCreateResponse(BaseModel):
    graph_id: str


class Graph(BaseModel):
    graph_id: str
    name: str
    nodes: List[str]
    edges: Dict[str, List[str]]
    start_node: str


class GraphRunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]


class Run(BaseModel):
    run_id: str
    graph_id: str
    current_node: Optional[str]
    state: Dict[str, Any]
    finished: bool = False
    log: List[Dict[str, Any]] = []


class GraphRunResponse(BaseModel):
    run_id: str
    final_state: Dict[str, Any]
    log: List[Dict[str, Any]]


class RunStateResponse(BaseModel):
    run_id: str
    graph_id: str
    current_node: Optional[str]
    state: Dict[str, Any]
    finished: bool
    log: List[Dict[str, Any]]