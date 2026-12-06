# grok bots

**everything grok can do as a bot, written down before it changes again.**

grok bot is not one thing. it is at least six products sharing a name and a model family: the reply bot on x, the agent bot with its own computer, the api you build bots on, the coding agent, voice, imagine, and the builders program that ties it together. this guide covers all of them — what each one is, how to use it, what it costs, and where it breaks.

**status: working guide, version 0.1.0.** researched and verified against live sources on **december 6, 2026**. every price, limit, and model name below traces to a source in the [verification record](docs/verification.md). where the docs are thin, contradictory, or silent, it says so instead of guessing. grok moves fast and renames things constantly — re-check the docs before you bet money on any number here.

## run a bot in two minutes

```bash
git clone https://github.com/jeremedotxyz/grok-bots.git
cd grok-bots
python3 -m pip install openai requests
export XAI_API_KEY="xai-..."
PYTHONPATH=src python3 -m grok_bots.factcheck
```

that runs the fact-check bot against a live claim. it needs a key with prepaid credits — the api has no free tier. full setup, models, and the rest of the api surface are in [the api doc](docs/api.md).

## the map

| bot | what it is | where it lives | what it costs | who it's for |
| --- | --- | --- | --- | --- |
| **@grok** | reply bot. you tag it in a post, it answers in public | x, in replies | free (limits unpublished) | anyone on x who wants a fact-check or an explanation |
| **grok bot** | agent bot with its own cloud computer. does real work, asks approval before doing anything irreversible | grok bot app (mac/windows/linux/ios/android) + x chat + `@bot` tags on x | premium plan and up ($30/mo+) | people who want tasks done, not answers |
| **grok api** | the models as an api. you build your own bot | your code, via `https://api.x.ai/v1` | pay per token, prepaid credits, no free tier | developers |
| **grok build** | coding agent. terminal tui + desktop app (formerly cursor) | your terminal, your editor, ci | free to try; more usage from plus ($8/mo) up | developers writing code with an agent |
| **grok voice** | spoken conversation, plus a voice api | grok app, grok build, your code via websocket | app: plan usage. api: ~$0.08/min speech-to-speech | anyone who'd rather talk than type |
| **grok imagine** | image + video generation | grok.com/imagine, grok app, api | app: plan usage (paid-first). api: $0.02–$0.04/image, $0.02–$0.08/sec video | anyone making pictures or clips |
| **grok studio** | canvas workspace for docs, code, and browser games | grok.com | free + paid | people drafting long things with grok |

two things that will save you confusion later:

1. **@grok and grok bot are different products.** @grok answers questions in public. grok bot does work for you in private. tagging `@bot` summons your agent; tagging `@grok` summons the public answerer. put both in one post and @bot stays silent — the docs say so explicitly.
2. **the company renamed itself mid-flight.** xai is now spacexsi (spacex super intelligence) in the docs, but the api host, the console, the sdk, and the `xai-` key prefix all still say xai. cursor is now grok build. supergrok is now the x subscription. if a doc looks out of date, check whether it was written before the rename — november 30, 2026 is the date cursor became grok build, and october 12, 2026 is the date the x subscription launched.

---

## first workflow

1. pick the bot you want from the map above.
2. if it is @grok, just tag it — no setup. if it is anything else, get an api key at [console.x.ai](https://console.x.ai) and put credits on it.
3. run [recipe 1](docs/recipes.md) — the fact-check bot — to prove the key and the tools work.
4. read the doc for the bot you actually want: [grok bot](docs/grok-bot.md), [the api](docs/api.md), or [grok build](docs/grok-build.md).
5. check [pricing and limits](docs/pricing-limits.md) before you build anything that runs on a loop — the 200k context cliff and per-call tool billing are where the money goes.
6. when something surprises you, check [gotchas](docs/gotchas.md) first. it is probably already in there.

## documentation

| Document | Contents |
|---|---|
| [grok on x](docs/grok-on-x.md) | @grok, the reply bot — summoning, context, fact-checking, limits |
| [grok bot](docs/grok-bot.md) | the agent bot — cloud computer, connectors, routines, skills, approvals, @bot on x |
| [the api](docs/api.md) | setup, models, pricing, responses vs chat completions, caching, function calling, vision, streaming, rate limits |
| [grok build](docs/grok-build.md) | the coding agent — terminal agent, desktop app, config, the july 2026 upload incident |
| [studio](docs/studio.md) | grok studio — the canvas workspace, launch and current status |
| [voice](docs/voice.md) | voice bots — the app, grok build voice, the voice api |
| [imagine](docs/imagine.md) | imagine bots — image 2.0, video 1.5, api prices |
| [builders](docs/builders.md) | grok for builders — the program, what it offers, what is unpublished |
| [pricing and limits](docs/pricing-limits.md) | master pricing and limits tables |
| [comparisons](docs/comparisons.md) | where grok wins and where it loses vs perplexity, claude, codex and claude code |
| [recipes](docs/recipes.md) | six complete working bots, code in `src/grok_bots/` |
| [gotchas](docs/gotchas.md) | the full list of things that will bite you |
| [verification](docs/verification.md) | what was verified, what could not be verified, and every source |

## practical bounds

- the api is prepaid with no free tier. a key with no credits gets nothing.
- prices and limits move fast and grok renames things constantly. a number in this guide is a snapshot from december 6, 2026, not a promise.
- @grok's free limits are unpublished. grok bot needs premium and up.
- the imagine images endpoint path in [picbot](src/grok_bots/picbot.py) is the openai-compatible shape and the most likely path — test it with a $0.04 call before you build on it.
- `grok-4.7 fast` is not on the public api. do not go looking for it in the api docs.
- whether `grok-build-0.1` is alive or end-of-life is unclear — sources contradict each other, and the guide says so in [verification](docs/verification.md).

## share artwork

The repository social preview is a 1280 × 640 card in the guide's voice: the official Grok logomark, giant on the right, with the title on the left. The [1280 × 640 PNG](docs/assets/social-preview.png) and [editable SVG](docs/assets/social-preview.svg) are generated by [scripts/generate_social_preview.py](scripts/generate_social_preview.py); regenerate with `python3 scripts/generate_social_preview.py`. Only this optional artwork task requires Pillow. The logomark is xAI's trademark, used unaltered from the official logo ([grok-logo-official.svg](docs/assets/grok-logo-official.svg)); the mark renders live in docs/assets/ as grok-mark-white.png and grok-mark-black.png.

---

*built as a working draft. verify the numbers on the live docs before you spend money or ship anything. if something in here is wrong, it's wrong because grok changed it since december 6, 2026, not because anyone made it up.*

license: mit. do what you want with it, keep the notice.

