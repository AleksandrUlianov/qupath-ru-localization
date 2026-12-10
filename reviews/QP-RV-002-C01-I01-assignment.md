# QP-RV-002 — Independent review assignment (C01-I01)

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch.
Context ID: qupath-ru-localization
Task: QP-RV-002
Translation task: QP-TR-002
QuPath version: v0.7.1
Block: B02_analysis_dialogs_general
Cycle / iteration: 1 / 1
Expected source keys: 20

## Authoritative inputs (pinned)

- Reviewer initialization: prompts/reviewer.md @ da21b7209d8446c10a157eaa314f08dabf5ff00c
- Browser handoff protocol: docs/browser-execution.md @ da21b7209d8446c10a157eaa314f08dabf5ff00c
- Review assignment template: prompts/review-assignment.md @ da21b7209d8446c10a157eaa314f08dabf5ff00c
- Traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff
- Source: blocks/en/B02_analysis_dialogs_general.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366 (blob b07b968a17752852d0f96617407d032374d72203)
- Candidate: blocks/ru/B02_analysis_dialogs_general.properties @ da21b7209d8446c10a157eaa314f08dabf5ff00c (blob 02eb7b6ab59a368a517ad0b6bb1205f999e1b311)
- Candidate terminology index: blocks/term-usage/B02_analysis_dialogs_general.csv @ da21b7209d8446c10a157eaa314f08dabf5ff00c (blob 24e6b30dbcc8542f31914b8dcca41e3b9a16265e)
- Translator completion report: reports/QP-TR-002-C01-I01.md @ da21b7209d8446c10a157eaa314f08dabf5ff00c (blob 64a6d3f2b5c74dcf5751bf097f146c53a0a32eda)
- UI dictionary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63 (blob f683f5d686c1993eada4b7649e3d9d9436193f44)
- Professional dictionary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e (blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4)
- Issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff
- Governance: ai-development-governance @ c76033ac998791845e9e81fe8e8c77ebcacf2183
- Exact report output: reviews/QP-RV-002-C01-I01.md

## Scope and independent checks

Independently review **all 20 keys** for technical integrity, semantics, natural Russian and UI suitability. Do not accept the Translator's report as independent verification. Reconstruct professional terminology occurrences from source/target before checking the submitted nine-row index. Verify exact file structure, ordering, comments, whitespace, placeholders, and literal backslash-n token in AnalysisPane.switchText; distinguish runtime decoding from raw file syntax. Compare publication commit with its parent and check the three authorized files only.

Specific findings to assess:
1. QP-TR-002-T01: Detection as object category: Detections → Обнаруженные объекты versus glossary process-oriented Обнаружение объектов. Determine whether contextual use is correct; do not alter glossary.
2. QP-TR-002-T02: nine occurrences marked pending_review. Assess each against context, dictionaries and contract; identify any Owner contextual decisions required. Reviewer cannot promote statuses or approve an Owner-reserved usage.
3. Check translation of Command history, Workflow, TMA cores, Tiles and undocking guidance for source fidelity and UI clarity.
4. Confirm there are no missing occurrences, incorrect source/translated fragments, unsupported issue links or other structural/semantic defects.

## Reviewer permissions and deliverable

Reviewer is independent from Translator. Authorized Git mutation is **only creation** of reviews/QP-RV-002-C01-I01.md on main after completing review; use a single non-force checked commit, verify that no unrelated files changed. Do NOT change source, candidate, terminology CSV, dictionaries, task assignment, state, governance or other reports. If concurrent changes prevent safe publication, report BLOCKED; do not overwrite.

Durable report in English, with Review Task ID, cycle/iteration, exact pinned candidate SHA, 20-key coverage, technical/semantic/traceability PASS/FAIL/BLOCKED, independent index reconstruction and counts, stable finding IDs (QP-RV-002-F01 etc), severity, affected keys, evidence, blocking flag, proposed disposition, Owner-reserved questions, overall PASS/FAIL/BLOCKED and recommendation ACCEPT/REVISE/DEFER. Distinguish verified defects from unresolved decisions and reported limitations; no invented runtime/UI test evidence.

Return a short Russian handoff: QP-RV-002, C01-I01, verdict, published report path and commit SHA. Do not approve B02 or launch another iteration. Lead Orchestrator coordinates corrections and Owner acceptance.
