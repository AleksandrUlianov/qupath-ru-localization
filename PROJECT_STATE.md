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
- source/: designated English baseline: source/qupath-gui-strings.properties (QuPath v0.7.1)
- dictionaries/: UI and professional terminology (not yet imported or validated in this repository)
- blocks/en/ and blocks/ru/: source and translated blocks
- delta/: release change analysis
- dist/: complete localization deliverable

## Orchestration state
Owner approved lightweight structure, initial translation followed by incremental release maintenance, and separate ChatGPT sessions for blocks. Translator role and assignment template approved by Owner. No translation tasks dispatched. Block inventory: blocks/README.md; 21 logical blocks, 24 work units, 894 unique keys. Exact source reconstruction verified before publication. Upstream baseline: QuPath v0.7.1, commit e0df3f61c833a728e72a79d388251fcbb2c9a0be, source blob 34cdde097af66e4f44b72d86c2442dde48e60708. No release or verification claimed.

Next: import and reconcile the two dictionaries for validation before dispatching translation tasks. Build script follows source analysis. Upstream submission requires Owner approval.
