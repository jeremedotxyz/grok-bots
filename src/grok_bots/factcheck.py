# factcheck.py
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("XAI_API_KEY"), base_url="https://api.x.ai/v1")

def factcheck(claim: str) -> str:
    response = client.responses.create(
        model="grok-4.7",
        input=(
            "fact-check this claim. search x and the web. "
            "answer with: verdict (true / false / unverified / misleading), "
            "a two-sentence explanation, and the best primary source url. "
            f"claim: {claim}"
        ),
        tools=[{"type": "x_search"}, {"type": "web_search"}],
        prompt_cache_key="factcheck-bot",
    )
    return response.output_text

if __name__ == "__main__":
    print(factcheck("the bengaluru metro is free on sundays starting december 1"))
