# QP-RV-003 — Independent localization review assignment (C01-I01)

Status: ACTIVE — awaiting Owner-mediated independent Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-003
Translation task: QP-TR-003
Block: B03_drawing_tools_toolbar
QuPath version: v0.7.1
Cycle / iteration: C01 / I01 (1 of maximum 5)
Expected English source keys: 33

## Exact pinned inputs

- Reviewer role: prompts/reviewer.md @ f4794d41fbf5c39c38ba03d5742b600a2b31283d
- Browser protocol: docs/browser-execution.md @ f4794d41fbf5c39c38ba03d5742b600a2b31283d
- Terminology traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff (blob 78704de31a0216365f7d9d448237b26d952bb889)
- English source: blocks/en/B03_drawing_tools_toolbar.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366 (blob ff0e499e66340ed03e37eebdc0424d2b73550b5a)
- Exact Russian candidate: blocks/ru/B03_drawing_tools_toolbar.properties @ f4794d41fbf5c39c38ba03d5742b600a2b31283d (blob eaf19a2e71e2ae4b6ebaf51c45c06505debc2b81)
- Professional terminology index: blocks/term-usage/B03_drawing_tools_toolbar.csv @ f4794d41fbf5c39c38ba03d5742b600a2b31283d (blob e7897e124aa20f2cc5779dd1eba391187f8d2df0)
- Translator completion report: reports/QP-TR-003-C01-I01.md @ f4794d41fbf5c39c38ba03d5742b600a2b31283d (blob 94c26b3832fb80a8ee9716951d7cb4d3a8ab6b73)
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63 (blob f683f5d686c1993eada4b7649e3d9d9436193f44)
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e (blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4)
- Terminology issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff (blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a)
- Governance reference: ai-development-governance @ c76033ac998791845e9e81fe8e8c77ebcacf2183
- Only authorized report output: reviews/QP-RV-003-C01-I01.md

## Independent review scope

Review ALL 33 keys. Independently check technical resource fidelity (source/translation key count, order, duplicate/missing/extra keys, all physical lines, comments, blank lines, separators, whitespace, raw Java Properties parsing and decoded behavior, literal backslash-n, %s placeholders and Shift key identifier), semantic correctness and idiomatic Russian UI usage. Check exact candidate commit against its parent: only authorized translation, term-usage index and completion report may be added. No runtime testing claim without actual execution.

Independently reconstruct ALL professional-term occurrences across English/translated values BEFORE looking at the submitted index, then assess the claimed 17 in 17 keys. Apply docs/terminology-traceability.md for canonical term pairs, contextual fragments, compound matching, occurrence numbering, glossary blob SHA, glossary_status, usage_status and issue references. All candidate usage_status values are pending_review, not Owner-approved. Separate the individual glossary statuses from contextual usage approvals and reserve all substantive contextual approvals for Owner.

Key focus areas:
1. QP-TR-003-T01: Toolbar.setDownsample English 'Set downsample factory' likely typo versus factor; judge translation 'Задать коэффициент понижения разрешения' in light of Toolbar.message.promptDownsample/invalidDownsample, professional glossary, and actual GUI purpose. Treat upstream typo explicitly, never silently repair source or dictionary.
2. Magnification vs scale and downsample factor: professional distinctions, correctness of all descriptions, prompts and error messages, and UI brevity.
3. Drawing and selection tools: translation of move/panning/translation, rectangle/ellipse constraints, polygon/polyline, arrows (beginning/end/both), click/drag/undock/mouse behavior and Shift placeholder retention.
4. Opacity/overlay, measurement table, Viewer menu and approved UI glossary wording; inspect potential ambiguity and source errors independently.
5. QP-TR-003-T02: seventeen contextual professional occurrences awaiting Owner; identify any questionable mapping or missing occurrence and give individual or grouped recommendations.

## Reviewer publication and report contract

This review MUST use a separate ChatGPT session from the B03 Translator. Do not rely on Translator self-check or index as proof. Authorized Git mutation: create ONLY reviews/QP-RV-003-C01-I01.md on main in a single checked non-force commit after review, verifying current remote head and the published diff. No edits to source, candidate, CSV, dictionaries, earlier reports, assignment, project state or governance.

Report in English with exact candidate commit and blob evidence, source/dictionary pins, cycle/iteration, independent 33/33 coverage and index reconstruction results, technical/semantic/traceability PASS/FAIL/BLOCKED, stable IDs QP-RV-003-F01 etc, severity Critical/High/Medium/Low, exact keys, evidence, blocking flag, proposed dispositions, Owner-reserved contextual decisions, risks, limitations, overall PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER recommendation. Reviewer's PASS does not equal block acceptance. Return short Russian handoff: task, cycle/iteration, verdict, report path, published SHA; do not dispatch next iteration.
