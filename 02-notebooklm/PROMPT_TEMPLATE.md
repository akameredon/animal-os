# NotebookLM Custom Prompt Template

Paste your source PDF into NotebookLM once (the whole batch document).
Then for each topic, use Studio → Short Video Overview → custom prompt box
with this filled-in template:

---

> Create a 60-second video specifically about the [TOPIC NAME] from the
> document. Focus on the "Mind-Blowing Facts" section. Keep every claim
> grounded exactly as written in the source — no unverified claims, no
> fictional or invented elements, no dramatized "footage" claims. Tone: fast-
> paced, authoritative, conversational, perfect for a vertical mobile format.
> End the narration with a brief, natural call-to-action: invite the viewer
> to follow/subscribe for more videos like this one, in one short sentence —
> don't let the CTA feel bolted-on or break the pacing.

---

## Filled example — Solenodon

> Create a 60-second video specifically about the Solenodon from the document.
> Focus on the "Mind-Blowing Facts" section. Keep every claim grounded exactly
> as written in the source — no unverified claims, no fictional or invented
> elements, no dramatized "footage" claims. Tone: fast-paced, authoritative,
> conversational, perfect for a vertical mobile format. End the narration with
> a brief, natural call-to-action: invite the viewer to follow/subscribe for
> more videos like this one, in one short sentence — don't let the CTA feel
> bolted-on or break the pacing.

**Manual step:** paste → click Generate → download the .mp4 to your local
`downloads/[topic-name]/` folder.

## Why this matters more than it seems
Subscriber growth is views × conversion rate. A natural CTA typically lifts
conversion meaningfully — but it doesn't replace the need to also grow
views. Track both in `07-tracker/tracker.csv`, not just one or the other.
