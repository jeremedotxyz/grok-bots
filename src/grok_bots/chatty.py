# chatty.py
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("XAI_API_KEY"), base_url="https://api.x.ai/v1")

SYSTEM = "you are a helpful assistant. lowercase only. dry. no hype."

def chat():
    messages = [{"role": "system", "content": SYSTEM}]
    print("type 'quit' to stop.\n")
    while True:
        user = input("you: ").strip()
        if user.lower() in ("quit", "exit"):
            break
        messages.append({"role": "user", "content": user})
        stream = client.chat.completions.create(
            model="grok-4.7", messages=messages, stream=True
        )
        print("grok: ", end="", flush=True)
        reply = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            reply += delta
            print(delta, end="", flush=True)
        print()
        messages.append({"role": "assistant", "content": reply})

if __name__ == "__main__":
    chat()
