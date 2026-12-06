# verification — what was checked and what wasn't

honest gaps, so you know where the edges are:

- **grok-build-0.1 alive or dead.** sources disagree (see §3). needs a check against the live pricing page or a test call.
- **batch discount on grok-4.7.** sources disagree (see §3). needs the live pricing page.
- **exact per-call prices for server-side tools** (web search, x search, code execution). the docs say they're billed per 1,000 calls; the numbers weren't pinned in the pages i checked.
- **the exact imagine images endpoint path.** the model names and prices are verified; the `/v1/images/generations` path is the openai-compatible guess and needs a live test.
- **@grok's internals.** there is no official @grok doc. everything about how it reads threads and searches is inferred from behavior and third-party writeups.
- **grok studio's current status.** launched april 2025; unclear whether it still exists separately from build mode.
- **imagine's spicy mode.** reported by third parties, not verified from xai's own pages.
- **apple health in grok bot.** announced on x december 4–5, 2026; the official docs hadn't mentioned it yet when i checked.
- **voice api exact prices.** speech-to-speech ~$0.08/min and stt $0.10/$0.20 per hour come from third-party trackers reading xai's pricing page; verify on the live page.
- **grok for builders acceptance criteria, duration, and capacity.** the program page doesn't publish any of it. nobody outside spacexsi knows.
- **exact image token costs for vision input.** billed as tokens, per-image cost depends on size and isn't in the pricing table i checked.

---

## sources

checked december 6, 2026 unless noted. official xai/spacexsi sources first, then the independent trackers that read them.

**official**

- grok for builders — https://grok.com/builders
- grok for startups — https://grok.com/startups
- grok 4.7 developer guide — https://docs.grok.com/developers/grok-4-7
- grok api overview — https://grok.com/product/api/chat
- tag @bot on x — https://docs.x.ai/grok-bot/tag-on-x
- grok build repo — https://github.com/xai-org/grok-build
- grok imagine video 1.5 announcement — https://grok.com/news/grok-imagine-video-1-5
- voice chat docs (grok build) — https://docs.grok.com/build/agents-window/agent/voice-chat
- xai console (keys, credits) — https://console.x.ai
- grok bot app — https://x.ai/bot
- grok imagine — https://grok.com/imagine

**independent trackers and guides (all cite the official docs above)**

- grok api pricing, models, rate limits — https://workinsiders.com/grok-api-pricing/
- is the xai api free — https://intelsi.si/guides/is-xai-api-free
- grok api key guide — https://www.getmaxim.ai/articles/grok-api-key/
- how to use the xai api — https://troiana.net/guides/xai/
- grok api pricing deep dive — https://blog.laozhang.ai/en/posts/xai-grok-api-pricing
- grok for builders vs claude/codex programs — https://i10x.ai/news/grok-for-builders-free-ultra-vs-claude-codex-open-source-programs
- grok for builders terms — https://dimeradar.com/deals
- grok build deep dive — https://grokmag.com/grok-build/
- grok build on real python — https://realpython.com/ref/ai-coding-tools/grok-build/
- grok build wiki — https://www.hivebook.wiki/wiki/grok-build-xai-s-multi-agent-coding-cli-with-plan-mode-and-skills
- grok bot guide — https://grokbot.ge/en/
- grok bot overview — https://www.paralect.com/stack/grok-bot
- grok bot pricing — https://donotifys.com/blog/grok-bot-pricing
- grok bot review — https://donotifys.com/blog/grok-bot-review
- grok free limits — https://www.datastudios.org/post/grok-free-limits-message-limits-reset-times-free-limit-reached-errors-and-current-free-tier-re
- grok usage limits — https://limitdex.com/grok-usage-limits
- grok free limits guide — https://blog.paulbreit.com/grok-free-limits/
- grok imagine guide — https://www.ai-toolbox.co/grok-management-and-productivity/how-to-use-grok-imagine-2026
- grok imagine complete guide — https://vegavid.com/blog/grok-imagine-guide
- grok imagine specs — https://www.pixara.ai/blogs/grok-imagine-ai-the-complete-guide-to-image-and-video-generation
- grok studio launch — https://techcrunch.com/2025/04/15/grok-gains-a-canvas-like-tool-for-creating-docs-and-apps/
- grok studio status — https://blog.rottenwifi.com/grok-studio-explained-xais-canvas-like-tool-for-docs-and-apps-and-what-changed/
- @grok mechanics — https://medium.com/@shravani14100/you-typed-grok-is-this-true-heres-everything-that-happened-before-it-replied-2544ac6bdd6a
- @bot on x guide — https://gaodong.ai/en/grok-bot/3-workflow/06-tag-on-x
- grok bot on x, issue — https://studygrokbot.com/issues/2026-11-11/
- grok bot from x, faq — https://www.soundminds.ai/faq/access-grok-bot-from-x
- grok api python tutorial — https://freakyjolly.com/grok-api-python-tutorial/
- grok voice api — https://tokenlab.sh/en/models/grok-voice/grok-voice-latest
- grok bot calls update — https://www.tao.media/grok-bot-adds-calls-from-your-own-number-usage-tracking-and-mobile-shortcuts/

---

*built as a working draft. verify the numbers on the live docs before you spend money or ship anything. if something in here is wrong, it's wrong because grok changed it since december 6, 2026, not because anyone made it up.*

*back to [the guide](../README.md).*
