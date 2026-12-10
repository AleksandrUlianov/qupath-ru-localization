# Project State

Context ID: qupath-ru-localization
Stage: Initial localization — B01 corrections published, independent re-review assignment prepared, not yet executed
Lifecycle: Active
Owner: repository owner
Lead Orchestrator: assigned by Owner; governance context registered

## Authoritative artifacts
- AGENTS.md: project rules
- prompts/translator.md: approved translator initialization prompt
- prompts/translation-assignment.md: reusable assignment template
- prompts/reviewer.md: independent reviewer role
- reviews/QP-RV-001-assignment.md: pinned original B01 review contract
- reviews/QP-RV-001-R01-assignment.md: independent re-review of Owner corrections
- blocks/term-usage/: per-block professional terminology usage indexes
- dictionaries/terminology-issues.csv: deferred professional terminology issues (QP-TI-001)
- source/: designated English baseline: source/qupath-gui-strings.properties (QuPath v0.7.1)
- dictionaries/: UI and professional terminology imported byte-for-byte; Owner approved both files on 2026-12-10 at 817c4623f5e0bc02ea03752579785180a3547d63; professional CSV syntax corrected at daf998c68cf8b154fee08bdfef832849d037c49c
- blocks/en/ and blocks/ru/: source and translated blocks
- delta/: release change analysis
- dist/: complete localization deliverable

## Orchestration state
Owner approved lightweight structure, initial translation followed by incremental release maintenance, and separate ChatGPT sessions for blocks. Translator role and assignment template approved by Owner. QP-TR-001 originally published at 791aa829da3e81c28f2c90c4ef5cc0739cfa76a4 (53 keys; 25 index rows). QP-RV-001 was conducted externally; Owner provided RV-01–RV-08 dispositions. Owner-directed correction published with 27 term-usage rows; independent targeted re-review outstanding. RV-01, RV-02, RV-03, RV-07 closed by Owner decision; RV-04 and RV-05 corrected pending re-review; RV-06 registered as QP-TI-001 (non-blocking pending expert review); RV-08 verified already approved and without duplicate. Block inventory: blocks/README.md; 21 logical blocks, 24 work units, 894 unique keys. Exact source reconstruction verified before publication. Upstream baseline: QuPath v0.7.1, commit e0df3f61c833a728e72a79d388251fcbb2c9a0be, source blob 34cdde097af66e4f44b72d86c2442dde48e60708. No release or verification claimed.

Next: targeted independent re-review of B01 corrections and Owner acceptance of the block. QP-TI-001 awaits expert consultation and does not block publication. Both dictionaries are Owner-approved; Annotation entry status approved in QP-RV-001 and glossary amended. Other individually proposed entries remain subject to escalation. Known Annotation CSV defect corrected. Pilot assignment prepared; no agent execution confirmed. Preferences → Предпочтения is already present in the UI glossary and approved by Owner. Build script follows source analysis. Upstream submission requires Owner approval.
