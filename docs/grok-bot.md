# grok bot — the agent with its own computer

this is the serious one. grok bot launched in early beta on **august 11, 2026**, and it is not a chatbot. it's a team of ai agents, each with a job, running on a persistent cloud computer that keeps working when your laptop is closed.

### the core idea, in one paragraph

you hire bots the way you'd hire people. each bot gets a name and one job — "inbox manager," "expense tracker," "morning briefing." you message it like a colleague in a chat app. it goes off and does the work on its own cloud machine — a browser, a file system, a terminal — signs into your tools, and comes back when it's done or when it needs your approval. multiple bots can work together and hand work to each other in group chats, like a real team.

### how it's different from grok chat

| | grok (chat) | grok bot |
| --- | --- | --- |
| you ask, it... | answers | does the work, start to finish |
| runs | while you're looking at it | 24/7, laptop closed, on a cloud computer |
| tools | chat, search, imagine, voice | your actual apps: gmail, slack, notion, drive, calendar |
| memory | conversation history | lasting preferences, role, summaries of past work |
| irreversible actions | n/a | stops and asks approval first |
| interface | grok.com / grok app | grok bot app, x chat, @bot tags |

### setup

1. **get the app.** download from **x.ai/bot** — macos (intel + apple silicon), windows (arm64 + x64), linux (.deb, .rpm, appimage). mobile apps need ios 18+ or android 9+. there is no web version.
2. **check your plan.** grok bot requires **premium ($30/mo) or higher** on the x subscription — plus ($8) and free don't include it. legacy supergrok / x premium+ / paid cursor plans also work. there's a 7-day trial usage credit (third-party reports; xai doesn't pin the details on the public page).
3. **sign in with a cursor account.** since the cursor acquisition, grok bot signs in through cursor. your first bot, named grok bot, is created automatically.
4. **give it a role and a task.** first message should be the job description: "you're my inbox manager. every morning, sort my gmail, archive newsletters, and draft replies to anything from customers. don't send anything without asking me." then connect the apps it needs.

### what it can do

- **its own computer.** one persistent cloud machine per account: chrome, files, terminal. all your bots share it, each on its own screen. this is what lets a bot use websites that have no api — it just opens them and clicks, like you would.
- **connected apps.** gmail, google calendar, drive, sheets, slack, notion, and more from a catalog, plus any mcp server you add. an app runs with the same permissions as your account, and the bot can't see its tokens. connect 1password and bots can use the logins you share without you pasting passwords into chat. on the phone it can also use calendar, contacts, reminders, and apple's home app — and as of early december 2026 it can connect to apple health to track workouts and answer health questions (announced on x; the official docs hadn't caught up yet when i checked).
- **routines.** recurring work on a schedule ("every monday at 9:00") or on an event: a slack message, a github/linear event, an email to the bot, or a webhook. routines run in the cloud even when your laptop is closed.
- **skills and teaching.** a process that works gets saved as a skill and reused in routines. in "teach a task" mode you show the work once in the browser (up to 10 minutes) and the bot drafts a skill from it.
- **memory.** it remembers your lasting preferences, its role, and summaries of previous work.
- **voice.** dictation (cmd/ctrl+d), live voice chat on desktop and phone, and the bot can send you a voice memo. voice speed adjustable 0.5x–2x.
- **pages.** the bot builds readable pages for you — a report, a dashboard, a tracker — with tables and charts.
- **phone calls.** grok bot can call businesses on your behalf. the calling feature is **us-only**, it shows you who it will call and gets your approval before dialing, and as of december 2026 it can call from **your own number**. live transcript in chat, take-over and end-call controls.
- **multi-bot collaboration.** bots hand work to each other in group chats. one bot pulls the week's numbers, another drafts a campaign from them, a third reviews it.

### the approval rule (the important one)

when a bot is about to **send, publish, buy, or delete** something, it stops and shows you a card: allow once, always allow, or deny. this is the whole safety model. it means a bot can draft a hundred emails but can't send one without you. teach it your boundaries early and it stays inside them.

### reaching your bots from x

there are two ways, and they're different tools:

#### @bot — dispatch a task from a post

reply to any post with `@bot` plus an instruction:

```
@bot summarize this thread and send the key points to my slack
```

@bot replies on x with a short confirmation that your grok bot has the request, and your main bot starts working on its cloud computer. the work and the results stay in that bot's conversation in the grok bot app — @bot never posts the result on x.

what your bot receives: your post, the post you replied to, any post either of them quotes, and still photos. **videos and gifs are excluded** — a frequent cause of silent @bot mentions.

requirements, all four, no exceptions:

1. a grok account with your x account connected (grok.com → settings → account → connect next to 𝕏 account).
2. grok bot access on that same grok account.
3. at least one bot of your own — bots someone shared with you can't take tagged requests.
4. an x account based in a region where tagging is available.

**region exclusions:** tagging is not available for accounts based in **australia, the united kingdom, the european union, iceland, liechtenstein, or norway**. it goes by the country x has on record for your account — your physical location and any vpn have no effect. if x lists only a broad region for your account (e.g. "south asia") or no country at all, tagging isn't available either.

reading @bot's replies:

| @bot replies | what it means | what to do |
| --- | --- | --- |
| a short line saying it sent your request to your grok bot | your main bot has the task | open grok bot to follow the work and review the result |
| "sign up for grok bot: x.ai/bot" | no grok account is connected to the x account you posted from | connect your x account on grok.com, set up grok bot, tag @bot again |
| "grok bot isn't set up yet. open x.ai/bot" | accounts are connected but you don't have a bot of your own yet | open grok bot, create a bot, tag @bot again |

if @bot doesn't reply at all, your bot didn't get the request. common causes: region not supported; you replied in a thread that already includes @bot but didn't tag @bot yourself; the post also tags @grok; the post (or the one it replies to, or a quoted post) has a video or gif; the post didn't pass internal moderation; grok bot isn't linked to your grok account; or your weekly usage is used up.

the **x for grok bot plugin** is optional: with it your bot can search posts, read timelines, check mentions, and use trends and bookmarks. without it, @bot still forwards your requests.

#### x chat — talk to your bots inside x

x chat embeds your existing grok bots directly inside x (ios, android, x.com) for a full two-way conversation — same bots, same memory, same computer. it's rolling out gradually, so it may not show up for you yet even if your plan includes it, and it needs the latest version of the x app. your grok account needs to be connected to a cursor account, and connecting from x chat works only for personal accounts.

### grok bot pricing

grok bot is not sold on its own. it comes with premium, super, and ultra on the x subscription:

| plan | monthly | grok bot | usage pool |
| --- | --- | --- | --- |
| free | $0 | no | limited |
| plus | $8 | no | 1x |
| premium | $30 | yes | 4x |
| super | $100 | yes | 15x |
| ultra | $200 | yes | 50x |

yearly costs ten months' worth (two months free). there is no fixed number of messages or tasks — each seat gets a weekly pool of usage shared across grok and grok build, and grok bot draws from the same pool. the pool resets weekly; settings → usage shows how much you've used and the next reset date. long bot jobs eat the pool fast. enterprise pricing isn't published.

one warning from the wild: on november 1, 2026, elon musk said publicly that serving grok bot costs too much relative to revenue and that cutting allowances would be sensible. expect limits to tighten, and check your live usage view rather than trusting any number in this guide.

### grok bot gotchas

- **it's still beta.** expect rough edges, occasional failures, and features that move between releases.
- **the weekly pool is shared.** a heavy coding session in grok build can eat the usage your bots need, and vice versa.
- **approval fatigue is real.** if you "always allow" everything to stop the cards, you've turned off the safety model. allow narrowly.
- **region locks are about your x account, not your location.** a us-based account works from anywhere; an eu-based account doesn't, even on a us vpn.
- **shared bots can't take @bot tasks.** only bots you own.
- **there's no web version.** desktop or mobile app only.

---

*back to [the guide](../README.md).*
