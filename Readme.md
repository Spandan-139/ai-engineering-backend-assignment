# Workflow Engine (FastAPI)

A lightweight **graph-based workflow engine** for **data/ML/LLM pipelines**, built with FastAPI.
Supports **branching**, **looping**, **shared mutable state**, and **pluggable tools/nodes**.

> Built as a take-home exercise originally; generalized and maintained as a portfolio project.

This project implements:

* A **graph-based workflow engine** (nodes → edges → state)
* Support for **branching**, **looping**, and **shared mutable state**
* A **tool registry** and **node registry**
* A fully working **Summarization + Refinement workflow**
* Clean and modular code structure
* FastAPI endpoints for:

  * Creating graphs
  * Running graphs
  * Inspecting run state

---

# 📂 Project Structure

```
tredence/
│
├── __init__.py
├── main.py                  # FastAPI app + API endpoints
├── registry.py              # Tool + Node registry decorators
├── models.py                # Pydantic models for Graphs, Runs, Requests
├── engine.py                # Core workflow execution engine
├── storage.py               # In-memory storage for graphs + runs
├── workflows.py             # Default Summarization workflow builder
├── tools_summarization.py   # Rule-based tools used inside nodes
└── nodes_summarization.py   # Workflow nodes (split, summarize, merge, refine)
```

This modular design keeps API logic, engine logic, storage, nodes, and tools cleanly separated.

---

# 🚀 Running the Application

### **1. Install dependencies**

```bash
pip install fastapi uvicorn pydantic
```

### **2. Start the FastAPI server**

From the project root (`D:\Tredence`):

```bash
uvicorn tredence.main:app --reload
```

### **3. Access Swagger UI**

Open:

```
http://127.0.0.1:8000/docs
```

You will see all API endpoints with schema + “Try it out” buttons.

---

# 🧠 Default Workflow (Summarization + Refinement)

On startup, the app creates a built-in graph:

```
split_text → generate_summaries → merge_summaries → refine_summary → check_length (loops back if too long)
```

This demonstrates:

* Node execution
* Shared state mutation
* Branching
* Loop control
* Execution logs

---

# 🔌 API Endpoints

### **1. POST /graph/create**

Create a custom graph programmatically.

**Request:**

```json
{
  "name": "summarizer",
  "nodes": ["split_text", "generate_summaries"],
  "edges": [
    {"from_node": "split_text", "to_node": "generate_summaries"}
  ],
  "start_node": "split_text"
}
```

**Response:**

```json
{ "graph_id": "..." }
```

---

### **2. POST /graph/run**

Runs an existing graph end-to-end.

**Example Request:**

```json
{
  "graph_id": "<graph_id_from_startup>",
  "initial_state": {
    "input_text": "Paste any long text here...",
    "chunk_size": 40,
    "chunk_summary_size": 20,
    "target_summary_length": 40,
    "max_iterations": 5
  }
}
```

**Response Includes:**

* `run_id`
* `final_state` (with final summary + intermediate states)
* `log` (step-by-step execution trace)

---

### **3. GET /graph/state/{run_id}**

Fetches the current state of a specific run.

Useful for async or long-running workflows (future improvement).

---

# 📝 Example Output

A sample summarization run returns:

* Chunks
* Chunk summaries
* Draft summary
* Final summary
* Loop iteration count
* Completion reason (`summary_within_limit` or `max_iterations_reached`)
* Full execution log

This proves correctness, state propagation, and loop handling.

---

# 🧰 Tools + Nodes

### Tools (pure functions)

* `split_text`
* `summarize_chunk`
* `merge_summaries`
* `refine_summary`
* `count_words`

### Nodes (stateful steps)

* `split_text`
* `generate_summaries`
* `merge_summaries`
* `refine_summary`
* `check_length`

Nodes use tools via the registry and mutate shared `state`.

---

# 🧩 What This Engine Supports

✔️ Node-by-node graph execution
✔️ Shared state dictionary
✔️ Branching (via returning different next nodes)
✔️ Looping (nodes can return themselves or previous nodes)
✔️ Execution logs
✔️ Modular structure for easy extension
✔️ Tool registry (Python function registry)
✔️ Node registry (workflow step registry)

---

# 🔮 What Can Be Improved (Future Scope)

If more time were given, these enhancements could be added:

### **1. Async Execution**

* Run each node asynchronously
* Support background tasks for long-running workflows

### **2. WebSocket Log Streaming**

* Push node logs to a UI in real time (like LangGraph)

### **3. Persistence Layer**

* SQLite or Postgres storage for:

  * graphs
  * runs
  * states
  * execution logs

### **4. UI for Workflow Creation**

* Drag-and-drop graph builder
* Visualize nodes + edges

### **5. More Built-in Workflows**

* Code review pipeline
* Data quality pipeline
* ETL workflow

---

# 🏁 Conclusion

This project implements a clean and functional workflow engine with a modular backend architecture, shared-state execution model, and a complete demonstration workflow.

It is built for clarity, correctness, and extensibility — exactly aligned with the expectations of the AI Engineering assignment.
