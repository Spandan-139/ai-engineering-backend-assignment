from typing import Dict
from .models import Graph, Run

# In-memory stores (you could swap to SQLite/Postgres later)
graphs: Dict[str, Graph] = {}
runs: Dict[str, Run] = {}