# seebot.py
import base64, os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("XAI_API_KEY"), base_url="https://api.x.ai/v1")

def describe_image(path: str, question: str = "describe this image in detail") -> str:
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    resp = client.chat.completions.create(
        model="grok-4.7",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": question},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}},
                ],
            }
        ],
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    import sys
    print(describe_image(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "describe this image in detail"))
