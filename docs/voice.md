# voice bots — talk instead of type

### in the grok app

voice mode is a realtime spoken conversation. talk, grok talks back, with text-to-speech and speech-to-text under the hood, plus a camera mode for visual scene analysis while you speak. you can pick personalities (assistant, romantic, storyteller, and more) and there are animated ai companions — ani, rudi, valentine — each with their own personality. voice is part of the plan usage pool, and free accounts get their own voice limits on a separate reset schedule.

### in grok build

voice chat is a realtime spoken conversation with an agent, and it's genuinely useful: you talk, the agent talks back, and you can hand it coding work without typing. it works in the agents window, the ide, on web, and in grok build for ios. it's separate from dictation — dictation turns your speech into text in the chat input; voice chat is a two-way conversation where the agent answers out loud.

during a call the voice agent can hand work off to the coding agent in that chat, answer questions about your work (reading diffs, runs, and agents — read-only), search the agent's history, switch project workers, and hang up when you say you're done. the coding agent speaks short progress notes while it works and a brief answer when it finishes. the call transcript appears in the chat. named voices include ara, eve, leo, rex, and sal. sessions authenticated with an api key can't start voice chat — you need a signed-in account.

### the voice api

grok voice is available as an api now: realtime speech-to-speech voice agents over a websocket, plus enterprise text-to-speech and speech-to-text.

- **realtime voice agents** — full-duplex conversations with sub-second latency, tool calling mid-conversation, 25+ voices, voice cloning from short recordings, 25+ languages, speaker diarization, speech tags (whisper, laughter, pauses, tone), streaming and batch modes.
- **text-to-speech** — natural speech from text across 25+ voices, multiple audio formats.
- **speech-to-text** — transcription with speaker diarization, for phone calls, meetings, videos, podcasts.
- **the model alias** is `grok-voice-latest` — a floating alias xai recommends when you want upgrades automatically. at last check it pointed at `grok-voice-think-fast-2.0`. pin the versioned model when behavior must stay fixed, because the alias can shift voice, pacing, or wording after an upgrade.
- **pricing (third-party trackers, from xai's pricing page):** speech-to-speech ~$0.08/minute plus $0.004 per text input token batch; speech-to-text $0.10/hour by rest, $0.20/hour streaming. verify on the live pricing page — voice prices have moved before.

### voice gotchas

- **the grok app's voice personalities and companions are a different thing from the voice api.** don't confuse "ani the companion" with a voice agent you build.
- **the floating alias moves.** if you ship a voice product on `grok-voice-latest`, a model upgrade can change your product's behavior without you touching anything.
- **voice in grok build needs a signed-in account.** api-key sessions can't start voice chat.

---

*back to [the guide](../README.md).*
