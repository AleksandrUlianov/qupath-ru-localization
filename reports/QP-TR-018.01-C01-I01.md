# QP-TR-018.01-C01-I01 — Localization Translator completion report

**Status:** READY_FOR_REVIEW  
**Role:** Localization Translator  
**Task:** QP-TR-018.01  
**Context:** `qupath-ru-localization`  
**Block:** `B18.01_preferences_general`  
**QuPath:** v0.7.1  
**Cycle / iteration:** C01-I01 (1/5)  
**Date:** 2026-12-12

## Pinned authority and provenance

- Authorized assignment: `assignments/QP-TR-018.01-C01-I01.md` at initial main `774e664116e52e532d613f3edee315529193405a`, blob `bb6c9e79ed1d7105c52245b3581f513398eeb64e`.
- English source: `blocks/en/B18.01_preferences_general.properties` at `7dfd3bb70b72adf0f8beaa460926e61f2b1108db`; Git blob `6409f980b0435507f1d43c18ca999430712e4483`.
- Approved UI dictionary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`; Git blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`; Git blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative terminology traceability and issue register at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, respective Git blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Translator role and browser protocol at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`; common governance, constitution, registry and localization profile at `c76033ac998791845e9e81fe8e8c77ebcacf2183`.
- Project `AGENTS.md`, `PROJECT_STATE.md`, `blocks/README.md`, `dictionaries/README.md`, `prompts/translator.md`, `docs/browser-execution.md`, and normative traceability contract loaded at initial main.

## Authorized output blobs

| Output path | Git blob SHA |
|---|---|
| `blocks/ru/B18.01_preferences_general.properties` | `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf` |
| `blocks/term-usage/B18.01_preferences_general.csv` | `57e8cda3d4eb314e046599e14349d96d82986291` |
| `reports/QP-TR-018.01-C01-I01.md` | Resolved from the enclosing published commit tree |

Same-commit report includes deterministic output blob identities; enclosing commit SHA is communicated in the Russian handoff to avoid a circular content identifier.

## Semantics and translation decisions

- **Preference categories:** appearances, general preferences, undo/redo, drawing tools, I/O, language and geographical locale, measurement tables, scripting, extensions, objects, image viewer and protected `Bio-Formats`. The user-visible `Help` menu is `Справка`; `None` in the hierarchy display is `Не задано`, consistent with the approved UI glossary.
- **Appearance:** theme, toolbar badges, main font and system menubar versus application-specific menubars; default remains enabled.
- **Startup/project:** repeated welcome message with literal escaped newline, licensing message, optionally executed `Groovy` startup file, automatic update checking and notification, image-name masking to reduce observer bias, optional skipping project-file existence checks to mitigate network latency. No new behavior is asserted.
- **Memory:** maximum Java memory is a percentage of *available* memory with inclusive permitted range `10-90%`; the continuation warns that certain commands (e.g. `pixel classification`) may exceed it, so default `50%` is recommended. Tile cache is a share of *maximum* memory, strictly `>10%` and `<90%`, suggested `25%`; performance and memory-exhaustion risks are preserved.
- **Commands and logging:** experimental commands may be buggy/incomplete; deprecated commands are no longer intended for use. TMA menu toggle and hierarchical detections remain separate. Logging levels `INFO`, `DEBUG`, `TRACE`, `ALL` are protected; higher verbosity can degrade performance.
- **Parallelization:** label refers to parallel threads; description constrains the number of processors with `> 0` and `<=` available processors and describes out-of-range fallback, without silently changing the meaning to a thread-capacity bound.
- **Image types:** automatic estimation on first opening, prompting, or leaving type unset are preserved alternatives; estimates must be checked. `H&E` and `H-DAB` remain literal; fluorescence, stain separation for display and cell detections maintain approved professional semantics.
- **Command bar:** only its display mode and position at the top of the viewer are described.

## Technical self-validation

- **PASS:** 56 unique source and target property keys, identical key order and exact ` = ` separators, no missing/extra/duplicate keys.
- **PASS:** 62 physical lines in English and Russian; unchanged source comment, blank-line positions, two physical continuation backslashes, exact two-space continuation indentation and terminal LF.
- **PASS:** 11 source and target literal `\\n` escapes at the corresponding positions; formatting placeholders and additional continuation operators not introduced.
- **PASS:** exact numeric bounds, percentages and operators `10-90%`, `50%`, `>10%`, `<90%`, `25%`, `> 0`, `<=`, with the intended available-memory versus maximum-memory distinction.
- **PASS:** preserved protected `Groovy`, `Java`, `QuPath`, `Bio-Formats`, `INFO`, `DEBUG`, `TRACE`, `ALL`, `H&E` and `H-DAB` occurrences and counts.
- **PASS:** checked English/Russian context for all 56 values and consistency of UI references and command descriptions.
- **PASS:** all professional index rows have the exact 11 required fields; source and target fragments occur in the corresponding properties; canonical EN/RU glossary pairs resolve to approved professional entries at exact pinned blob.
- **PASS:** all 13 professional occurrence records have `glossary_status=approved`, `usage_status=pending_review`, empty issue ID; no term promotions or dictionary/issue register changes.

## Professional terminology reconstruction

**13 eligible occurrences in 9 property keys, 11 distinct canonical professional terms**, with compound precedence:

- `Measurement` (1), `Object` (1), `Pixel classification` (1), `Tile` (2), `Tissue microarray` (1), `Detection` (2), `H&E` (1), `H-DAB` (1), `Fluorescence` (1), `Stain` (1), `Cell detection` (1).
- `pixel classification` is indexed once as a compound (not separate `Pixel` and `Classification`); `cell detections` as `Cell detection` (not separate `Cell` and `Detection`). Two independent `Tile` instances and two `Detection` instances are indexed in their source locations.
- `region` in `Prefs.Locale = Language & region` is **not** the professional glossary `Region` meaning a spatial image region. Its geographic/locale meaning is correctly excluded; indexing it would create a false professional occurrence.
- In the hierarchy display, both `detection` and `detections` refer to detected objects rather than a generic act of detecting; the actual Russian contextual fragment `обнаруженных объектов` is recorded under the approved canonical `Detection` glossary pair.
- All indexed usages are `pending_review`; no expert issues were invented and no professional usages were self-approved.

## Findings, residual risks and handoff

| Finding | Severity | Blocking | Disposition |
|---|---|---|---|
| **T01 — contextual Detection mapping** | Low | No | Hierarchy `detection(s)` mapped to `обнаруженных объектов` under approved `Detection`; Owner contextual review pending. |
| **T02 — excluded locale region** | Low | No | `region` in language/region preference is not the image-region glossary term; no CSV record. |
| **T03 — numerical and continuation-sensitive memory preference** | Low | No | Static validation confirms two continuation backslashes, \n escapes, and both memory denominator distinctions; Java runtime validation pending. |
| **R01 — runtime testing not performed** | Low | No | `java.util.Properties.load`, QuPath GUI behavior and parallelization/cache runtime were **NOT RUN**. |
| **R02 — contextual terminology approvals pending** | Owner gate | No | All 13 professional usages remain `pending_review`. This translator report is not independent validation or B18.01 acceptance. |

**Proposed dictionary additions:** none. **Unresolved expert terminology issues in this block:** none; existing QP-TI-001 is unrelated and unchanged.

**Publication boundary:** publish only the Russian B18.01 `.properties`, the B18.01 professional occurrence `.csv` and this immutable English report in one checked non-force `main` commit on parent `774e664116e52e532d613f3edee315529193405a`. Do not modify previous blocks, English source, glossaries, normative contract, issue register, old reports, project state or governance.

**Next:** Lead Orchestrator can coordinate an independent QP-RV-018.01 review and subsequent Owner decisions. Translator does not initiate independent review, approve usages, accept B18.01, or start another iteration.
