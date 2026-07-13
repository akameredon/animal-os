# CapCut Template Settings (set once, reuse every video)

Save a CapCut project called **"Animal-OS-Master"** with these settings locked
in. Every week, duplicate it and swap in the new video/music/text — don't
rebuild from scratch.

## Canvas
- 1080 x 1920 (9:16 vertical)

## Safe zones
- Keep hook text and key visuals between 150px and 1770px vertically
  (avoid top/bottom 150px — platform UI overlaps there)
- Upper third (0–640px): reserved for hook text
- Middle/lower two-thirds (640–1920px): subject/video content

## Font
- Poppins Bold or Montserrat Bold (CapCut built-in library)
- Hook text: 60–80pt
- Body/fact text (if used): 40–50pt
- Style: White fill, black stroke 8–10px (or dark semi-transparent box behind text)

## Animation
- Hook text: "Pop" or "Rise" in-animation, 0–1.5s
- Hold hook text 3–4s, then shrink to smaller persistent title or fade

## Audio
- NotebookLM narration: primary track, full volume
- Suno instrumental: background track, ducked to ~15-20% under narration
  (CapCut's auto-ducking feature works fine for this — enable it once, save
  as part of the template)

## Source citation
- Small text, bottom-left, low opacity: "Source: [citation from verified-facts file]"
- On screen for the full video (doesn't need animation)

## End-card CTA (new — final 3-4 seconds of every video)
- Text overlay: "Follow for more" or "New one every week" + subscribe icon
  (CapCut has a built-in subscribe-button sticker/animation — use it)
- Placement: centered, appears at the same moment the narration's spoken
  CTA lands (see `02-notebooklm/PROMPT_TEMPLATE.md` — narration includes a
  one-line CTA at the end; sync the overlay to it rather than adding it as
  a disconnected afterthought)
- Keep it on screen until the video ends — don't fade it early

## AI-disclosure label
- Required by TikTok/YouTube/Meta policy when using AI narration/visuals.
- Add as a small persistent tag or use the platform's native "AI-generated
  content" toggle at upload time (check current requirements per platform).

## Export
- 1080x1920, H.264, highest quality preset
- File naming: `[animal-name]_v1.mp4` — saved to `downloads/[animal-name]/final/`
