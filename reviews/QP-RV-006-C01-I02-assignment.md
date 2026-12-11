# QP-RV-006 — Limited independent re-review C01-I02

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-006; translation task: QP-TR-006
Block: B06_file_menu; QuPath v0.7.1; cycle 1, iteration 2 of 5
Review scope: targeted independent closure check of QP-RV-006-F01 (Medium blocking), scope, exact one-value correction, and no regression; not a new full semantic review of the unchanged 52 values.

## Pinned evidence
- Original translator candidate: ef41ba1f7d8d8210a70bc166b96e9db206c8c6cb; initial RU blob d251f317b6a8f6b4895418b9e355adedd5024203.
- Independent initial review: reviews/QP-RV-006-C01-I01.md @ 8553544bcac8df2aae725458510b8cb9e43b61ff; report blob 71e3d59139f15c60a9b2a5f18201dfbd860a9268; verdict FAIL/REVISE, F01 Medium blocking; technical/terminology PASS.
- Correction assignment: assignments/QP-TR-006-C01-I02.md @ 3912714577ef9cf7a6f8ff13a98c1a80d8971e58; blob e00be95fa39978bf13c25ecceb38875693c4f13e.
- Corrected candidate: 30c4f5148e325cc00c9702061a753b92c7b1f2e7; parent 3912714577ef9cf7a6f8ff13a98c1a80d8971e58.
- English source: blocks/en/B06_file_menu.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366; blob e0faa0aafe107bbefe3577b21decdc08237d7ac5.
- Corrected RU: blocks/ru/B06_file_menu.properties @ corrected candidate; blob 8a652afa9004e7bd43a0dd38738f6531c78203b0.
- Unmodified terminology index: blocks/term-usage/B06_file_menu.csv; blob 81ffbc937d3be30efa953463b53692fb5c33b499. All 16 rows remain pending_review.
- Translator correction report: reports/QP-TR-006-C01-I02.md @ corrected candidate; blob 9b39ac0b951e9621dd9516e25ce275bcf211dde2.
- Normative traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob 78704de31a0216365f7d9d448237b26d952bb889.
- Reviewer role and browser protocol: prompts/reviewer.md and docs/browser-execution.md @ 3912714577ef9cf7a6f8ff13a98c1a80d8971e58.
- Dictionaries pinned by correction assignment: UI blob f683f5d686c1993eada4b7649e3d9d9436193f44; professional blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.

## Mandatory independent checks
1. Verify corrected candidate parent and exact authorized two-file scope (one modified Russian properties file plus one new immutable completion report), unchanged source and terminology index.
2. Independently compare initial and corrected Russian resources. Only Action.File.openUri.description may differ. Required ending: 'но для их чтения должен быть доступен совместимый модуль чтения изображений.' Preserve preceding text, source meaning, literal OMERO identifier and escaped newline. Compare against English 'compatible image reader' for accurate component identity and operational dependency.
3. Reconfirm 53 unique ordered keys, 65 physical split lines, unchanged comments/separators/blank lines, 16/16 literal escaped newline sequences and protected literals. Confirm all other 52 values unchanged at a file/line level; do not conduct a new full semantic review of unchanged entries.
4. Check the same 16 professional terminology index rows still correspond to source and target and all statuses remain pending_review; no corrected-key indexed occurrences; ensure index blob exact. Verify original I01 technical and professional PASS still applies and no new defect arose.
5. Explicitly mark F01 RESOLVED or OPEN, any new findings with stable IDs, severity and blocking status; include R01 TMA core/grid Owner-review-only and R02 untested GUI/Java Properties.load limitations. Output technical, semantic delta, scope and traceability verdicts PASS/FAIL/BLOCKED; recommendation ACCEPT/REVISE/DEFER. Do not approve usages or accept B06.

## Authorized publication
Publish only immutable English reviews/QP-RV-006-C01-I02.md with exact candidate/previous report/blob identifiers, independent evidence and findings in one checked non-force commit. No changes to source, RU translation, index, dictionaries, assignments, project state or governance. Return short Russian handoff with verdict, recommendation, report path and published commit SHA. Do not start next translation iteration.
