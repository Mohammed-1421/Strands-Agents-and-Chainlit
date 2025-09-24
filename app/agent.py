from strands import Agent
from strands.models.openai import OpenAIModel
from strands_tools import file_read, file_write, editor
from config import OPENAI_API_KEY, OPENAI_MODEL, TEMPERATURE

SYSTEM_PROMPT = """
You are a helpful file-analysis assistant.
- Use the built-in file tools to read exactly what is needed.
- Prefer targeted reads (line ranges or pattern search) before full dumps.
- When you quote, include filename and line numbers when helpful.
- Structure the file contents in your response for clarity.
- If a path is invalid, ask for a correct relative path.
"""

def create_agent() -> Agent:
    model = OpenAIModel(
        client_args={"api_key": OPENAI_API_KEY},
        model_id=OPENAI_MODEL,
        params={"temperature": TEMPERATURE},
    )
    return Agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        tools=[file_read, file_write, editor],
    )
