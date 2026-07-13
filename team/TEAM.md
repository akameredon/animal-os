# The Team

This repo simulates a small content studio as files an agent (Claude Code,
Cursor, etc.) can read and act as. You are the founder/editor. The
Orchestrator runs the weekly cycle; 13 subagents each own one job and hand
off to the next.

## Org chart (handoff order)

```
Orchestrator
  -> Platform Compliance Scanner (runs FIRST, every cycle -- live policy check)
  -> Trend Scanner        (what's moving right now, in and beyond animals)
  -> Competitor Monitor   (what the big niche channels are doing / getting wrong)
  -> Topic Strategist     (decides THIS week's topics -- not locked to any list)
  -> Researcher           (deep, wide research per chosen topic)
  -> Fact Checker         (kills anything unverifiable before it goes further)
  -> Scriptwriter         (hook, NotebookLM prompt, structure)
  -> Audio Director       (Suno prompt)
  -> Visual Director      (thumbnail prompt)
  -> Editor               (CapCut assembly instructions)
  -> Caption Writer       (platform captions, repurposed formats)
  -> Distribution Manager (posting order/timing across platforms)
  -> Analytics Strategist (reads last week's numbers, feeds Topic Strategist)
  -> Compliance Guardian  (runs alongside every stage, can veto/flag anything)
```

## Why this beats boxing yourself into "5 animals"

The Topic Strategist and Trend Scanner run *every* week before research
starts. Nothing is hardcoded. The list of past topics
(`00-orchestrator/topic-history.md`) exists only so the Strategist avoids
repeats and can spot patterns in what's working -- it's a memory, not a cage.

## Human-in-the-loop points (unavoidable, kept minimal)

Only three moments need your hands, every single week, same as before:
paste-and-generate in NotebookLM, paste-and-generate in Suno, assemble in
CapCut. Everything upstream and downstream of those three clicks is agent work.

## Honest scope note

This is a solo-operator studio-in-a-box, not a 50-person media company. The
goal is to be the most *accurate and differentiated* voice in this niche, not
to out-produce teams with dedicated staff and years of audience trust. Depth
and trust compound; raw volume without it usually doesn't.
