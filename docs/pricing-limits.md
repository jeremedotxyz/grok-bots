# pricing and limits — the master tables

### the x subscription (app + build + bot)

| plan | monthly | yearly | usage pool | grok bot | build | imagine | api |
| --- | --- | --- | --- | --- | --- | --- | --- |
| free | $0 | $0 | limited | no | no | thin image-only (reported) | no |
| plus | $8 | $80 | 1x | no | yes | yes | yes |
| premium | $30 | $300 | 4x | yes | yes | yes | yes |
| super | $100 | $1,000 | 15x | yes | yes | yes (1080p, 15s video) | yes |
| ultra | $200 | $2,000 | 50x | yes | yes | yes | yes |

- the pool is **weekly** and shared across grok and grok build (and bot, where included). settings → usage shows the split by product and the next reset date.
- yearly costs ten months' worth.
- legacy supergrok / x premium plans continue for existing subscribers but aren't sold to new self-serve customers.
- the free plan's included usage is published only as the word "limited." no message cap, no reset time, no token number anywhere in xai's docs.

### the api (per million tokens, prompts under 200k)

| model | context | input | cached input | output | at ≥200k prompt tokens |
| --- | --- | --- | --- | --- | --- |
| grok-4.7 | 500k | $2.00 | $0.50 | $6.00 | $4.00 / $1.00 / $12.00 |
| grok-4.6 | 500k | $2.00 | $0.50 | $6.00 | $4.00 / $1.00 / $12.00 |
| grok-4.5 | 500k | $2.00 | $0.30 | $6.00 | $4.00 / $0.60 / $12.00 |
| grok-4.3 | 1m | $1.25 | $0.20 | $2.50 | $2.50 / $0.40 / $5.00 |
| grok-4.20 (all three) | 1m | $1.25 | $0.20 | $2.50 | $2.50 / $0.40 / $5.00 |
| grok-build-0.1 | 256k | $1.00 | $0.20 | $2.00 | $2.00 / $0.40 / $4.00 |

batch pricing: 20% off on some models (see the contradiction note in §3). priority processing doubles every token. us regional endpoint adds 10%.

### imagine + voice api

| model | price |
| --- | --- |
| grok-imagine-image | $0.02 / image |
| grok-imagine-image-2.0 | $0.04 / image |
| grok-imagine-video | $0.05 / second |
| grok-imagine-video-1.5 | $0.08 / second |
| grok-imagine-video-1.5-lite | $0.02 / second |
| grok voice, speech-to-speech | ~$0.08 / minute + $0.004 per text input |
| speech-to-text | $0.10 / hour rest, $0.20 / hour streaming |

### what a month of real usage looks like

for 100m input tokens + 20m output tokens, no caching, standard processing:

| model | cost |
| --- | --- |
| grok-build-0.1 | $140 |
| grok-4.3 | $175 |
| grok-4.7 | $320 |

caching changes this dramatically — a long system prompt served from cache costs a quarter of fresh input on grok-4.7. set your cache keys.

---

*back to [the guide](../README.md).*
