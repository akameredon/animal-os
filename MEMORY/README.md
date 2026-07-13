# MEMORY — the part designed to still make sense in 21 years

## The problem this solves
A flat log file that grows forever becomes unreadable long before year 21 —
an agent (or you) opening it would have to read years of raw noise to find
anything. This uses the same trick long-running systems always use:
**write everything, but read summaries.**

## The hierarchy

```
MEMORY/
  ALL_TIME_SUMMARY.md      <- read this FIRST, always. Kept short (under ~2
                              pages) no matter how old the repo gets.
  MILESTONES.md            <- append-only, major events only (first post,
                              first revenue, pivots, repo forked, etc.)
  logs/YYYY-MM-DD.md        <- raw, append-only, one file per day something
                              happened. Never edited after the fact, only added to.
  summaries/monthly/YYYY-MM.md  <- compressed from that month's daily logs
  summaries/yearly/YYYY.md      <- compressed from that year's monthly summaries
```

## How an agent should use this (read order, cheapest first)
1. Read `ALL_TIME_SUMMARY.md` — gives full arc in under 2 minutes, any year.
2. Read `MILESTONES.md` — the highlight reel, chronological.
3. Only if you need recent operational detail: read the last 2-3 files in
   `logs/`.
4. Only if you need a specific past period in detail: open the relevant
   `summaries/monthly/` file, and only drill into raw `logs/` from that
   window if the summary doesn't answer it.

**Never read the entire `logs/` folder start to finish.** That defeats the
point of the hierarchy and burns context for no benefit after month 2.

## How writing works (mechanical vs. judgment split)

- **Mechanical (scripts, no judgment needed):**
  `scripts/memory_log.py` appends a timestamped entry to today's log file.
  `scripts/memory_compact.py` finds daily logs older than 35 days that
  haven't been rolled into a monthly summary yet, and concatenates them into
  a staging file.

- **Judgment (agent does this, not a script):**
  Turning a month of raw daily logs into a tight monthly summary, and a
  year of monthly summaries into a yearly summary, requires actually
  understanding what mattered. An agent should read the staging file
  `memory-compaction/[YYYY-MM]-staging.md` and write
  `summaries/monthly/YYYY-MM.md` by hand (a few paragraphs: what shipped,
  what changed strategically, what the numbers were, what got learned).
  Same process one level up for yearly summaries from monthly ones.
  Same process again, rarer, for updating `ALL_TIME_SUMMARY.md` itself when
  something changes the whole trajectory (a pivot, a new repo forked off
  this one, a scale milestone).

## Who's responsible for keeping this alive
The Orchestrator (`00-orchestrator/ORCHESTRATOR_AGENT.md`) now has two new
steps: read the memory hierarchy before planning the week, and log/update
it after. See the updated Orchestrator file.
