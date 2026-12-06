# gotchas — the full list

the things that will bite you, in one place.

1. **the 200k cliff.** prompts at or over 200,000 tokens double in price across the board. long agent loops creep past it silently.
2. **no free tier.** the api is prepaid. your first request fails until you buy credits.
3. **the app and the api are billed separately.** a $200 ultra subscription buys zero api calls.
4. **caching needs a key.** no `prompt_cache_key` (responses) or `x-grok-conv-id` header (chat completions) means no reliable cache hits, which means you pay full input price every turn.
5. **model names churn.** pin exact names. old names can keep working while billing as something else.
6. **grok-build-0.1 might be dead.** sources disagree. check before building on it.
7. **batch discount contradictions.** sources disagree on whether grok-4.7 gets the 20% batch discount. check the live pricing page.
8. **@grok and @bot are different products.** don't tag both in one post — @bot goes silent.
9. **@bot ignores videos and gifs.** if the post, the replied-to post, or a quoted post has one, nothing happens and nobody tells you.
10. **@bot region locks follow your x account, not your location.** vpn doesn't help.
11. **the weekly pool is shared.** grok chat, grok build, and grok bot all drink from the same pool. a heavy coding day can starve your bots.
12. **free limits are unpublished.** there is no number. "10 messages every 2 hours" is a 2025 leftover that xai never confirmed.
13. **grok build is two products with one name.** terminal agent and desktop app (ex-cursor). clarify which one someone means.
14. **the july 2026 upload incident happened.** check retention settings before pointing any coding agent at a repo with secrets.
15. **the 70.8% swe-bench figure is misattributed.** it belongs to a predecessor model family, not grok build. don't quote it.
16. **grok-4.7-fast is not on the api.** cursor and grok build only.
17. **server-side tools cost extra.** web search, x search, and code execution are billed per call on top of tokens, and the per-call prices aren't pinned in the docs i checked.
18. **30-day storage by default.** zero data retention is team-wide and disables features. know what you're switching off.
19. **grok studio's current status is unclear.** it launched in 2025; build mode may have replaced it. check grok.com.
20. **spicy mode is reported, not verified from xai's own pages.** read the content policy before building anything public on imagine.
21. **groq is not grok.** different company, different console, different keys.
22. **the builders program publishes no duration, criteria, or capacity.** apply with real work, not promises, and don't plan your budget around a grant with no published end date.
23. **musk said grok bot costs too much relative to revenue (nov 1, 2026).** expect allowances to tighten. check your live usage view, not this guide.
24. **xai renamed itself to spacexsi.** old docs say xai, new docs say spacexsi, the api still says xai. if a doc looks stale, check the date — anything before november 30, 2026 may predate the cursor rename.

---

*back to [the guide](../README.md).*
