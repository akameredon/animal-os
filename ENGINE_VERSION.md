# Engine Version

Current version: **1.4.0**

This file exists so forks can tell, at a glance, whether they're behind the
shared engine (`content-os-template`) and what changed since they forked.

## Version history

### 1.4.0 — 2026-07-13
- Added Agent 14: Platform Compliance Scanner -- runs FIRST every cycle,
  live web-searches current monetization/content policy for every platform
  the fork actually publishes to, diffs against last check, updates
  checklists in-place if policy changed, can block a topic before it ships.
- Added `scripts/scaffold_policy_check.py` -- mechanical scaffolding for
  the dated policy-check log, auto-detects active platforms from tracker.csv.
- Added `09-multi-account/MULTI_ACCOUNT_SETUP.md` -- verified guidance for
  running the animal/crime/explainer forks as separate accounts per
  platform using each platform's official multi-account tooling (YouTube
  Brand Accounts, TikTok native switcher, Meta Business Suite) -- and an
  explicit steer away from antidetect-browser/account-farming services,
  which exist for 20-100+ account operations and add unneeded risk at 3-account scale.

### 1.3.0 — 2026-07-13
- Added `08-monetization/` module: YouTube AI monetization checklist
  (disclosure toggle, anti-"inauthentic content" format-variation rules,
  YPP eligibility thresholds) and course/WhatsApp upsell templates with an
  honesty guardrail against unsubstantiated outcome claims.
- Compliance Guardian and Caption Writer agents updated to enforce both.

### 1.2.0 — 2026-07-12
- Added subscribe/follow + newsletter CTA to NotebookLM narration prompt,
  CapCut end-card, and every caption template (three touchpoints per video).
- Added `skills/performance-analysis/GROWTH_MODEL.md` -- enforces
  views × conversion-rate math, blocks flat "X subs per video" projections.
- Tracker CSV now captures views/subs-gained/conversion-rate per topic.

### 1.1.0 — 2026-07-12
- Added long-term memory system (`MEMORY/` hierarchy, `memory_log.py`,
  `memory_compact.py`), Orchestrator now reads/writes memory each run.

### 1.0.0 — 2026-07-12
- Initial engine: orchestrator, 13 agents, 12 skills, weekly generator script,
  niche config pattern.
