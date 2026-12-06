# the grok api — build your own bot

this is the section for people who want to build bots instead of using them. the grok api is a developer api for the same models, served from `https://api.x.ai/v1`, and it's deliberately boring in the best way: it's openai-compatible, so most tools that accept a custom openai base url work with grok by changing two lines.

### setup

1. **sign up at console.x.ai.** you start in a personal team, which is where usage is billed.
2. **buy credits.** the api is **prepaid and has no free tier** — xai documents no free credits and no free monthly allowance. requests are rejected once your balance runs out unless invoiced billing is enabled. a supergrok or x subscription does **not** pay for api calls. the api and the app are billed separately.
3. **create a key** on the api keys page. keys start with `xai-`. send it as a bearer token.
4. **point your tool at grok.** base url `https://api.x.ai/v1`. that's the whole integration for most openai-compatible tools.

```bash
export XAI_API_KEY="xai-your-key-here"
```

### your first request — curl

the responses api is the recommended path for new work. chat completions is the legacy-compatible path. both stream.

```bash
# responses api (recommended)
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": "explain why the sky is blue in one sentence",
    "prompt_cache_key": "my-first-conv"
  }'
```

```bash
# chat completions (openai-compatible)
curl https://api.x.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "messages": [
      {"role": "system", "content": "you are a sarcastic astronomer."},
      {"role": "user", "content": "explain why the sky is blue in one sentence"}
    ]
  }'
```

### your first request — python

two sdks, same models, same prices. the openai sdk is the path of least resistance; xai-sdk is xai's own python sdk (grpc-based, with helpers for tools, images, and search).

```python
# option a: openai sdk, pointed at grok
from openai import OpenAI

client = OpenAI(
    api_key="xai-your-key-here",
    base_url="https://api.x.ai/v1",
)

response = client.chat.completions.create(
    model="grok-4.7",
    messages=[{"role": "user", "content": "explain why the sky is blue in one sentence"}],
)
print(response.choices[0].message.content)
```

```python
# option b: xai's own sdk
# pip install xai-sdk
import os
from xai_sdk import Client
from xai_sdk.chat import user

client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(model="grok-4.7")
chat.append(user("explain why the sky is blue in one sentence"))
response = chat.sample()
print(response.content)
```

### streaming

```python
stream = client.chat.completions.create(
    model="grok-4.7",
    messages=[{"role": "user", "content": "count to five, slowly"}],
    stream=True,
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

### the models

| model | context | input / cached / output per 1m tokens | best for |
| --- | --- | --- | --- |
| `grok-4.7` | 500k | $2.00 / $0.50 / $6.00 | everything. the flagship. coding, agents, knowledge work |
| `grok-4.6` | 500k | $2.00 / $0.50 / $6.00 | previous flagship, same price |
| `grok-4.5` | 500k | $2.00 / $0.30 / $6.00 | same class, slightly cheaper cached input |
| `grok-4.3` | 1m | $1.25 / $0.20 / $2.50 | everyday text, long documents, cheaper |
| `grok-4.20-0309-reasoning` | 1m | $1.25 / $0.20 / $2.50 | reasoning-heavy work on a budget |
| `grok-4.20-0309-non-reasoning` | 1m | $1.25 / $0.20 / $2.50 | fast, non-reasoning text |
| `grok-4.20-multi-agent-0309` | 1m | $1.25 / $0.20 / $2.50 | multi-agent setups |
| `grok-build-0.1` | 256k | $1.00 / $0.20 / $2.00 | coding — **but see the contradiction note below** |

**the grok-build-0.1 contradiction — read this before you use it.** sources disagree about whether this model is alive. one pricing tracker says it reached end of life on november 19, 2026 and is gone from the price tables; another says it's still a live, purchasable api model. the model still appears in pricing tables dated november 2026 from other trackers. i could not resolve this from the public docs in this pass — check the live pricing page before building on it. if it's dead, `grok-4.7` is the coding replacement.

**the 200k cliff.** once a prompt reaches 200,000 tokens, the *whole request* is billed at double rates. grok-4.7 becomes $4.00 / $1.00 / $12.00 per million. this is the single most expensive surprise in grok pricing — a long agent loop that creeps past 200k tokens doubles its own bill mid-run. watch your context.

**grok-4.7 fast.** same model on faster infrastructure at 2x standard token rates (1.5x for long-context requests). available only in cursor and grok build, billed through your plan there. **not on the public api.** don't go looking for it in the api docs.

**aliases.** `grok-4.7-latest` is recognized as an alias. model names change fast here and old names may keep working while quietly running — and billing as — something else. pin exact model names in production.

### grok-4.7 in detail

- **context window:** 500,000 tokens.
- **knowledge cutoff:** may 2026.
- **modalities:** text and image input; text output.
- **output limit:** no text output limit.
- **reasoning:** four levels — `low`, `medium`, `high` (default), `xhigh`. you choose how hard it thinks per request and pay only for the thinking you asked for. grok-4.7 always reasons before it answers.
- **tools:** function calling, web search, x search, code execution.
- **encrypted reasoning:** on the responses api, `POST /v1/responses` responses from grok-4.7 include `reasoning.encrypted_content` even when `include` doesn't list it. pass the reasoning items back unchanged in the next request's `input` so multi-turn conversations keep the model's reasoning. chat completions is unchanged.
- **released:** september 21, 2026. available in the api, grok build, cursor, and model gateways (openrouter, vercel, cloudflare).
- **us regional endpoint:** also served at `https://us.api.x.ai/v1`, which keeps inference in the united states, priced at a 10% premium. grok-4.7 and grok-4.6 only.

