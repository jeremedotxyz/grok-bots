# comparisons — where grok wins and where it loses

### grok vs the other reply bots

| | @grok | @askperplexity | chatgpt on x (n/a) |
| --- | --- | --- | --- |
| summon | `@grok` in a reply | `@askperplexity` in a reply | — |
| live x access | yes, native | via web | — |
| live web search | yes | yes, cited | — |
| answers in public | yes | yes | — |
| can act | no | no | — |
| free cap published | no | varies | — |

grok's real edge is x itself. no other bot sees what's happening on x the way grok does. for anything breaking, trending, or posted as a screenshot on x, grok is the fastest check. for a sourced research summary with footnotes, perplexity's format is usually cleaner.

### grok bot vs claude / chatgpt agents

grok bot's pitch is "a teammate with its own computer." claude (with computer use) and chatgpt (with its agent mode / operator lineage) make similar pitches. honest differences, from what's published:

- **grok bot's computer is persistent and shared across bots.** one cloud machine per account, all bots on it, running 24/7. that's the architecture; the others vary by product and plan.
- **grok bot's x integration is native.** @bot dispatch and x chat are built in, not bolted on. if your work lives on x, that's a real difference.
- **grok bot's pricing is a pool, not a seat-plus-usage meter.** premium and up, weekly pool shared with grok build. whether that's cheaper depends entirely on how much you use.
- **claude's computer-use is more documented** and has been in the wild longer. chatgpt's agent features are more polished for consumers. grok bot is beta and it shows — rougher edges, features that move between releases.
- **all three will happily do the wrong thing confidently if you let them.** the approval model is what saves you, and grok bot's is explicit: allow once / always allow / deny on send, publish, buy, delete.

### grok api vs openai / anthropic apis

- **price:** grok-4.7 at $2/$6 per million is in the same band as the other frontier apis. grok-4.3 at $1.25/$2.50 is the budget play. the 200k cliff is grok-specific and has no direct equivalent elsewhere — watch it.
- **x search:** nobody else has it. if your bot needs to know what's happening on x right now, there is no substitute.
- **reasoning control:** grok's four-level reasoning effort (low/medium/high/xhigh) with pay-for-what-you-asked is cleaner than most.
- **maturity:** openai's and anthropic's apis have more client libraries, more examples, and more years of production use. grok's api is openai-compatible, which closes most of that gap — your existing openai code mostly just works.
- **free tier:** openai and anthropic both have (or have had) free credits or tiers at various points. grok has none. that's a real difference for someone starting out.

### grok build vs claude code vs codex cli

- **grok build** is the newest of the three, open source (apache 2.0) for the terminal agent, and native-compatible with claude code config — `CLAUDE.md`, skills, hooks, mcp servers all load without changes.
- **claude code** is the most mature agent harness and has the deepest skill/plugin ecosystem, because grok build borrows from it.
- **codex cli** is openai's entry, same idea, different model family.
- the honest take: the harnesses are converging fast. the model underneath matters more than the harness, and the harness you already know matters more than either. if you live in claude code, grok build will feel familiar. if you live in cursor, grok build *is* cursor with a new name.

---

*back to [the guide](../README.md).*
