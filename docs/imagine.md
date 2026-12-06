# imagine bots — pictures and video

grok imagine is xai's image and video generator, built into grok. you type a description or upload a photo, and it returns a still image or a short clip with sound. it's a feature inside grok, not a separate product you sign up for.

### in the app

open **grok.com/imagine** — the message box switches to image and video mode. describe the picture, press enter, grok returns the image in the chat. to make a video, ask grok to animate that image or attach a photo of your own.

- **image 2.0** (august 7, 2026) — the quality mode. outputs at 1k and 2k, aspect ratios from 1:2 to 2:1, built to keep dense layouts coherent. up to 10 images per api request; edits can combine up to 5 source images.
- **video 1.5** (generally available june 16, 2026) — image-to-video with synchronized sound. speech with lip sync, sound effects, ambience, and music generated in the same pass. clips of 1–15 seconds (6, 10, or 15 in the apps), 480p/720p/1080p. the fast variant makes a 6-second 720p clip in about 25 seconds. choose how an attached image shapes a video: first frame, last frame, loop, or reference. paid plans can pin images partway through a video as keyframes (up to 4 mid-video keyframes). reference-to-video is capped at 720p and 15 seconds. you can extend a finished clip from its last frame.
- **templates** — photo edit, reimagine, smart resize, background removal, e-commerce photos, photo collage, profile picture, and more.
- **agent mode** — a creative canvas where you brainstorm with your agent and it iterates on a prompt across a few steps instead of one shot at a time.
- **projects** — organize work into projects in the left sidebar, run multiple agents in parallel, search your library.
- **modes** — third-party reports describe four creative modes: normal, fun, custom, and **spicy**. spicy is an age-gated mode for suggestive content. i could not verify the modes from xai's own pages in this pass, so treat the mode list as reported, not official — and if you build anything public-facing on imagine, read the content policy yourself before you ship.
- **paid-first since early 2026.** free accounts get at most a thin image-only allowance; video, hd, and spicy need a paid plan (third-party reports — xai's own pages don't pin the free allowance).

### the imagine api

| model | price | notes |
| --- | --- | --- |
| `grok-imagine-image` | $0.02 / image | original image model |
| `grok-imagine-image-2.0` | $0.04 / image | quality mode, 1k/2k |
| `grok-imagine-video` | $0.05 / second | supports video editing + extending a clip by 2–10 seconds |
| `grok-imagine-video-1.5` | $0.08 / second | current video model, native 1080p |
| `grok-imagine-video-1.5-lite` | $0.02 / second | text-to-video and image-to-video, 1080p upscaled from 720p |

the older `grok-imagine-image-quality` model retired november 2, 2026, with requests moving to image 2.0.

### imagine gotchas

- **the name is confusing on purpose, apparently.** "imagine 2.0" is the *image* model (2.0). the *video* line is at 1.5. they are different models on different version numbers.
- **audio is the differentiator.** most video tools generate a silent clip and leave you to add audio. imagine generates picture and sound together, dialogue and effects timed to the action.
- **15 seconds is the cap.** if you need longer, you chain clips by extending from the last frame.
- **content rules are real and enforced.** imagine is opinionated about what it will and won't make. read the policy before you build a product on it.

---

*back to [the guide](../README.md).*
