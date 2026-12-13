# QP-RV-018.04-ADMIN — Independent administrative verification assignment

Context: qupath-ru-localization. Role: Independent Localization Reviewer. Status: ACTIVE / ready for dispatch. Block: B18.04_preferences_system. QuPath v0.7.1. Expected records: 2.

## Pinned evidence
- Pre-promotion baseline and final independent PASS commit: 0c9ab5a0c94066c55435bd6b1b94902cb9b21b05; report reviews/QP-RV-018.04-C01-I01.md blob 7e3e7941d5f9569c3854fc44ba0050cb4e4ea593.
- Promotion commit: commit introducing this assignment and reviews/QP-TR-018.04-closure.md, sole parent 0c9ab5a0c94066c55435bd6b1b94902cb9b21b05; resolve exact SHA from Git history and verify.
- Index blocks/term-usage/B18.04_preferences_system.csv: pre-promotion blob e9005dfb89f8e816d520e9108513c9b3ff318da3; post-promotion blob ba82fbadcd8600118eb469caa6f461647065e6aa.
- Accepted RU blob eb22298c6893510ecf47dea126d2546716c6235f; EN blob 83e4ae50da6689ea3e0007eeca4a818355902771. Professional glossary blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4; UI glossary blob f683f5d686c1993eada4b7649e3d9d9436193f44; contract blob 78704de31a0216365f7d9d448237b26d952bb889; issue register blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a.

## Independent checks
Load project AGENTS, Reviewer role, browser protocol, terminology contract and common governance. Verify Owner approval in closure, prior independent PASS, exact promotion commit boundaries (six paths: index, closure, this assignment, PROJECT_STATE.md, docs/orchestrator-handoff.md, blocks/README.md). Independently compare both CSV records using CSV-aware and exact reversible text comparison: only usage_status pending_review -> approved; other ten fields, header, order and occurrence identities unchanged. Verify historical and current index blob identities, unchanged EN/RU resources, glossaries, contract, issue register and prior reports. No linguistic re-review required. Report PASS/FAIL/BLOCKED, count, findings, CLOSE/KEEP_OPEN recommendation.

Publish only immutable English reviews/QP-RV-018.04-ADMIN.md in one checked non-force commit; verify remote HEAD and exact report-only diff. Return Russian handoff with SHA and blob. Do not edit state, indexes, resources, or dispatch B19. Formal debt closure belongs to LO.
