# QP-RV-007 — Independent localization review C01-I01

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-007; translation task: QP-TR-007
Block: B07_edit_tools_menu
QuPath: v0.7.1; cycle 1, iteration 1 of 5
Scope: full first-iteration independent technical, semantic, UI terminology, and professional terminology-traceability review.

## Pinned evidence
- Assignment: assignments/QP-TR-007-C01-I01.md @ 03fcb92f9a151e0f142b1d91723a3749fb38a8fd, blob 37b271772bdf0c8eb785fd43720b9cfd452cc339.
- Candidate commit: 3aaee939b5be3c61629fffebb7867a2055bd6e53; parent 03fcb92f9a151e0f142b1d91723a3749fb38a8fd.
- Source: blocks/en/B07_edit_tools_menu.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366, blob 5a00b777dd45f9b67a85c2859a2d831f83ae9946.
- Russian candidate: blocks/ru/B07_edit_tools_menu.properties @ candidate, blob 8d3a6c54230d29511551f8eaed2393eb568ff761.
- Professional usage index: blocks/term-usage/B07_edit_tools_menu.csv @ candidate, blob b916fefff56af081d4fe0b2f98776e03ac17a589.
- Translator report: reports/QP-TR-007-C01-I01.md @ candidate, blob 7d835ba64f45e36d526d3407ffe69ab8144671ff.
- Normative traceability: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff, blob 78704de31a0216365f7d9d448237b26d952bb889.
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e, blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63, blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; QP-TI-001 unrelated/nonblocking.
- Governance and reviewer protocol: AGENTS.md, prompts/reviewer.md, docs/browser-execution.md @ 03fcb92f9a151e0f142b1d91723a3749fb38a8fd.
- Accepted prior contextual glossary decisions may be consulted (B01–B06), without assuming blanket approval for B07 usages.

## Required independent review
1. Independently compare all 25 English/Russian resource key-value pairs, exact key order/uniqueness, comments and whitespace, 33 physical split lines including terminal newline, separators, protected GeoJSON/RGB/QuPath, and each of the nine literal backslash-n escape sequences in its original value. Check layout, source typos and no malformed Java Properties data. Do not claim runnable Java Properties.load verification unless executed.
2. Independently assess Russian UI language and semantics of all 25 keys: Undo/Redo limitations and performance threshold; selected vs annotation objects, clipboard and GeoJSON; current viewer RGB rendering versus original pixel values; main-window content vs main-window screenshot (overlapping windows included/excluded); full screenshot; Paste GeoJSON vs text to script editor; paste objects to current plane/Z-slice/timepoint and creation of fresh object IDs; Reset Preferences. Preserve approved UI glossary 'Preferences -> Предпочтения'.
3. Independently reconstruct professional terminology from English SOURCE values and approved glossary BEFORE inspecting the index. Validate all source uses including compound precedence, canonical term pairs, morphological fragments, complete unambiguous target mapping of repeated words, 15 claimed rows across 9 property keys and 7 terms, 11 CSV columns and correct blob SHA, term-scoped occurrence ordinals/source order, every glossary_status approved and usage_status pending_review, empty issue references. Explicitly inspect repeated 'objects' in Action.Edit.paste.description and Action.Edit.pasteToCurrentPlane.description, plus Annotation object compounds.
4. Independently dispose Translator observations T01–T05: contextual Plane -> 'плоскость' despite Z-slice and timepoint detail; Annotation object compound; full-screen screenshot scope versus main-window screenshot; repeated Object target attribution and naturalness; Preferences vs other colloquial alternatives. Evaluate whether 'текущие Z-срез и временную точку' is idiomatic/correct Russian case agreement; if not, record an actionable semantic/linguistic finding with severity.
5. Verify the candidate commit has only the two authorized new deliverables and immutable completion report, no changes to source/dictionaries/previous blocks/state. Record PASS/FAIL/BLOCKED for technical, semantic, UI glossary, professional index and publication scope. Record stable finding IDs QP-RV-007-F01 onwards with affected key, severity, blocking flag, evidence, precise remediation; risks/limits separately. State recommendation ACCEPT/REVISE/DEFER and actual test limitations.

## Publication authorization
Publish ONLY immutable English reviews/QP-RV-007-C01-I01.md, in a checked non-force main commit. Do not modify translations, indices, dictionaries, governance, assignments or project state. Independent PASS/recommendation does not accept B07 or approve its 15 contextual usages; those require explicit Owner decision. Return concise Russian handoff with overall verdict, recommendation, findings/risks, report path and published commit SHA. Do not start another translation iteration.
