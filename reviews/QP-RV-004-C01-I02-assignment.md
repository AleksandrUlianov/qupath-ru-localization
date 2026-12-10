# QP-RV-004 — Limited independent re-review C01-I02

Status: ACTIVE — awaiting Owner-mediated independent Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-004
Translation task: QP-TR-004
Block: B04_overlay_actions
QuPath version: v0.7.1
Cycle / iteration: C01-I02 (2 of maximum 5)
Review type: limited independent verification of correction QP-RV-004-F01 plus affected traceability.

## Immutable evidence and pins

- Reviewer role: prompts/reviewer.md @ 5399729a1d269d4738697a8be18d6f7836ecce2b.
- Browser protocol: docs/browser-execution.md @ 5399729a1d269d4738697a8be18d6f7836ecce2b.
- Traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff (blob 78704de31a0216365f7d9d448237b26d952bb889).
- English B04 source: blocks/en/B04_overlay_actions.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366 (blob 05218f0b9572e276f766a8f7a4fb5ee49478a025).
- Prior reviewed Russian candidate: blocks/ru/B04_overlay_actions.properties @ 72063cef947e363c77b92aabe1efffebebbf6957 (blob efb8253ef20cd525eb7ea3cb4ad6fe8b6ebe105e).
- New Russian candidate: blocks/ru/B04_overlay_actions.properties @ 1303c6289b11781de4022fae5c3d01bf585c2152 (blob 0e066f275b9ef4d1ab03e45164dc1cb3fc018ad3).
- Prior index: blocks/term-usage/B04_overlay_actions.csv @ 72063cef947e363c77b92aabe1efffebebbf6957 (blob 88b77457cf3f2e48ce7482592f21a5a878969b20).
- New index: blocks/term-usage/B04_overlay_actions.csv @ 1303c6289b11781de4022fae5c3d01bf585c2152 (blob 5dad4e6acc47c4a329db59133ddb277e4900c1ff).
- Original independent report: reviews/QP-RV-004-C01-I01.md @ 8c961e7fd9d5c85b3bd1867319f8a0d0fa0cc1eb (blob 612845758a940fa0b5294dd93bd4777527f5926e); F01 Medium blocking, other areas PASS.
- Correction assignment: assignments/QP-TR-004-C01-I02.md @ 5399729a1d269d4738697a8be18d6f7836ecce2b.
- Correction report: reports/QP-TR-004-C01-I02.md @ 1303c6289b11781de4022fae5c3d01bf585c2152 (blob 7bcd4318bc6e17c6eca7902c75c4c412acdcbb73).
- UI dictionary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63 (blob f683f5d686c1993eada4b7649e3d9d9436193f44).
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e (blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4).
- Terminology issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff (blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a).
- Only authorized output: reviews/QP-RV-004-C01-I02.md.

## Limited independent verification

1. Confirm the C01-I02 commit parent is 5399729a1d269d4738697a8be18d6f7836ecce2b and the commit changes only Russian B04, B04 term-usage CSV and immutable Translator report. Compare old and new candidates independently. Exactly one target property value must change (OverlayActions.showPixelOverlay.description), and precisely one CSV field (translated_fragment for term_en=Pixel in that property). Confirm all other 29 values, 40 other index rows and all other fields, source, dictionaries and issues unchanged.
2. Independently judge whether corrected value 'Показать или скрыть наложение классификации пикселей' accurately conveys 'Show/hide the pixel overlay (used for pixel classification)' in QuPath and resolves QP-RV-004-F01 without new confusion. Use B01 accepted precedent and approved glossary; no unapproved dictionary edits.
3. Critically analyze professional index for OverlayActions.showPixelOverlay.description: English separately contains 'pixel' in 'pixel overlay' and 'pixel classification' in parenthetical; corrected Russian merges those into one phrase 'классификации пикселей'. Both independent source rows now reference the SAME Russian translated_fragment. Determine whether this many-to-one contextual realization legitimately satisfies the exact normative traceability contract (not merely substring presence), retains correct semantic attribution and is acceptable for an audit-grade terminology occurrence index. Do not reflexively PASS based on unchanged count or Translator self-check. If it fails, provide exact finding and corrective proposal without modifying candidate.
4. Confirm 30 ordered keys, unchanged raw .properties structure and escapes, 41 source occurrence records and unchanged statuses (all pending_review). Reuse original independent review for unchanged semantic scope; do not invent a fresh exhaustive review or runtime test. New findings only within changed semantic/index scope.
5. All 41 contextual usages remain reserved for explicit Owner decision; Reviewer PASS never accepts B04. QP-TI-001 remains nonblocking.

## Reviewer publication contract

Operate as an independent Reviewer in a separate session from Translator; do not self-review. Publish ONLY reviews/QP-RV-004-C01-I02.md as immutable English report in ONE checked non-force commit on main, rebasing report-only commit to current head if needed. No edits to source, translation, CSV, dictionaries, previous reports, assignments, project state or unrelated tasks.

Report task, cycle/iteration, exact candidate and blobs, technical delta PASS/FAIL/BLOCKED, limited semantic F01 disposition, professional index integrity and many-to-one attribution disposition, stable finding IDs, severity, affected key, evidence, blocking flag, recommendation ACCEPT/REVISE/DEFER and any limitations. Explicitly state whether F01 is RESOLVED and whether 41/41 source coverage remains valid under the contract. Return a short Russian handoff with verdict, report path and publication commit SHA; do not start another iteration.
