# Project State

Context ID: qupath-ru-localization
Stage: Initial localization — source decomposition complete
Lifecycle: Active
Owner: repository owner
Lead Orchestrator: assigned by Owner; governance context registered

## Authoritative artifacts
- AGENTS.md: project rules
- prompts/translator.md: approved translator initialization prompt
- prompts/translation-assignment.md: reusable assignment template
- blocks/term-usage/: per-block professional terminology usage indexes
- source/: designated English baseline: source/qupath-gui-strings.properties (QuPath v0.7.1)
- dictionaries/: UI and professional terminology imported byte-for-byte; Owner approved both files on 2026-12-10 at 817c4623f5e0bc02ea03752579785180a3547d63; format issue remains open
- blocks/en/ and blocks/ru/: source and translated blocks
- delta/: release change analysis
- dist/: complete localization deliverable

## Orchestration state
Owner approved lightweight structure, initial translation followed by incremental release maintenance, and separate ChatGPT sessions for blocks. Translator role and assignment template approved by Owner. No translation tasks dispatched. Block inventory: blocks/README.md; 21 logical blocks, 24 work units, 894 unique keys. Exact source reconstruction verified before publication. Upstream baseline: QuPath v0.7.1, commit e0df3f61c833a728e72a79d388251fcbb2c9a0be, source blob 34cdde097af66e4f44b72d86c2442dde48e60708. No release or verification claimed.

Next: resolve the known CSV format blocker before dispatching translation tasks. Both dictionaries are Owner-approved; individual proposed entries remain subject to escalation. Professional glossary Annotation row has an unquoted comma in its context field; preserve imported originals until correction is authorized. Preferences → Предпочтения is already present in the UI glossary and approved by Owner. Build script follows source analysis. Upstream submission requires Owner approval.
