from typing import Any, Dict, Callable, Optional

State = Dict[str, Any]

ToolFunc = Callable[..., Any]
NodeFunc = Callable[[State], Optional[str]]

tool_registry: Dict[str, ToolFunc] = {}
node_registry: Dict[str, NodeFunc] = {}


def register_tool(name: str):
    """Decorator to register a tool function in the global tool registry."""
    def decorator(func: ToolFunc) -> ToolFunc:
        tool_registry[name] = func
        return func
    return decorator


def register_node(name: str):
    """Decorator to register a node function in the global node registry."""
    def decorator(func: NodeFunc) -> NodeFunc:
        node_registry[name] = func
        return func
    return decorator
