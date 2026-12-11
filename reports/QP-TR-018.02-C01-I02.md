# QP-TR-018.02-C01-I02 — Targeted correction report

**Status:** READY_FOR_LIMITED_REVIEW  
**Role:** Localization Translator  
**Task:** QP-TR-018.02  
**Context:** `qupath-ru-localization`  
**Block:** `B18.02_preferences_tools`  
**QuPath:** v0.7.1  
**Cycle / iteration:** C01-I02 (2/5)  
**Independent findings addressed:** QP-RV-018.02-F01 and QP-RV-018.02-F02, both Medium / BLOCKING / OPEN until independent re-review  
**Date:** 2026-12-12

## Pinned authority and evidence

- Authorized targeted assignment: `assignments/QP-TR-018.02-C01-I02.md` at checked publication parent `735784c92308e0aec35e7860cd3c0d47d7ae06d7`; blob `94b1a81d423e9cde69908535e9fd42f82c418657`.
- Initial assignment: `assignments/QP-TR-018.02-C01-I01.md` at `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`, blob `94eaf968a497067a71a969d8ab4f258ae499d050`.
- Initial Translator candidate: `6ff2506c1c3aa03ff0a9134ff882556d430a3df4`, direct parent `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`.
- Independent review: `reviews/QP-RV-018.02-C01-I01.md` at `cff7504c82415d4692b5d941f6de0e9c83061703`, blob `f9f4da7b3f30eb3ccd33bda94736bdef8cdec328`; **FAIL / REVISE**, 43/46 linguistic PASS, 46/46 technical PASS, 27/27 professional occurrences PASS, F01 and F02 OPEN.
- English source: `blocks/en/B18.02_preferences_tools.properties` at `7c098d78e3503ec00a41fd30e3b097581b71925d`, blob `8a18c9851c0d332a6400a45d7cb1d743f400ce67`.
- Approved interface dictionary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative professional traceability contract `docs/terminology-traceability.md` and issues `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Translator role and browser execution protocol at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`; common governance, constitution, methodologies, context registry and localization profile at `c76033ac998791845e9e81fe8e8c77ebcacf2183`.
- Project `AGENTS.md`, `PROJECT_STATE.md`, `blocks/README.md`, and `dictionaries/README.md` read at publication parent. The already accepted UI labels in B03 and B05 are independent review evidence; neither accepted file is changed.

## Exact authorized changes

**Resource:** `blocks/ru/B18.02_preferences_tools.properties`.

### QP-RV-018.02-F01 — Move tool display label (lines 1 and 2)

Two distinct, exact one-time replacements (nothing else in either value changed):

- `Prefs.Drawing.returnToMove`: `«Перемещение»` → `«Переместить»`.
- `Prefs.Drawing.returnToMove.description`: `«Перемещение»` → `«Переместить»`.

This matches the accepted QuPath UI control named `Переместить`, retaining automatic return behavior and the brush/wand exceptions.

### QP-RV-018.02-F02 — Counting tool display label (line 14)

One exact one-time replacement in `Prefs.Drawing.useMultipoint.description`:

`С помощью инструмента «Подсчёт»` → `С помощью «Инструмента подсчёта»`.

This uses the explicit approved orchestration wording, preserving the original remaining Russian characters, `\\n` escape and meaning about adding points to existing objects or creating a new point with each click.

No additional translations, punctuation, properties or values were edited.

## Source and target Git blob identities

| Artifact | Verified Git blob SHA |
|---|---|
| Initial and pre-correction RU `.properties` | `0df4cbc9b553446e6304480f99823ee994414757` |
| Corrected RU `.properties` | `5bdb1a116f76df63c3cfed1290fd52c33d9edf3b` |
| English source, unchanged | `8a18c9851c0d332a6400a45d7cb1d743f400ce67` |
| Professional occurrence CSV, unchanged | `f228ed88ab7ad988e16e33d8fc795d1d5274059a` |

The English correction report's own Git blob and its enclosing commit SHA are verified in the publication handoff, rather than embedded recursively in this immutable same-commit artifact.

## Translator static self-validation

- **PASS:** exact three approved one-time substring replacements restricted to physical lines **1, 2 and 14**; exactly **3 changed values** and **43/43 other property values byte-identical** to the previous Translator candidate.
- **PASS:** **51/51 other physical lines byte-identical**, including blank lines; **46 unique property keys**, same ordered key sequence as pinned source and preceding Russian candidate; unchanged ` = ` separators.
- **PASS:** **54 physical lines**, terminal LF, **14 literal `\\n` sequences** in corresponding properties, **6 literal emphasis asterisks**, original zero physical continuation backslashes, no added placeholders or escape syntax.
- **PASS:** preserved intentional `Prefs.Drawing.wandSensivity` and `Prefs.Drawing.wandSensivity.description` identifiers, numeric wand defaults `4.0` and `2.0`, export factor `1`, source-case `shift`, and protected `QuPath`, `ROI`, `TMA`.
- **PASS:** preserved English source, approved glossaries, normative contract, issue register, old Translator and independent Reviewer reports, accepted B03/B05 translations and governance.
- **PASS:** full professional CSV remains the same Git blob `f228ed88ab7ad988e16e33d8fc795d1d5274059a`: normative **11-field header**, **27 occurrence rows**, all **27 `usage_status=pending_review`**, professional glossary blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`. Every recorded source and Russian term fragment was rechecked against its corresponding property value.
- **PASS:** the three corrected tool labels are interface terminology, not entries in the professional occurrence index; the CSV requires no change and no statuses are promoted.
- **PASS:** historical 304-row administrative verification batch is CLOSED per current project state and unaffected by this correction.

## Findings, residual risks and handoff

| ID | Severity | Blocking in prior review | Current Translator disposition |
|---|---|---|---|
| **QP-RV-018.02-F01** | Medium | YES | Exact authorized two-label replacement applied; **OPEN until independent limited re-review**. |
| **QP-RV-018.02-F02** | Medium | YES | Exact authorized Counting tool replacement applied; **OPEN until independent limited re-review**. |
| R01 — runtime | Low | No | `java.util.Properties.load` and QuPath GUI were **NOT RUN**; checks are static only. |
| R02 — Owner gate | Owner approval | No | All **27 professional contextual usages** remain `pending_review`; Owner acceptance and any promotion still require explicit separate authority. |

**Proposed glossary changes:** none. **New expert terminology issues:** none. Previously deferred `QP-TI-001` is unrelated.

## Publication boundary

Exactly two authorized changed paths in one checked non-force `main` commit based on parent `735784c92308e0aec35e7860cd3c0d47d7ae06d7`: updated `blocks/ru/B18.02_preferences_tools.properties` and newly added immutable `reports/QP-TR-018.02-C01-I02.md`. No source, dictionary, professional index, previous report, project state, orchestration handoff or accepted block mutation is authorized.

**Next:** Lead Orchestrator coordinates independent limited QP-RV-018.02 C01-I02 re-review. Translator does not self-close F01/F02, claim independent PASS, accept B18.02, approve the 27 contextual usages, dispatch B18.03 or alter orchestration state.
