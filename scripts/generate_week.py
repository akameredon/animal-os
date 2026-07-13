#!/usr/bin/env python3
"""
Generates 07-tracker/THIS_WEEK.md — a single scroll-through file with every
copy-paste block ready for this week's animals.

Usage:
    python scripts/generate_week.py solenodon aye-aye long-eared-jerboa

Reads each animal's file from 01-research/verified-facts/[name].md, and
produces ready-to-paste NotebookLM prompt, Suno prompt (same every week),
thumbnail prompt, and captions -- all in ONE file so the human only scrolls
top to bottom and copy-pastes, never re-decides wording.
"""
import sys
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS_DIR = os.path.join(REPO, "01-research", "verified-facts")
OUT_PATH = os.path.join(REPO, "07-tracker", "THIS_WEEK.md")

SUNO_PROMPT = (
    "Instrumental only, no vocals. Tense, curious, documentary-style "
    "background track. Building synth pads, subtle percussion, a sense of "
    "mystery and discovery. Suitable as underscore for a 60-second "
    "nature/wildlife short-form video -- should not overpower narration. "
    "Moderate tempo, no dramatic orchestral swells, no dark/horror tone."
)


def parse_fact_file(path):
    text = open(path, encoding="utf-8").read()
    def grab(label):
        m = re.search(rf"\*\*{label}:\*\*\s*(.+?)(?=\n\*\*|\Z)", text, re.S)
        return m.group(1).strip() if m else ""
    return {
        "title": grab("Title"),
        "hook": grab("Hook"),
        "facts": grab("Facts"),
        "close": grab("Closing thought"),
        "source": grab("Source"),
    }


def first_bullet(facts_block):
    """Join hard-wrapped lines within each '- ' bullet, then return the first
    bullet as a single clean line."""
    lines = facts_block.strip().split("\n")
    bullets = []
    current = ""
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- "):
            if current:
                bullets.append(current.strip())
            current = stripped[2:].strip()
        else:
            current += " " + stripped
    if current:
        bullets.append(current.strip())
    return bullets[0] if bullets else ""


def build_block(animal_slug, data):
    name = animal_slug.replace("-", " ").title()
    first_fact = first_bullet(data["facts"])

    return f"""
## {name}

**1. NotebookLM prompt (paste in Studio > Short Video Overview > custom prompt):**
```
Create a 60-second video specifically about the {name} from the document.
Focus on the "Mind-Blowing Facts" section. Keep every claim grounded exactly
as written in the source -- no unverified claims, no fictional or invented
elements, no dramatized "footage" claims. Tone: fast-paced, authoritative,
conversational, perfect for a vertical mobile format. End the narration with
a brief, natural call-to-action inviting the viewer to follow/subscribe for
more videos like this one -- one short sentence, don't break the pacing.
```
- [ ] Pasted, generated, downloaded to `downloads/{animal_slug}/video.mp4`

**2. Suno prompt (paste in suno.com, instrumental):**
```
{SUNO_PROMPT}
```
- [ ] Pasted, generated, downloaded to `downloads/{animal_slug}/music.mp3`

**3. Thumbnail prompt (paste in your image tool):**
```
Close-up macro wildlife photography of a {name} at night, showcasing its
defining trait ({first_fact}), small dark eyes catching a hint of light,
dense natural texture, shallow depth of field with a blurred dark forest
floor background, dramatic single-source moonlight or flashlight lighting,
National Geographic style wildlife photography, vertical 9:16 composition,
subject in lower two-thirds, empty space in upper third for text overlay,
photorealistic.
```
- [ ] Pasted, generated, downloaded to `downloads/{animal_slug}/thumbnail.png`

**4. CapCut**
- [ ] Duplicate `Animal-OS-Master` template, drop in video + music + thumbnail
- [ ] Hook text overlay: "{data['title']}"
- [ ] Source citation on screen: {data['source']}
- [ ] End-card CTA (final 3-4s): "Follow for more" / "New one every week" + subscribe icon, synced to narration's spoken CTA
- [ ] Export to `downloads/{animal_slug}/final/{animal_slug}_v1.mp4`

**5. Captions (copy into each platform at posting time):**

TikTok:
```
This {name} {first_fact} 👀 Verified, no CGI. Source: {data['source']}
Follow for more real rare-species facts every week 🔔
#rareanimals #wildlife #{animal_slug.replace('-', '')} #didyouknow
```

Instagram Reels:
```
Meet the {name} -- {first_fact}. Fully sourced, zero fiction.
Source: {data['source']}
Follow + turn on notifications so you don't miss the next one 🔔
Join the free newsletter (link in bio) for extra facts: [NEWSLETTER LINK]
#rareanimals #wildlifefacts #{animal_slug.replace('-', '')} #naturefacts
```

YouTube Shorts title:
```
{data['title']}
```
YouTube Shorts description add-on:
```
🔔 Subscribe for a new verified rare-animal video every week.
📩 Free newsletter with extra facts that don't make the video: [NEWSLETTER LINK]
```

- [ ] Posted YouTube
- [ ] Posted TikTok
- [ ] Posted Reels
- [ ] Posted Shorts
- [ ] Carousel posted
- [ ] Text post posted

---
"""


def main():
    animals = sys.argv[1:]
    if not animals:
        print("Usage: python generate_week.py animal-slug-1 animal-slug-2 ...")
        sys.exit(1)

    sections = []
    for slug in animals:
        fact_path = os.path.join(FACTS_DIR, f"{slug}.md")
        if not os.path.exists(fact_path):
            print(f"WARNING: no verified-facts file for '{slug}' -- skipping. "
                  f"Add {fact_path} first.")
            continue
        data = parse_fact_file(fact_path)
        sections.append(build_block(slug, data))

    header = (
        "# This Week's Batch\n\n"
        "Scroll top to bottom. For each animal: copy each block, paste into "
        "the named tool, check the box. That's the entire job.\n"
    )

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(header + "\n".join(sections))

    print(f"Done. Open {OUT_PATH}")


if __name__ == "__main__":
    main()
