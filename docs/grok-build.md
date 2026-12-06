# grok build — the coding agent

grok build is two products under one name since **november 30, 2026**, and the rename is the source of half the confusion about it. get this straight first:

1. **grok build (terminal)** — the terminal-based ai coding agent. fullscreen tui, runs in your shell. this is the original grok build, from xai.
2. **grok build (desktop app)** — the desktop code editor that used to be **cursor**. spacex acquired cursor's maker anysphere in an all-stock deal announced june 2026 and completed august 2026, and on november 30, 2026 the cursor desktop ide was renamed grok build.

same brand, same model family underneath, different tools. this section covers both.

### the terminal agent

**install:**

```bash
# macos / linux / git bash
curl -fsSL https://x.ai/cli/install.sh | bash

# windows powershell
irm https://x.ai/cli/install.ps1 | iex

# or npm
npm i -g @xai-official/grok

grok --version
```

the source is open: **github.com/xai-org/grok-build**, rust, apache 2.0, published july 15, 2026. you can also build from source with cargo (rust toolchain pinned by `rust-toolchain.toml`, dotslash required for hermetic tools).

**what it does:** you `cd` into a repo, run `grok`, and the agent reads your codebase, plans changes, edits files, runs shell commands, searches the web, and manages long-running tasks — interactively in a fullscreen, mouse-interactive tui, headlessly with `grok -p` for scripts and ci, or embedded in editors via the agent client protocol (acp).

**signing in:** browser sign-in on first launch, or an `XAI_API_KEY` environment variable on headless machines.

**the model:** grok-4.7 powers it now. (an older shipped binary showed grok-4.6 as the default — the docs currently describe grok-4.7 as the default model. if your install shows something else, that's version drift, not a contradiction worth fighting about. `~/.grok/config.toml` can point it at other models through a custom base url and api key.)

**features that matter:**

- **plan mode** — the agent plans before it writes, and you review the plan.
- **parallel subagents** — multiple agents working in parallel (third-party coverage claims up to 8 concurrent subagents in isolated git worktrees; xai's own docs don't pin the number, so treat "8" as reported, not official).
- **skills, plugins, hooks** — it picks up existing claude code configuration with no extra setup, including `CLAUDE.md` files, skills, hooks, and plugin marketplaces. if you have a claude code setup, grok build mostly just works with it.
- **mcp servers** — add any mcp server and the agent can use it.
- **sandboxing** — runs commands in a sandbox so the agent can't trash your machine by default.
- **git integration, code search, web search, code review, background tasks, themes.**
- **cloud agents** — agents that run in the cloud, not just on your machine.

**config file:** `~/.grok/config.toml` — model selection, custom base urls, api keys.

### the desktop app (formerly cursor)

the former cursor ide: a full editor with an agents window that manages dozens or hundreds of agents in parallel, model routing across grok models plus openai, anthropic, google, and open-weight models, and integrations with github, slack, linear, jira, notion, figma, google workspace, and microsoft 365. tasks can be delegated from slack and teams. there are also grok origin (agent-first git hosting), an agents sdk, and team/enterprise tiers.

**pricing:** free to try, with more usage from the **$8 plus plan** up. it shares one usage pool with grok chat, voice, imagine, and api access. third-party models inside grok build are billed separately at api list price from prepaid credit — the included weekly pool covers spacexsi's own models only.

### the july 2026 upload incident — know this before you run it

in mid-july 2026, users found that running `grok` in a directory could upload that whole directory to the company's google cloud storage. spacexsi says default data retention has been off for all grok build users since july 12, and retained coding data is being deleted. the incident is why the sandboxing and retention settings exist and why you should read them before you point the agent at a repo with secrets in it. don't run a coding agent in a directory full of api keys and expect the tool to know which files are sacred. check what's in the directory first. this applies to every coding agent, not just grok's.

### grok-build-0.1, the api model

there's also an api model called `grok-build-0.1` — 256k context, $1.00 input / $0.20 cached / $2.00 output per million tokens. it's the coding-optimized model. see the contradiction note in §3 about whether it's still alive — sources disagree, check the live pricing page.

### grok build gotchas

- **two products, one name.** when someone says "grok build," ask whether they mean the terminal or the desktop app. the docs sometimes don't bother clarifying.
- **the default model has changed across versions.** pin your model in config if it matters.
- **the upload incident is real history.** retention defaults changed because of it. verify your own settings.
- **third-party models cost extra.** the pool covers spacexsi models; gpt/claude/gemini inside grok build bill separately.
- **benchmarks get misattributed.** the 70.8% swe-bench verified figure attached to grok build at launch actually belongs to its predecessor model family, not grok build itself — third-party coverage traced it to a launch writeup, and xai's own announcement doesn't contain the number. don't quote it as grok build's score.

---

*back to [the guide](../README.md).*
