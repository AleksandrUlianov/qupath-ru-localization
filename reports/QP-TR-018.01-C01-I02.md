# QP-TR-018.01-C01-I02 — Targeted correction report

**Status:** READY_FOR_REVIEW  
**Role:** Localization Translator  
**Task:** QP-TR-018.01  
**Context:** `qupath-ru-localization`  
**Block:** `B18.01_preferences_general`  
**QuPath:** v0.7.1  
**Cycle / iteration:** C01-I02 (2/5)  
**Finding addressed:** QP-RV-018.01-F01 — Medium, BLOCKING in C01-I01; independent resolution pending  
**Date:** 2026-12-12

## Pinned authority and provenance

- Authorized correction assignment: `assignments/QP-TR-018.01-C01-I02.md` at parent/main `6ca7a3615c38ca106393977d9b6e501572f944bc`, blob `130d2f36bf80ecb215a8735095d7951aa4efdc94`.
- Initial assignment: `assignments/QP-TR-018.01-C01-I01.md` at `774e664116e52e532d613f3edee315529193405a`, blob `bb6c9e79ed1d7105c52245b3581f513398eeb64e`.
- Initial Translator candidate: `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3`, direct parent `774e664116e52e532d613f3edee315529193405a`.
- Independent review: `reviews/QP-RV-018.01-C01-I01.md` at `9811fe43436212d8ecc81935259274bd1623ade2`, blob `ddd803c6011fda74b0681b7edd0fa47c66c77ffc`; **FAIL / REVISE**, 55 of 56 values PASS, 13 of 13 professional occurrences PASS, finding F01 OPEN.
- English source: `blocks/en/B18.01_preferences_general.properties` at `7dfd3bb70b72adf0f8beaa460926e61f2b1108db`, blob `6409f980b0435507f1d43c18ca999430712e4483`.
- Approved UI dictionary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative professional traceability and issue register at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Translator role and browser protocol at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`; common governance, constitution, methodologies, context registry and software-localization profile at `c76033ac998791845e9e81fe8e8c77ebcacf2183`.
- Project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/translator.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md` and `dictionaries/README.md` loaded from the pinned parent revision.

## Exact targeted edit

**File:** `blocks/ru/B18.01_preferences_general.properties`  
**Key:** `Prefs.General.imageType.description`  
**Physical line:** 59.

One literal phrase in the property was replaced:

| Before | After |
|---|---|
| `влияет на доступность и работу некоторых команд` | `влияет на работу некоторых доступных команд` |

The resulting complete physical property line is:

```properties
Prefs.General.imageType.description = При первом открытии изображения автоматически определить и задать его тип (например, H&E, H-DAB, флуоресценция), запросить выбор типа или оставить тип незаданным.\nАвтоматическое определение удобно, но не всегда верно — обязательно проверяйте результат!\nТип изображения влияет на работу некоторых доступных команд, например на разделение красителей при отображении или обнаружение клеток.
```

This removes the ungrounded claim that image type *controls command availability* while retaining the English source's actual assertion that it *influences some available commands*. The source examples (stain separation and cell detections), H&E/H-DAB identifiers, type-estimation/prompt/unset alternatives, punctuation and both literal escaped newlines within the property remain unchanged.

**Original Russian blob:** `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf`  
**Corrected Russian blob:** `b25ffbe33a3df87991ae694f482e9d668bd2245d`  
**Unchanged English blob:** `6409f980b0435507f1d43c18ca999430712e4483`  
**Unchanged professional CSV blob:** `57e8cda3d4eb314e046599e14349d96d82986291`

The enclosing same-commit SHA is reported in the Russian Owner handoff and omitted here to avoid a circular content identifier.

## Translator static self-validation

- **PASS:** exact authorized substring replaced once; only one property line (59) and one property value changed; all other **55/55 property values and 61/61 physical lines remain byte-identical**.
- **PASS:** source and corrected Russian resources have **56 distinct property keys in identical order**, **62 physical lines**, unchanged ` = ` separators, comments, blank lines, terminal LF, and two-space indentation.
- **PASS:** exactly **two physical trailing continuation backslashes**, exactly **11 literal `\\n` escapes** in the corresponding properties, and zero newly introduced placeholders.
- **PASS:** unchanged numeric/percentage/inequality constraints `10-90%`, `50%`, `>10%`, `<90%`, `25%`, `> 0` and `<=`; available-versus-maximum Java-memory distinction unaffected.
- **PASS:** exact protected identifier counts retained: `Groovy`, `Java`, `QuPath`, `Bio-Formats`, `INFO`, `DEBUG`, `TRACE`, `ALL`, `H&E` and `H-DAB`, matching the English source and old Russian translation.
- **PASS:** professional occurrence index remains exact original Git blob `57e8cda3d4eb314e046599e14349d96d82986291`: **13 records, 11 columns per record, 13 `usage_status=pending_review`, 13 `glossary_status=approved`, no issue IDs**. All recorded translated fragments are still present in their corresponding corrected Russian properties.
- **PASS:** the correction does not introduce or remove any professional occurrence; compound-term precedence and all previously reviewed contextual `Detection` and geographic `Region` decisions are left undisturbed.
- **PASS:** English source, approved glossaries, normative contract, issue register, old reports, previously accepted blocks, governance and project state remain unchanged by the authorized diff.

## Findings, residual risks and disposition

- **QP-RV-018.01-F01 (Medium, formerly BLOCKING):** the Translator applied exactly the assigned one-phrase correction. **Finding remains OPEN pending limited independent QP-RV-018.01 C01-I02 re-review.** No independent PASS or finding closure is claimed.
- **T01 (Low contextual):** `Detection` in the hierarchy maps to `обнаруженных объектов` in two usage-index records; unchanged, pending Owner contextual approval.
- **T02 (Low contextual):** `region` in the language/region preference means a locale/geographic region, not the image-region glossary term; unchanged, not spuriously indexed.
- **R01 (Low):** `java.util.Properties.load`, QuPath GUI and command behavior **NOT RUN**; checks are static only.
- **R02 (Owner gate):** all 13 professional usages remain `pending_review`; no approvals, status promotions or new terminology issue records have been made. Owner acceptance remains outstanding.

## Publication boundary

Exactly two authorized changed paths in one checked non-force `main` commit with sole parent `6ca7a3615c38ca106393977d9b6e501572f944bc`:

1. Corrected `blocks/ru/B18.01_preferences_general.properties`.
2. New immutable English correction report `reports/QP-TR-018.01-C01-I02.md`.

No other files may change. The enclosing published commit must be verified against its parent for exact path scope, output blob identities and unchanged professional index/source.

**Next:** Lead Orchestrator coordinates independent limited QP-RV-018.01 C01-I02 re-review and Owner approval. Translator does not initiate review, close F01, approve contextual usages, accept B18.01, dispatch B18.02 or start another iteration.
