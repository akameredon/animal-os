# Animal Content OS — Multi-Agent Studio

A cloneable content studio, not a fixed list of animals. An Orchestrator runs
13 subagents through a weekly cycle: trend-scanning, competitor gap
analysis, topic strategy, deep research, fact-checking, scripting, audio,
visuals, editing, captions, distribution, analytics, and compliance.
Works in Claude Code, Cursor, VS Code + Copilot, or Codex.

## Why this doesn't box you into "5 animals"

Nothing is hardcoded. The **Topic Strategist** (`agents/03-topic-strategist/`)
picks this week's topics fresh, informed by the **Trend Scanner** and
**Competitor Monitor**, and can range across mammals, birds, insects,
marine life, or debunk-format pieces. `00-orchestrator/topic-history.md` is
a memory to avoid repeats, not a cage.

## Start here
- `team/TEAM.md` — org chart and how the 13 agents hand off to each other
- `00-orchestrator/ORCHESTRATOR_AGENT.md` — the weekly run sequence
- `agents/` — one AGENT.md per subagent (role, inputs, instructions, output)
- `skills/` — one SKILL.md per reusable capability, referenced by multiple agents

## What still requires a human (and why)

NotebookLM, CapCut, and Suno have no reliable public API. These three steps
stay manual on purpose — everything else in the pipeline is agent work:

| Tool | What you do | Time it takes |
|---|---|---|
| NotebookLM | Paste the generated prompt, click Generate, download the video | ~2 min/topic |
| Suno | Paste the generated style prompt, click Create, download the MP3 | ~2 min/topic |
| CapCut | Drop video + music into the saved template project, export | ~5 min/topic |

## Weekly workflow (the only steps you do)

1. Open this repo in Claude Code / Cursor / VS Code.
2. Say: **"Run this week's batch"** — the Orchestrator runs all 13 agents in
   sequence and writes `07-tracker/THIS_WEEK.md`.
3. Go down that single file top to bottom: paste NotebookLM prompt →
   generate → download. Paste Suno prompt → generate → download. Drop both
   into the CapCut template → export. Paste captions when posting.
4. Check off each topic as you finish it.
5. After posting, drop view counts into `07-tracker/tracker.csv` — the
   Analytics Strategist uses this to inform next week's Topic Strategist.

## Folder map

- `00-orchestrator/` — the run sequence + topic history (memory, not a list to stick to)
- `agents/` — 13 subagents, each with a single job
- `skills/` — reusable capability modules referenced by multiple agents
- `team/` — org chart and handoff explanation
- `01-research/` — research prompt, verified facts per topic, competitor pattern log
- `02-notebooklm/` `03-music/` `04-thumbnail/` `05-capcut/` `06-captions/` —
  per-stage templates and generated per-topic prompts
- `07-tracker/` — weekly checklist, performance log, posting schedule
- `scripts/` — assembles everything above into one weekly file

## Guardrails baked in (enforced by Fact Checker + Compliance Guardian, not optional)

- No fabricated "caught on camera" claims — every fact traces to a real source.
- No blending real animals with fictional/CGI elements without clear labeling.
- Every video gets a one-line source citation on screen.
- AI-disclosure line included by default in captions.
- No named real creator/channel called out or disparaged in any output.

## Honest scope note

This is a solo-operator studio-in-a-box. The goal is to be the most
accurate, differentiated voice in this niche — not to out-produce
teams with dedicated staff and years of built-up audience trust. Depth and
verifiable accuracy compound over time; raw volume without them usually
doesn't.

