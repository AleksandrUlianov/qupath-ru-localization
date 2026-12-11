# QP-RV-006 — Independent Localization Review Assignment

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch
Context ID: qupath-ru-localization
Review task: QP-RV-006
Translation task: QP-TR-006
Block: B06_file_menu
QuPath: v0.7.1
Cycle / iteration: C01-I01 (1 of 5)
Review scope: independent full first-iteration technical, semantic, terminology and publication review. Reviewer does not accept the block.

## Exact pinned evidence
- Assignment: assignments/QP-TR-006-C01-I01.md @ f4b7660f83c612bec80f450ba3efa0fc181dfd79.
- Reviewed candidate commit: ef41ba1f7d8d8210a70bc166b96e9db206c8c6cb, parent f4b7660f83c612bec80f450ba3efa0fc181dfd79.
- English source: blocks/en/B06_file_menu.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366; Git blob e0faa0aafe107bbefe3577b21decdc08237d7ac5.
- Russian candidate: blocks/ru/B06_file_menu.properties @ candidate; Git blob d251f317b6a8f6b4895418b9e355adedd5024203.
- Terminology index: blocks/term-usage/B06_file_menu.csv @ candidate; Git blob 81ffbc937d3be30efa953463b53692fb5c33b499.
- Translator completion report: reports/QP-TR-006-C01-I01.md @ candidate; Git blob f6ebfcf5ea99b3c496969c7867c65ef75487525a.
- Reviewer role and browser protocol: prompts/reviewer.md, docs/browser-execution.md @ f4b7660f83c612bec80f450ba3efa0fc181dfd79.
- Normative traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; Git blob 78704de31a0216365f7d9d448237b26d952bb889.
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e; Git blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63; Git blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Existing terminology issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; QP-TI-001 outside this block.
- Prior contextual precedent: accepted B04/B05 closure documents (do not infer blanket approval for B06).

## Required independent review
1. Independently compare all 53 source and target key/value pairs, order and structure. Check 65 physical split lines including preserved blank/comment separators, unchanged keys, both literal escaped-newline count and occurrence location (16 source vs 16 target), double escaped newline in legacy import help, terminal blanks, punctuation, ellipses, and separators. Check preserved technical literals: .qpdata, GeoJSON, OMERO, URI, v0.1.2, 'Case ID', 'TMA data viewer', RGB.
2. Independently review semantic and natural Russian for all 53 UI entries: project creation/open/close, project image lists and metadata, URI repair, v0.1.2 import, TMA map/core, export original pixels vs rendered RGB/overlays, three screenshot/window/viewer capture modes, clipboard wording, open URI, reload data vs undo/redo, Save vs Save As, GeoJSON object import/export, and Quit.
3. Reconstruct ALL professional glossary occurrences independently from pinned English source and glossary BEFORE comparing submitted index; validate complete coverage, compound nesting/priority, 16 claimed occurrences over 12 keys and 7 terms, source-to-target fragment specificity, grammar, source-order positive occurrence indices, canonical glossary pairs, exact glossary blob, all 11 CSV columns and logical key uniqueness. All new B06 usage statuses must be pending_review; glossary statuses approved; issue links valid. Flag any source occurrence omitted or fabricated.
4. Resolve Translator observations independently: T01 generic 'core' contextualized as TMA core in two keys; T02 generic 'grid' contextualized as TMA grid; T03 'compatible image reader' translated 'совместимый модуль' (check missing image-reading semantics); T04 quoted 'TMA data viewer' protected despite translated adjacent action text. Evaluate any risk or defect, not simply repeat Translator assessment.
5. Independently verify candidate parent and exactly the two assigned deliverables plus one immutable report added. Report technical PASS/FAIL, semantic PASS/FAIL, traceability PASS/FAIL, authorized scope, stable findings QP-RV-006-F01..., severity (High/Medium/Low), blocking, affected keys, remediation and risk limitations; overall verdict PASS / FAIL / BLOCKED with ACCEPT / REVISE / DEFER recommendation. No runtime GUI or Java Properties.load PASS claim unless executed.

## Publication and handoff
Publish ONLY the immutable English review report reviews/QP-RV-006-C01-I01.md using the checked, non-force direct-main browser execution protocol. Preserve all candidate files, indexes, dictionaries, assignments and state unchanged. Reviewer cannot approve contextual statuses, accept B06 or start corrections. Return a short Russian handoff with task, C01-I01, verdict, recommendation, count/severity of findings, report path and published commit SHA. Lead Orchestrator and Owner gate subsequent decisions.
