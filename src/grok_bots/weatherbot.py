# weatherbot.py
import json, os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("XAI_API_KEY"), base_url="https://api.x.ai/v1")

def get_weather(city: str) -> dict:
    # swap this stub for a real weather api call
    return {"city": city, "temp_f": 72, "condition": "sunny", "wind_mph": 5}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "get the current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    }
]

def ask(question: str) -> str:
    messages = [{"role": "user", "content": question}]
    while True:
        resp = client.chat.completions.create(
            model="grok-4.7", messages=messages, tools=TOOLS
        )
        msg = resp.choices[0].message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)
            result = get_weather(**args)
            messages.append(
                {"role": "tool", "tool_call_id": tc.id, "content": json.dumps(result)}
            )

if __name__ == "__main__":
    print(ask("do i need a jacket in fontana today?"))
