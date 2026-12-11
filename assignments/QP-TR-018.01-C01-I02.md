# QP-TR-018.01 — Targeted correction assignment, C01-I02

**Status:** ACTIVE — ready for Owner-mediated Translator dispatch.
**Context:** `qupath-ru-localization`.
**QuPath:** v0.7.1.
**Translation task:** QP-TR-018.01.
**Block:** B18.01_preferences_general.
**Cycle/iteration:** C01-I02 (2/5).
**Objective:** Resolve **QP-RV-018.01-F01 (Medium, BLOCKING)** via a single exact wording correction, preserving all previously reviewed resource content and professional traceability.
**Protocol:** `docs/browser-execution.md`; checked non-force `main` publication. Routine corrections within the Owner-approved cycle are coordinated by Lead Orchestrator; no semantic expansion is authorized.

## Exact pinned evidence

- Initial Translator assignment `assignments/QP-TR-018.01-C01-I01.md` at `774e664116e52e532d613f3edee315529193405a`, blob `bb6c9e79ed1d7105c52245b3581f513398eeb64e`.
- Initial candidate `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3`, direct parent `774e664116e52e532d613f3edee315529193405a`.
- Independent full review `reviews/QP-RV-018.01-C01-I01.md` at `9811fe43436212d8ecc81935259274bd1623ade2`, blob `ddd803c6011fda74b0681b7edd0fa47c66c77ffc`, verdict FAIL / REVISE, 55/56 semantic PASS and 13/13 independent professional occurrences PASS, F01 OPEN.
- English source `blocks/en/B18.01_preferences_general.properties` at `7dfd3bb70b72adf0f8beaa460926e61f2b1108db`, blob `6409f980b0435507f1d43c18ca999430712e4483`.
- Original RU `blocks/ru/B18.01_preferences_general.properties` at initial candidate, blob `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf`.
- Original professional occurrence CSV `blocks/term-usage/B18.01_preferences_general.csv` at initial candidate, blob `57e8cda3d4eb314e046599e14349d96d82986291`, 13 rows, 11 columns, all usage_status=pending_review.
- Initial Translator report `reports/QP-TR-018.01-C01-I01.md` at initial candidate, blob `b42163003ff48673b3fb9f71ba9e2476b997ec1e`.
- Approved UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative `docs/terminology-traceability.md` and `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Translator role `prompts/translator.md`, browser protocol `docs/browser-execution.md` at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`; load project `AGENTS.md`, `PROJECT_STATE.md`, block registry, applicable README; common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183`.

## Authorized exact correction

Only the `Prefs.General.imageType.description` property in `blocks/ru/B18.01_preferences_general.properties` may change.

Current complete physical property line:
```properties
Prefs.General.imageType.description = При первом открытии изображения автоматически определить и задать его тип (например, H&E, H-DAB, флуоресценция), запросить выбор типа или оставить тип незаданным.\nАвтоматическое определение удобно, но не всегда верно — обязательно проверяйте результат!\nТип изображения влияет на доступность и работу некоторых команд, например на разделение красителей при отображении или обнаружение клеток.
```

Replace **only once**, within that property, the exact literal substring:

`влияет на доступность и работу некоторых команд`

with:

`влияет на работу некоторых доступных команд`

Expected complete resulting property:
```properties
Prefs.General.imageType.description = При первом открытии изображения автоматически определить и задать его тип (например, H&E, H-DAB, флуоресценция), запросить выбор типа или оставить тип незаданным.\nАвтоматическое определение удобно, но не всегда верно — обязательно проверяйте результат!\nТип изображения влияет на работу некоторых доступных команд, например на разделение красителей при отображении или обнаружение клеток.
```

This correction removes an unsupported claim that image type *controls command availability*, preserving the source's statement that it influences **some available commands**. Keep the rest of the line, all original `\\n` escapes, identifiers `H&E`/`H-DAB`, source examples about stain separation and cell detection, and the alternative automatic estimate/prompt/leave unset.

## Required verification

1. Original-versus-corrected complete Russian resource differs by exactly **one occurrence** of the exact authorized literal substring; **one physical line and one property value** changes, the other **55/55 property values and 61/61 physical lines byte-identical**.
2. Exactly **56 unique keys in source order**, **62 physical lines** including source comment/blank lines/final LF; unchanged ` = ` delimiters; exactly **two physical trailing continuation backslashes**, original two-space continuation indent; **11 literal `\\n` escapes** in corresponding original positions; no placeholders introduced.
3. Preserve all numeric/percentage/inequality constraints and protected `Groovy`, `Java`, `QuPath`, `Bio-Formats`, `INFO`, `DEBUG`, `TRACE`, `ALL`, `H&E`, `H-DAB`.
4. The professional CSV remains **byte-for-byte identical** to blob `57e8cda3d4eb314e046599e14349d96d82986291`; exactly **13 professional occurrences**, 11-column structure, all 13 `pending_review`. Corrected phrase must not alter any recorded source or translation fragment; no status promotion or dictionary changes.
5. The English source, approved glossaries, normative contract, issue register, old reports and prior accepted blocks remain unchanged. Runtime/GUI check NOT RUN must be acknowledged.

## Authorized publication

Create only (1) the corrected `blocks/ru/B18.01_preferences_general.properties` and (2) a new immutable English report `reports/QP-TR-018.01-C01-I02.md`, together in **one checked, non-force `main` commit**. The report must provide pinned parent and evidence, old/new RU Git blob SHAs, unchanged EN/CSV blob SHAs, exact correction, validation and limitations.

Verify current remote HEAD, use CAS rather than overwrite any concurrent changes, and validate exact two-path diff and published blob identities. Return concise Russian handoff with published commit SHA and both output blob SHAs.

Do **not** close F01 by self-attestation, claim independent PASS, accept B18.01, approve any of 13 professional usages, dispatch B18.02 or initiate C01-I03. The corrected candidate requires an independent limited QP-RV-018.01 C01-I02 re-review followed by explicit Owner approval of professional usages and B18.01 acceptance.