### caching — the thing that saves real money

grok charges much less for repeated input. a long system prompt you've sent before costs $0.50/million cached instead of $2.00/million fresh on grok-4.7. but caching only works if requests land on the same server, and xai is explicit about how to make that happen:

- **responses api:** set a `prompt_cache_key` on the request.
- **chat completions:** send the `x-grok-conv-id` header.

without one of those, your conversation's requests can land on a cache-cold server and you pay full input price every time. xai's docs have a whole page on what breaks caching — the common mistakes are changing the cache key between turns and reordering messages. set the key once per conversation and don't touch it.

### responses api vs chat completions

| | responses api | chat completions |
| --- | --- | --- |
| endpoint | `POST /v1/responses` | `POST /v1/chat/completions` |
| status | recommended for new work | legacy-compatible, still fully supported |
| encrypted reasoning | returned automatically | not returned |
| cache key | `prompt_cache_key` field | `x-grok-conv-id` header |
| tools | function calling, web/x search, code execution | same |
| streaming | yes | yes |
| works with openai sdk | yes (`client.responses.create`) | yes (`client.chat.completions.create`) |

if you're starting fresh, use the responses api. if you're pointing an existing openai-compatible tool at grok, chat completions is the drop-in.

### function calling

grok calls your functions the same way openai's models do: you describe the function with a json schema, the model asks for it with arguments, you run it, you send the result back.

```python
import json
from openai import OpenAI

client = OpenAI(api_key="xai-your-key-here", base_url="https://api.x.ai/v1")

def get_weather(city: str) -> str:
    # your real implementation here. this is the stub.
    return json.dumps({"city": city, "temp_f": 72, "condition": "sunny"})

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "get the current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "city name, e.g. fontana"},
                },
                "required": ["city"],
            },
        },
    }
]

response = client.chat.completions.create(
    model="grok-4.7",
    messages=[{"role": "user", "content": "what's the weather in fontana?"}],
    tools=tools,
)

msg = response.choices[0].message
if msg.tool_calls:
    for tc in msg.tool_calls:
        args = json.loads(tc.function.arguments)
        result = get_weather(**args)
        print(f"model asked for {tc.function.name}({args}) -> {result}")
        # send the result back as a tool message and get the final answer
        followup = client.chat.completions.create(
            model="grok-4.7",
            messages=[
                {"role": "user", "content": "what's the weather in fontana?"},
                msg,
                {"role": "tool", "tool_call_id": tc.id, "content": result},
            ],
            tools=tools,
        )
        print(followup.choices[0].message.content)
else:
    print(msg.content)
```

tips from the docs that matter for long agent loops:

- **context compaction** helps long tool-heavy loops — the model can compress its own context instead of growing the prompt until it hits the 200k price cliff.
- **server-side tools** (web search, x search, code execution) are billed per 1,000 calls on top of tokens. xai doesn't pin a single public per-call price in the pages i checked — check the pricing page for the current numbers before you build a loop that searches on every turn.
- **don't trust the model's tool arguments blindly.** validate them like user input, because that's what they are.

