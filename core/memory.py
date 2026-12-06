# E:\agentic_ai_lab\core\memory.py
from google.genai import types

class Memory:
    def __init__(self, max_turns: int = 20):
        self._history: list[types.Content] = []
        self.max_turns = max_turns

    def add_user(self, text: str) -> None:
        self._history.append(types.Content(role="user", parts=[types.Part(text=text)]))
        self._trim()

    def add_model(self, content: types.Content) -> None:
        self._history.append(content)
        self._trim()

    def add_tool_result(self, parts: list[types.Part]) -> None:
        self._history.append(types.Content(role="tool", parts=parts))

    @property
    def history(self) -> list[types.Content]:
        return self._history

    def _trim(self) -> None:
        if len(self._history) > self.max_turns * 2:
            self._history = self._history[-self.max_turns * 2:]