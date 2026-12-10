# QP-RV-004 — Limited independent re-review C01-I03

Status: ACTIVE — awaiting Owner-mediated independent Reviewer dispatch
Context ID: qupath-ru-localization
Review task: QP-RV-004
Translation task: QP-TR-004
Block: B04_overlay_actions (QuPath v0.7.1)
Cycle / iteration: C01-I03 (iteration 3 of maximum 5)
Scope: QP-RV-004-F02 closure and QP-RV-004-F01 non-regression, not a new exhaustive B04 review.

## Immutable evidence and pins

- Project and Reviewer role: AGENTS.md, prompts/reviewer.md and docs/browser-execution.md @ bec649ae50a0f63ead68fff9af2b9b3a4b21c57b.
- Normative traceability: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob 78704de31a0216365f7d9d448237b26d952bb889.
- B04 English: blocks/en/B04_overlay_actions.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366; blob 05218f0b9572e276f766a8f7a4fb5ee49478a025.
- C01-I02 Russian candidate: blocks/ru/B04_overlay_actions.properties @ 1303c6289b11781de4022fae5c3d01bf585c2152; blob 0e066f275b9ef4d1ab03e45164dc1cb3fc018ad3.
- C01-I02 index: blocks/term-usage/B04_overlay_actions.csv @ 1303c6289b11781de4022fae5c3d01bf585c2152; blob 5dad4e6acc47c4a329db59133ddb277e4900c1ff.
- C01-I02 independent report: reviews/QP-RV-004-C01-I02.md @ 41be46becc4d4b61b5757fbedae3f3ee32e2ef07; blob e3c68dbcee7545e6bb35fa9adc21a75cb04d8389; F01 RESOLVED and F02 Medium BLOCKING.
- Owner-authorized correction assignment: assignments/QP-TR-004-C01-I03.md @ bec649ae50a0f63ead68fff9af2b9b3a4b21c57b.
- Corrected C01-I03 candidate: e45843438eee4ba957a69ac1aca8be748a7295f2, whose parent is bec649ae50a0f63ead68fff9af2b9b3a4b21c57b.
- New Russian: blocks/ru/B04_overlay_actions.properties @ candidate, blob 5ff49f846be8cc08049c7bdfa7d0a59ec4c33927.
- New index: blocks/term-usage/B04_overlay_actions.csv @ candidate, blob ca2d48ace00db565e75d7d02ae4862d7cb7723b8.
- Translator report: reports/QP-TR-004-C01-I03.md @ candidate, blob 67fe266bf275eb7519c77d1060d3f486448146bc.
- UI dictionary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63; blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e; blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- Terminology issues: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a.

## Required independent checks

1. Independently compare the exact I02 and I03 candidates. Confirm I03 changes exactly the one Russian value OverlayActions.showPixelOverlay.description and exactly one B04 CSV field (Pixel row translated_fragment); all other 29 property values, 40 CSV rows, and all other CSV cells remain identical. Confirm translation commit changes only the RU B04 block, B04 index and immutable I03 report.
2. Verify Owner-approved new value exactly: 'Показать или скрыть пиксельный слой с результатами классификации пикселей'. Confirm that this still faithfully identifies the pixel-classification overlay and does not regress QP-RV-004-F01 (previously independently RESOLVED). Key-specific 'слой' is Owner-authorized; canonical UI glossary Overlay → Наложение remains unchanged.
3. Independently verify F02 resolution: source contains separate 'pixel' in 'pixel overlay' and 'pixel classification' in '(used for pixel classification)'; index now maps Pixel → 'пиксельный' and Pixel classification → 'классификации пикселей'. Both must be literal distinct Russian realizations with defensible semantic attribution under the current normative contract. Do not merely count CSV rows or search substrings; no policy amendment is authorized.
4. Verify 30/30 ordered unique keys, comments/blank lines/separators/escaped newlines preserved, source-side coverage 41/41 across 26 property keys, canonical glossary mappings, exact glossary SHA, statuses all 41 pending_review, issue IDs and index schema. Retain prior independent I01/I02 findings for unchanged parts, do not claim a new exhaustive review or live runtime validation.
5. Report precise verdict PASS/FAIL/BLOCKED, recommendation ACCEPT/REVISE/DEFER; explicitly mark F02 RESOLVED or OPEN and F01 non-regression; include any new stable findings, severities, keys and blocking flags. A Reviewer PASS does not promote contextual statuses or accept B04; 41 usages require separate Owner decision. QP-TI-001 remains unrelated and nonblocking.

## Publication

Publish ONLY new immutable English report reviews/QP-RV-004-C01-I03.md in one checked non-force main commit, rebased on current head if other changes intervene. Do not alter translation, index, dictionaries, previous reports, assignments, state or governance. Return a concise Russian handoff with verdict, report path and published commit SHA. Do not initiate another iteration or close B04.