### vision — images in, text out

grok-4.7 takes image input. send an image url or a base64 data url in the message content, openai-style:

```python
response = client.chat.completions.create(
    model="grok-4.7",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "what's in this screenshot? describe the ui in detail."},
                {"type": "image_url", "image_url": {"url": "https://example.com/screenshot.png"}},
            ],
        }
    ],
)
print(response.choices[0].message.content)
```

this is how you build a bot that reads screenshots, charts, receipts, or photos of things. image input is billed as tokens — the exact token cost per image depends on size and isn't in the pricing table i checked, so measure it on your own images before you budget.

### live search — web search and x search

the two server-side search tools are grok's sharpest edge:

- **web search** — the model searches the live web when its knowledge cutoff (may 2026) isn't enough.
- **x search** — the model searches x itself: posts, threads, trends, what's happening right now. no other major model api gives you this natively.

in the responses api you add them as tools:

```json
{
  "model": "grok-4.7",
  "input": "what are people on x saying about the new macbook pro today?",
  "tools": [{"type": "x_search"}]
}
```

```json
{
  "model": "grok-4.7",
  "input": "what's the latest news on archer aviation's evtol flights?",
  "tools": [{"type": "web_search"}]
}
```

both are billed per call on top of tokens — again, check the pricing page for the current per-1,000-call numbers. and remember: search results are only as good as the sources. the model can still cite a bad post confidently.

### errors and rate limits

| http code | what it means | what to do |
| --- | --- | --- |
| 400 | bad request — bad model name, bad parameters, malformed json | read the error body, it usually names the problem |
| 401 | bad or missing api key | check the key, check it's `xai-...`, check it belongs to a team with credits |
| 402 | out of credits | top up at console.x.ai |
| 429 | rate limit | back off and retry with exponential delay. check your tier |
| 500 / 503 | xai's side is having a moment | retry with backoff, don't hammer it |

**rate limits** are per team and per model, in requests per second and tokens per minute. tiers rise automatically with cumulative api spend since january 1, 2026, and never downgrade:

| tier | spend to unlock | grok-4.7 req/sec | grok-4.7 tokens/min |
| --- | --- | --- | --- |
| 0 | $0 (default) | 150 | 50m |
| 1 | $50 | 172 | 53m |
| 2 | $250 | 208 | 60m |
| 3 | $1,000 | 312 | 74m |
| 4 | $5,000 | 500 | 100m |
| enterprise | on request | custom | custom |

cheaper models get lower caps — grok-4.3 and the single-agent grok-4.20 models start at 37 requests/sec and 10m tokens/min. the per-second cap is your per-minute request budget divided by 48, so you can't burn a minute's worth of requests in one burst. every key can also be capped further in the console.

tier 0 is generous for a side project. 150 requests a second is more than most bots will ever need.

### data retention

requests and responses are stored for **30 days by default** and are not used for training. **zero data retention** is a team-wide setting that switches off several features — don't turn it on without reading what it disables. read the cost of every response from `usage.cost_in_usd_ticks` — one us dollar equals 10,000,000,000 ticks — which includes cache discounts and server-side tool fees.

### batch api

batch saves 20% on some models. the details are contradictory across sources: one pricing tracker says batch saves 20% only on grok-4.3 and the grok-4.20 models, not grok-4.7; another lists batch prices for grok-4.7 at $1.60/$4.80 (which is exactly 20% off $2.00/$6.00). i couldn't resolve this from the public docs in this pass — check the live pricing page before you plan batch work around a discount.

### what the api can't do

- **no free tier.** this keeps surprising people. there is no free allowance, no free monthly credit, no "first $5 free." you pay before your first request works.
- **no fine-tuning endpoint documented.** if you want a grok that behaves a certain way, that's system prompts and function calling, not fine-tuning.
- **no grok-4.7-fast on the api.** cursor and grok build only.
- **model names churn.** what you pin today may be renamed or retired in months. the docs list retirements — check them when you upgrade.
- **groq is not grok.** groq (groqcloud) is a different company with a different console, different keys, and a different base url. don't mix them up. this mistake is common enough that third-party guides warn about it explicitly.

---

*back to [the guide](../README.md).*
