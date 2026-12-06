# E:\agentic_ai_lab\safety\guard.py
from tools.base import get_all_tools

# Only no-arg tools go here (fast-path routing, no LLM round-trip)
CONTROL_ROUTES = {
    "open browser":  "open_browser",
    "what time is it": "tell_time",
    "open notepad":  "open_notepad",
}

def try_control(text: str) -> str | None:
    low = text.lower().strip()
    for phrase, tool_name in CONTROL_ROUTES.items():
        if phrase in low:
            tools = get_all_tools()
            if tool_name in tools:
                return tools[tool_name].fn()
    return None