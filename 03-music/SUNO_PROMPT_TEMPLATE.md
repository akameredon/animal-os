# Suno Style-Prompt Template (manual — no reliable public API)

Suno has no official public API. Use the web app (suno.com) by hand — this is
the safest, most reliable path. Copy the block below, paste into Suno's prompt
box, generate, download the MP3 into `downloads/[animal-name]/music.mp3`.

We use **instrumental only** — no lyrics — so it works as background music
under narration without competing with it.

---

## Standard style prompt (reuse every week, no per-animal edits needed)

> Instrumental only, no vocals. Tense, curious, documentary-style background
> track. Building synth pads, subtle percussion, a sense of mystery and
> discovery. Suitable as underscore for a 60-second nature/wildlife short-form
> video — should not overpower narration. Moderate tempo, no dramatic
> orchestral swells, no dark/horror tone.

## Optional variant — for "faster/more urgent" animals (e.g. venomous, predator-focused)

> Instrumental only, no vocals. Driving, energetic electronic-percussion track
> with a documentary-thriller edge, moderate-fast tempo, builds tension without
> going into horror territory. Suitable as underscore under narration for a
> 60-second wildlife short-form video.

---

**Why we don't automate this:** third-party "Suno APIs" (Crazyrouter, Apiframe,
etc.) exist, but they're unofficial wrappers around Suno's backend, not
Suno-sanctioned — if their access breaks, your pipeline breaks with it. Since
this step only takes ~2 minutes by hand and the prompt never changes, it's not
worth the vendor risk. Revisit this if Suno ships an official API.
