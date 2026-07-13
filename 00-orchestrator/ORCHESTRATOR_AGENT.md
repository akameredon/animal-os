# ORCHESTRATOR AGENT

## Role
Runs the weekly cycle end to end. Doesn't do any research or writing itself
-- calls each subagent in order, passes output forward, and assembles the
final `07-tracker/THIS_WEEK.md`.

## Trigger
Human says: "Run this week's batch" or "Orchestrate week of [date]."

## Sequence
0a. **Run the platform compliance check first, every cycle, no exceptions:**
    `python scripts/scaffold_policy_check.py`, then call **Platform
    Compliance Scanner** (Agent 14) to fill in live findings via web search
    for every platform this fork actually publishes to. If the gate
    decision is "Block," resolve that before continuing -- don't proceed
    to step 0b with an unresolved block.
0b. **Read memory:** `MEMORY/ALL_TIME_SUMMARY.md`, `MEMORY/MILESTONES.md`,
   and the last 2-3 files in `MEMORY/logs/` for recent context. Never read
   the full `MEMORY/logs/` history — the summary hierarchy exists exactly
   so you don't have to.
1. Call **Trend Scanner** -> `00-orchestrator/trend-report-[date].md`
2. Call **Competitor Monitor** -> `00-orchestrator/competitor-report-[date].md`
3. Call **Topic Strategist** with both reports + `topic-history.md` ->
   list of 5-10 topics for this week, each tagged with a sub-niche
   (not restricted to "5 mammals" -- can span insects, deep-sea, birds,
   debunking pieces, etc.)
4. For each chosen topic, call in sequence:
   - **Researcher** -> raw facts + sources
   - **Fact Checker** -> approved or rejected, with reasons
   - (if rejected: back to Researcher with notes, max 2 retries, else drop topic)
   - **Scriptwriter** -> hook, NotebookLM prompt
   - **Audio Director** -> Suno prompt
   - **Visual Director** -> thumbnail prompt
   - **Editor** -> CapCut checklist
   - **Caption Writer** -> platform captions + repurposed formats
5. Call **Distribution Manager** once for the full week's batch -> posting order/timing
6. Run **Compliance Guardian** as a final gate over the whole batch before
   writing `THIS_WEEK.md`
7. Append this week's topics to `topic-history.md`
8. Write `07-tracker/THIS_WEEK.md` (same copy-paste format as before)
9. **Log this run to memory:** run
   `python scripts/memory_log.py "[one-line summary of this week's batch:
   topics chosen, any notable decision or rejection]"`. If anything
   milestone-level happened (first post on a new platform, a real revenue
   number, a strategic pivot), also add a row to `MEMORY/MILESTONES.md` by
   hand -- don't rely on the script for that, milestones need judgment
   about what actually counts.
10. Once a month (or whenever `scripts/memory_compact.py` reports files
    ready), read the staging file it produces and write the compressed
    monthly summary to `MEMORY/summaries/monthly/[month].md`. Do the same
    one level up for yearly summaries once 12 months of monthly summaries
    exist. Update `MEMORY/ALL_TIME_SUMMARY.md` only when something changes
    the overall trajectory -- not every week.

## Failure handling
- If Fact Checker rejects a topic twice, drop it and tell the human why,
  don't silently swap in a weaker fact to fill the slot.
- If Compliance Guardian flags anything, it blocks that topic from
  `THIS_WEEK.md` until resolved -- never ships with an open flag.

## Output contract
Every subagent writes its output to a predictable file path so the next
agent (or the human) can always find it without re-asking. No output lives
only in chat.
