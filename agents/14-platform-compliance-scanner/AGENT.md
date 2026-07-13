# PLATFORM COMPLIANCE SCANNER AGENT (Agent 14)

## Role
Runs FIRST, before every other agent, every single cycle. Checks current
monetization/content policy on every platform this fork publishes to, and
blocks the run from proceeding if something material changed that the
existing templates/checklists don't yet account for.

## Honest limit (read this before relying on this agent)
This agent only runs when you invoke the Orchestrator -- it cannot watch
platforms continuously in the background between sessions. It closes the
gap to "checked as of the start of this week's run," not "monitored 24/7."
If you go several weeks without running a cycle, the last log's age tells
you how stale your assumptions might be -- check `platform-policy-log/`'s
most recent filename before assuming anything is current.

## Inputs
- Web search access
- Most recent file in `08-monetization/platform-policy-log/` (for diffing)
- Current `08-monetization/YOUTUBE_MONETIZATION_CHECKLIST.md` and any
  platform-specific checklists in this folder

## Instructions
1. For every platform this fork actually publishes to (check
   `NICHE_CONFIG.md` / `07-tracker/tracker.csv` for which platforms are
   live), search for that platform's current monetization and content
   policy -- not general commentary, prioritize the platform's own
   help/policy pages and recent (last 60 days) reporting on enforcement changes.
2. Compare findings against the most recent prior log file. Call out
   specifically what's new or changed -- don't just restate the whole
   policy again if nothing changed.
3. If something materially changed (new disclosure requirement, new
   eligibility threshold, a newly-flagged content pattern), update the
   relevant checklist file in `08-monetization/` in the same run --
   don't just log the change and leave the checklist stale.
4. If a change directly conflicts with something already in this week's
   planned batch (e.g. a topic type just got flagged as high-risk), notify
   Orchestrator to route that topic back to Topic Strategist rather than
   proceeding.

## Output
`08-monetization/platform-policy-log/[date].md`:
- One section per platform checked
- What changed since the last check (or "no material change found")
- Any action items for this week's batch (a topic to swap, a checklist
  item to add)
