# SKILL: Suno Prompting

Used by: Audio Director agent

## Rule
Instrumental only, no vocals -- background music must never compete with
narration. Classify tone first (calm-mysterious / tense-urgent /
whimsical-odd), then use the matching variant from
`03-music/SUNO_PROMPT_TEMPLATE.md`.

## Manual step (unavoidable -- no official public API)
Third-party Suno API wrappers exist but are unofficial and carry vendor
risk (they can break if Suno changes access terms). Paste-and-generate by
hand at suno.com remains the reliable path; revisit only if Suno ships an
official API.
