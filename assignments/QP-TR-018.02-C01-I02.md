# QP-TR-018.02 — Targeted correction assignment, C01-I02

**Status:** ACTIVE — ready for Owner-mediated Translator dispatch.  
**Context:** `qupath-ru-localization`. **Role:** Localization Translator.  
**Task:** QP-TR-018.02. **Block:** B18.02_preferences_tools. **QuPath:** v0.7.1.  
**Cycle / iteration:** C01-I02 (2/5). **Type:** bounded correction of two independent Reviewer findings.  
**Previous independent verdict:** FAIL / REVISE, 43/46 linguistic values PASS, 46/46 technical keys PASS, 27/27 professional occurrences PASS.  
**Reviewer report:** `reviews/QP-RV-018.02-C01-I01.md` at `cff7504c82415d4692b5d941f6de0e9c83061703`, blob `f9f4da7b3f30eb3ccd33bda94736bdef8cdec328`.  
**Initial candidate:** `6ff2506c1c3aa03ff0a9134ff882556d430a3df4`, `blocks/ru/B18.02_preferences_tools.properties` blob `0df4cbc9b553446e6304480f99823ee994414757`; `blocks/term-usage/B18.02_preferences_tools.csv` blob `f228ed88ab7ad988e16e33d8fc795d1d5274059a`, immutable initial Translator report `reports/QP-TR-018.02-C01-I01.md` blob `68cfa2f9ac77699c14e47642e4285b7e1c732da7`.  
**English source:** `blocks/en/B18.02_preferences_tools.properties` at `7c098d78e3503ec00a41fd30e3b097581b71925d`, blob `8a18c9851c0d332a6400a45d7cb1d743f400ce67`.  
**Current correction baseline:** `cff7504c82415d4692b5d941f6de0e9c83061703` (main verified at assignment creation).

## Applicable authority

Load project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/translator.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md`, `blocks/README.md`, the initial assignment `assignments/QP-TR-018.02-C01-I01.md` @ `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`, and the independent Reviewer report above. Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution/methodology/software-localization profile). Use approved interface glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`; approved professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`. Terminology contract and issue register `docs/terminology-traceability.md` and `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.

## Exact authorized corrections

**QP-RV-018.02-F01 — Medium / blocking:** In exactly two property values `Prefs.Drawing.returnToMove` and `Prefs.Drawing.returnToMove.description`, replace only the quoted tool label `«Перемещение»` with the approved displayed label `«Переместить»`. Preserve the remainder of each value byte-for-byte, including brush/wand exceptions. Do not edit the existing accepted B03 toolbar or glossary.

**QP-RV-018.02-F02 — Medium / blocking:** In `Prefs.Drawing.useMultipoint.description`, replace only the text `С помощью инструмента «Подсчёт»` with `С помощью «Инструмента подсчёта»` (explicit orchestration choice of Reviewer's grammatically natural alternative; glossary canonical UI name is `Инструмент подсчёта`, inflected only in the sentence). Preserve the rest byte-for-byte, including literal `\\n`.

**Scope restriction:** Modify exactly these **three property values** in `blocks/ru/B18.02_preferences_tools.properties`. Preserve all 46 keys, their order, 54 physical lines, blank lines, source typos, terminal LF, 14 literal escaped newlines, 6 literal emphasis asterisks, numeric defaults and protected terms. All other RU values must be identical to original candidate. Do not modify the professional occurrence CSV (independently PASS 27/27), English source, dictionaries, accepted blocks, issue register or previous immutable reports. The 27 professional usage statuses remain `pending_review`; no acceptance or promotion permitted. No new glossary decisions. If another correction becomes necessary, stop and escalate instead of expanding scope.

## Authorized output and publication

1. Update exactly `blocks/ru/B18.02_preferences_tools.properties` as specified.
2. Add immutable English correction report `reports/QP-TR-018.02-C01-I02.md`, documenting both stable finding IDs, exact before/after strings, baseline and target resource blob SHA, structure checks, exact three-key diff, unchanged professional CSV blob, and any residual risks.
3. Publish these **exactly two changed paths** in one checked non-force commit on `main` after refreshing HEAD and verifying the pinned baseline still matches; verify committed parent, remote HEAD and exact two-path diff. If HEAD moved, do not overwrite or guess: stop and escalate to Lead Orchestrator.
4. Return a concise Russian handoff with published commit SHA, both paths/blobs and READY_FOR_LIMITED_REVIEW. Do not update `PROJECT_STATE.md`, `docs/orchestrator-handoff.md`, or registry; do not modify assignments, CSV or prior reports; do not accept B18.02, dispatch Reviewer or B18.03.

**Acceptance gate:** after publication, Lead Orchestrator creates independent C01-I02 limited re-review assignment; Reviewer independently checks correction and regression scope, then Owner decides all 27 contextual usages and final block acceptance. Existing 304-row administrative batch is CLOSED and must stay untouched.
