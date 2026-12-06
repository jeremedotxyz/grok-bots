# @grok on x — the reply bot

### what it is

@grok is the public face of grok. you reply to any post with `@grok` plus a question and it replies in the thread, in public, usually within seconds. it's the bot most people mean when they say "grok bot," and it's the one with the least documentation — there is no official @grok developer doc that i could find. everything in this section comes from watching how it behaves and from third-party writeups.

### how to summon it

```
@grok is this true?
@grok explain this like i'm five
@grok summarize this thread
```

that's it. no setup, no key, no app to install. you need an x account and the post needs to be visible to it.

### what happens behind the reply

the model is the same grok family that powers the app, but the model is only the brain. the scaffolding around it does the actual work:

1. **x's own systems spot the mention.** @grok isn't scanning every post on x looking for its name — that would be hopeless. x already processes every post for mentions, replies, and threading. when a mention is @grok, an event fires with the post id.
2. **the bot reads the context.** it gets your reply, the post you replied to, and usually the thread around it. this is why "is this true?" works — it can see the claim you're asking about without you pasting it.
3. **it searches.** grok's edge over a plain chatbot is live web search and live x search. for a fact-check it looks for the original announcement, the official source, and how the claim is spreading. the medium writeup i read walked through a fake "bengaluru metro free on sundays" post: @grok came back saying it couldn't find any announcement from the operator, the claim traced to a single account, and the official site still showed normal fares.
4. **it answers in public.** the reply is visible to everyone in the thread. it doesn't dm you, it doesn't do anything else. reply bot, full stop.

### what it's good at

- **fact-checking viral claims.** this is the killer use case and the one x built it for. a sketchy screenshot, a breaking-news post with no source, a stat that smells wrong — @grok will usually find the primary source or tell you there isn't one.
- **explaining things in context.** charts, screenshots, jargon-heavy posts. it reads the image and the thread.
- **summarizing long threads.** "summarize this thread" works because it can see the whole conversation.

### what it can't do

- **it can't act.** it won't post for you, dm anyone, book anything, or run code. if you want action, you want grok bot (§2), not @grok.
- **it can't see everything.** it reads text and still images. videos and gifs in the thread are a known blind spot for the bot family generally — the @bot docs say videos and gifs break task forwarding, and the same limitation plausibly applies to @grok's reading.
- **it's a public reply, so it's a public performance.** anything you ask it is visible. don't ask it anything you wouldn't want quoted.
- **it's not a primary source.** it can be wrong, it can hallucinate a confident-sounding answer, and it can miss the actual source. treat it like a fast research assistant, not an oracle. check the links it gives you.

### limits

xai publishes **no fixed number** of free @grok mentions and no reset time. the free plan is described only as "limited chat and agent requests." the "10 messages every 2 hours" figure you'll see all over the internet dates to 2025, when grok first opened up for free — xai never confirmed it officially, and after the 2026 pricing changes your own account may behave differently. when you hit the limit, grok tells you and the counter refills on its own undisclosed schedule. the way out is a paid plan (§9).

### @grok vs @askperplexity

the other famous reply bot is @askperplexity. same summon pattern, different tradeoffs:

- **@grok** has live access to x itself — it sees posts, threads, and what's trending right now, not just the web. that's a real edge for anything happening on x.
- **@askperplexity** is built around cited web research and tends to show its sources more prominently.
- neither publishes its internals. both are reply-only. pick grok when the question is about something on x or breaking right now; pick perplexity when you want a sourced research summary.

---

*back to [the guide](../README.md).*
