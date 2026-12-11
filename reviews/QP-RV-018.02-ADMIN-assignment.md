# QP-RV-018.02-ADMIN — Independent administrative verification assignment

Context: qupath-ru-localization. Role: Independent Localization Reviewer. Status: ACTIVE / ready for dispatch. Block: B18.02_preferences_tools. Expected records: 27.

## Pinned evidence
- Pre-promotion baseline and final independent PASS commit: a88096abf23f5130df3a5657cacdc585b6a77d09; report reviews/QP-RV-018.02-C01-I02.md blob fc8179b0b5561fb8ac12b9ea18ea0fd765316ab4.
- Promotion commit: the commit introducing this assignment and reviews/QP-TR-018.02-closure.md, sole parent a88096abf23f5130df3a5657cacdc585b6a77d09; resolve exact SHA from Git history and verify.
- Index blocks/term-usage/B18.02_preferences_tools.csv: pre-promotion blob f228ed88ab7ad988e16e33d8fc795d1d5274059a; post-promotion blob bdfe08abf4cedc09c8db7e02936821a68019b18a.
- Accepted RU blob 5bdb1a116f76df63c3cfed1290fd52c33d9edf3b; EN blob 8a18c9851c0d332a6400a45d7cb1d743f400ce67. Professional glossary blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4; UI glossary blob f683f5d686c1993eada4b7649e3d9d9436193f44; contract blob 78704de31a0216365f7d9d448237b26d952bb889; issue register blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a.

## Independent checks
Load project AGENTS, Reviewer role, browser protocol, terminology contract and common governance. Verify Owner approval in closure, prior independent PASS, exact promotion commit boundaries (six paths: index, closure, this assignment, PROJECT_STATE.md, docs/orchestrator-handoff.md, blocks/README.md). Independently compare all 27 CSV records using CSV-aware and exact reversible text comparison: only usage_status pending_review -> approved; other ten fields, header, order and occurrence identities unchanged. Verify historical and current index blob identities, unchanged EN/RU resources, glossaries, contract, issue register and prior reports. No linguistic re-review required. Report PASS/FAIL/BLOCKED, count, findings, CLOSE/KEEP_OPEN recommendation.

Publish only immutable English reviews/QP-RV-018.02-ADMIN.md in one checked non-force commit; verify remote HEAD and exact report-only diff. Return Russian handoff with SHA and blob. Do not edit state, indexes, resources, or dispatch B18.03. Formal debt closure belongs to LO.
