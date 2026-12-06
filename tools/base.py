# E:\agentic_ai_lab\tools\base.py
from dataclasses import dataclass
from typing import Callable, Any
from google.genai import types

@dataclass
class Tool:
    name: str
    description: str
    fn: Callable[..., str]
    schema: types.FunctionDeclaration

_REGISTRY: dict[str, Tool] = {}

# Map Python types -> Gemini schema types
_TYPE_MAP = {
    str:   types.Type.STRING,
    int:   types.Type.INTEGER,
    float: types.Type.NUMBER,
    bool:  types.Type.BOOLEAN,
}

def _build_schema(params: dict[str, type]) -> types.Schema:
    """Convert {'query': str, 'limit': int} -> Gemini Schema."""
    props = {
        name: types.Schema(type=_TYPE_MAP[py_type])
        for name, py_type in params.items()
    }
    return types.Schema(
        type=types.Type.OBJECT,
        properties=props,
        required=list(params.keys()),   # all params required by default
    )

def tool(description: str, params: dict[str, type] | None = None):
    """
    Decorator: registers a function as a Gemini-callable tool.
    Usage:
        @tool("Search the web.", params={"query": str})
        def search_web(query: str) -> str: ...
    """
    params = params or {}

    def decorator(fn: Callable[..., str]) -> Callable[..., str]:
        schema = types.FunctionDeclaration(
            name=fn.__name__,
            description=description,
            parameters=_build_schema(params),
        )
        _REGISTRY[fn.__name__] = Tool(fn.__name__, description, fn, schema)
        return fn
    return decorator

def get_all_tools() -> dict[str, Tool]:
    return _REGISTRY

def get_gemini_tool() -> types.Tool:
    return types.Tool(function_declarations=[t.schema for t in _REGISTRY.values()])