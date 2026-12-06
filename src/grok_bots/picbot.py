# picbot.py — check the current imagine docs for the exact endpoint shape
# before running this; imagine's api surface moves faster than the text api.
import os, requests

key = os.getenv("XAI_API_KEY")
resp = requests.post(
    "https://api.x.ai/v1/images/generations",
    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    json={"model": "grok-imagine-image-2.0", "prompt": "a robot drinking coffee in a vancouver cafe, film photo"},
)
print(resp.json())
