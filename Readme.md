# Workflow Engine (FastAPI)

A lightweight **graph-based workflow engine** for **data/ML/LLM pipelines**, built with **FastAPI**.
Supports **branching**, **looping**, **shared mutable state**, and **pluggable tools/nodes**.

> Started as a constrained prototype; generalized into a reusable workflow/orchestration pattern for my portfolio.

---

## Key Features
- Graph execution model (**nodes → edges → shared state**)
- Deterministic branching + loops (nodes choose the next node)
- Tool registry + node registry (easy to extend)
- Execution logs (state before/after each node)
- FastAPI endpoints to create graphs, run graphs, and inspect run state
- Includes a demo workflow: **Summarization → Refinement → Length Check (loop)**

---

## Project Structure

```
workflow-engine-fastapi/
├── workflow_engine/
│   ├── __init__.py
│   ├── main.py                # FastAPI app + API endpoints
│   ├── registry.py            # Tool + Node registry decorators
│   ├── models.py              # Pydantic models
│   ├── engine.py              # Core workflow execution engine
│   ├── storage.py             # In-memory storage for graphs + runs
│   ├── workflows.py           # Default workflow builder
│   ├── tools_summarization.py # Demo tools
│   └── nodes_summarization.py # Demo nodes
└── Readme.md
```

---

## Run Locally

### 1) Install dependencies
```bash
pip install fastapi uvicorn pydantic
```

### 2) Start server
```bash
uvicorn workflow_engine.main:app --reload
```

### 3) Open Swagger
http://127.0.0.1:8000/docs

---

## Demo Workflow

On startup, a built-in graph is created:

`split_text → generate_summaries → merge_summaries → refine_summary → check_length (loops if too long)`

---

## Roadmap
- Persistence (SQLite/Postgres)
- Async execution + background runs
- WebSocket log streaming
- More workflow examples (ETL, data quality, document/RAG pipeline)
