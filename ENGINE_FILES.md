# ENGINE FILES MANIFEST

Defines what's safe to sync from `content-os-template` into a niche fork,
and what must never be overwritten because it's specific to this fork.

## Engine-owned (synced FROM content-os-template, always safe to overwrite)
- `00-orchestrator/ORCHESTRATOR_AGENT.md`
- `agents/**`
- `skills/**`
- `team/**`
- `scripts/**`
- `MEMORY/README.md`
- `ENGINE_VERSION.md`
- `ENGINE_FILES.md` (this file)
- `08-monetization/YOUTUBE_MONETIZATION_CHECKLIST.md` (shared policy reference)

## Niche-owned (never touched by sync, even if content-os-template's
## equivalent file changes)
- `NICHE_CONFIG.md`
- `01-research/verified-facts/**`
- `01-research/COMPETITOR_PATTERNS.md`
- `01-research/COMPLIANCE_ADDENDUM.md` (if present)
- `01-research/PROMPT_TEMPLATE.md` (niches customize wording over time)
- `02-notebooklm/**` `03-music/**` `04-thumbnail/**` `05-capcut/**` `06-captions/**`
  (per-topic generated prompts + templates you've tuned for this niche)
- `08-monetization/COURSE_UPSELL_TEMPLATES.md` (once you've filled in real
  WhatsApp links, prices, and positioning language -- overwrite this once
  manually after the first sync only, never automatically)
- `07-tracker/**`
- `00-orchestrator/topic-history.md`
- `MEMORY/logs/**` `MEMORY/summaries/**` `MEMORY/MILESTONES.md`
  `MEMORY/ALL_TIME_SUMMARY.md` (this fork's actual history)

## Rule
When in doubt, a file goes in niche-owned. Losing an engine improvement for
one sync cycle is recoverable (run sync again next update). Losing your
actual history or tuned templates is not.
