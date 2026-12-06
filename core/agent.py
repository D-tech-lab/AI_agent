# E:\agentic_ai_lab\core\agent.py
from google import genai
from google.genai import types

from config import MODEL, SYSTEM_INSTRUCTION
from tools.base import get_all_tools, get_gemini_tool
from core.memory import Memory

class Agent:
    def __init__(self):
        self.client = genai.Client()
        self.memory = Memory()
        self.tools = get_all_tools()
        self.tool_schema = get_gemini_tool()

    def _generate(self):
        return self.client.models.generate_content(
            model=MODEL,
            contents=self.memory.history,
            config=types.GenerateContentConfig(
                tools=[self.tool_schema],
                system_instruction=SYSTEM_INSTRUCTION,
            ),
        )

    def respond(self, user_input: str) -> str:
        self.memory.add_user(user_input)
        response = self._generate()

        while response.function_calls:
            self.memory.add_model(response.candidates[0].content)
            results = []
            for call in response.function_calls:
                t = self.tools.get(call.name)
                result = t.fn(**(call.args or {})) if t else f"Unknown tool: {call.name}"
                print(f"  [tool] {call.name} -> {result}")
                results.append(types.Part.from_function_response(
                    name=call.name, response={"result": result},
                ))
#            self.memory.add_tool_result(results)
            ## core/agent.py, inside the while loop
            self.memory.history.append(types.Content(role="user", parts=results)
)
            response = self._generate()

        text = response.text or ""
        self.memory.add_model(
            types.Content(role="model", parts=[types.Part(text=text)])
        )
        return text