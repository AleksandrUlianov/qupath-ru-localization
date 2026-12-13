# QP-RV-018.03-ADMIN — Independent administrative verification assignment

Context: qupath-ru-localization. Role: Independent Localization Reviewer. Status: ACTIVE / ready for dispatch. Block: B18.03_preferences_objects_viewer. QuPath v0.7.1. Expected records: 43.

## Pinned evidence
- Pre-promotion baseline and final independent PASS commit: 16527be10e370ec02bf3bde52c4e424861171db1; report reviews/QP-RV-018.03-C01-I01.md blob 21ced53b88d3c7e144af9683e72be2db340a7aa0.
- Promotion commit: commit introducing this assignment and reviews/QP-TR-018.03-closure.md, sole parent 16527be10e370ec02bf3bde52c4e424861171db1; resolve exact SHA from Git history and verify.
- Index blocks/term-usage/B18.03_preferences_objects_viewer.csv: pre-promotion blob 5ef052ed29be061f510e039ff6a6f091c9653ed6; post-promotion blob 9e7d19e956a15d3f76a4d280e05ee93607cdc9b8.
- Accepted RU blob 2511715848105ff299c20a2b2d0d908a72d7bdaa; EN blob 87adc6218b5635435dd5a6bbb5634e2583607ab8. Professional glossary blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4; UI glossary blob f683f5d686c1993eada4b7649e3d9d9436193f44; contract blob 78704de31a0216365f7d9d448237b26d952bb889; issue register blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a.

## Independent checks
Load project AGENTS, Reviewer role, browser protocol, terminology contract and common governance. Verify Owner approval in closure, prior independent PASS, exact promotion commit boundaries (six paths: index, closure, this assignment, PROJECT_STATE.md, docs/orchestrator-handoff.md, blocks/README.md). Independently compare all 43 CSV records using CSV-aware and exact reversible text comparison: only usage_status pending_review -> approved; other ten fields, header, order and occurrence identities unchanged. Verify historical and current index blob identities, unchanged EN/RU resources, glossaries, contract, issue register and prior reports. No linguistic re-review required. Report PASS/FAIL/BLOCKED, count, findings, CLOSE/KEEP_OPEN recommendation.

Publish only immutable English reviews/QP-RV-018.03-ADMIN.md in one checked non-force commit; verify remote HEAD and exact report-only diff. Return Russian handoff with SHA and blob. Do not edit state, indexes, resources, or dispatch B18.04. Formal debt closure belongs to LO.
