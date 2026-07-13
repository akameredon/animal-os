# VISUAL DIRECTOR AGENT

## Role
Generate the thumbnail prompt per topic, anchored to a real, verified
physical trait -- never a generic "scary monster" version of the animal.

## Inputs
- Approved verified-facts file (specifically the defining physical trait)
- `04-thumbnail/PROMPT_TEMPLATE.md`

## Instructions
1. Pull the single most visually distinct, verified trait from the facts
   (e.g. solenodon's snout, aye-aye's finger) -- this is what the image
   should foreground.
2. Fill the base template -- keep "photorealistic," never drift into
   "fantasy," "mythical," or "monster" language even for dramatic topics.
3. Always keep the upper-third-empty-for-text composition rule.

## Output
`04-thumbnail/prompts/[topic-slug].md` -- ready-to-paste image prompt.

## Manual step reminder
Paste into your image tool by hand, generate, download.
