# recipes — complete working bots

every recipe below is a complete, runnable starting point. set `XAI_API_KEY` first. none of them will run without credits in the console — the api is prepaid, remember. the code lives in `src/grok_bots/`; this page explains what each one does and how to run it.

### recipe 1: the fact-check bot (x search + web search)

a bot that takes a claim, checks it against live x and the web, and returns a verdict with sources. this is @grok's job, rebuilt as your own api bot.



notes: the `tools` shapes above (`x_search`, `web_search`) are per xai's docs for the responses api. if the api rejects the tool shape, check the current docs — tool schemas are the fastest-moving part of this api. search calls are billed per call on top of tokens.

code: [`src/grok_bots/factcheck.py`](../src/grok_bots/factcheck.py)

```bash
PYTHONPATH=src python3 -m grok_bots.factcheck
```

### recipe 2: the function-calling weather bot

a bot that answers weather questions by calling your code. extend the pattern to any api you own: calendar, github, slack, your own database.



the loop matters: keep going until the model stops calling tools. cap the loop (say, 10 turns) so a confused model can't burn your credits calling the same function forever.

code: [`src/grok_bots/weatherbot.py`](../src/grok_bots/weatherbot.py)

run it from `src/grok_bots/weatherbot.py` — the `__main__` block asks about a jacket in fontana.

### recipe 3: the screenshot reader (vision)

a bot that reads a screenshot and describes it. useful for ui feedback, error messages, receipts, charts.

code: [`src/grok_bots/seebot.py`](../src/grok_bots/seebot.py)

```bash
PYTHONPATH=src python3 -m grok_bots.seebot path/to/screenshot.png
```

### recipe 4: the streaming chat bot (for your own app)

the skeleton for a bot inside your own product — streams tokens as they're generated so the ui feels alive.



set the `x-grok-conv-id` header on the client if you want caching across turns — the openai sdk doesn't set it for you. without it, every turn can land on a cache-cold server and you pay full input price on the whole conversation history each time.

code: [`src/grok_bots/chatty.py`](../src/grok_bots/chatty.py)

```bash
PYTHONPATH=src python3 -m grok_bots.chatty
```

### recipe 5: the image bot (imagine api)

flagged honestly: i verified the model names and prices for imagine, but i did not verify the exact images endpoint path (`/v1/images/generations`) against xai's live docs in this pass. it's the openai-compatible shape and the most likely path — test it with a $0.04 call before you build on it.

code: [`src/grok_bots/picbot.py`](../src/grok_bots/picbot.py)

```bash
PYTHONPATH=src python3 -m grok_bots.picbot
```

*back to [the guide](../README.md).*
