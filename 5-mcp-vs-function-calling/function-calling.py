import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import add

load_dotenv("../.env")

"""
This is a simple example to demonstrate standard function calling without MCP,
updated to use Groq's free models.
"""

# 1. Point the client to Groq
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY")
)
model_name = "llama-3.3-70b-versatile"

# Define tools for the model manually
tools = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "Add two numbers together",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer", "description": "First number"},
                    "b": {"type": "integer", "description": "Second number"},
                },
                "required": ["a", "b"],
            },
        },
    }
]

# Call LLM
print("Sending request to Groq...")
response = client.chat.completions.create(
    model=model_name,
    messages=[{"role": "user", "content": "Calculate 25 + 17"}],
    tools=tools,
)

# Handle tool calls
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    tool_args = json.loads(tool_call.function.arguments)

    print(f"Groq asked to use tool: {tool_call.function.name} with args {tool_args}")

    # Execute directly from the local tools.py file
    result = add(**tool_args)
    print(f"Local calculation result: {result}")

    # Send result back to model
    final_response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "user", "content": "Calculate 25 + 17"},
            response.choices[0].message,
            {"role": "tool", "tool_call_id": tool_call.id, "content": str(result)},
        ],
    )
    print(f"\nFinal Response:\n{final_response.choices[0].message.content}")