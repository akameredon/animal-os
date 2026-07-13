# SKILL: NotebookLM Prompting

Used by: Scriptwriter agent

## Rule
Always include the guardrail language: "no unverified claims, no fictional
or invented elements, no dramatized 'footage' claims." This is not optional
boilerplate -- it's the mechanism that keeps AI-generated narration from
drifting into fabrication.

## Template
See `02-notebooklm/PROMPT_TEMPLATE.md`. Fill topic name and tone only --
don't rewrite the guardrail sentence.

## Manual step (unavoidable -- no reliable public API)
Paste into NotebookLM's Studio > Short Video Overview custom prompt box,
generate, download.
