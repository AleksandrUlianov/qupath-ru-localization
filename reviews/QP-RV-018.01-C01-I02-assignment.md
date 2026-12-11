# QP-RV-018.01 — Independent limited localization re-review, C01-I02

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Project / context:** QuPath Russian Localization / `qupath-ru-localization`.
**Review task:** QP-RV-018.01. **Translation task:** QP-TR-018.01.
**Block:** B18.01_preferences_general. **QuPath:** v0.7.1.
**Cycle/iteration:** C01-I02 (2/5).
**Assignment type:** Independent limited re-review of QP-RV-018.01-F01 (Medium, formerly BLOCKING), exact authorized resource delta, and normative professional index non-regression. The prior full C01-I01 review is retained, not repeated.

## Exact pinned evidence

- Initial Translator assignment `assignments/QP-TR-018.01-C01-I01.md` at `774e664116e52e532d613f3edee315529193405a`, blob `bb6c9e79ed1d7105c52245b3581f513398eeb64e`.
- Initial Translator candidate `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3`, direct parent `774e664116e52e532d613f3edee315529193405a`.
- Independent full review `reviews/QP-RV-018.01-C01-I01.md` at `9811fe43436212d8ecc81935259274bd1623ade2`, blob `ddd803c6011fda74b0681b7edd0fa47c66c77ffc`, FAIL / REVISE, 55/56 semantic PASS and 13/13 independent professional occurrences PASS, F01 OPEN.
- Targeted correction assignment `assignments/QP-TR-018.01-C01-I02.md` at `6ca7a3615c38ca106393977d9b6e501572f944bc`, blob `130d2f36bf80ecb215a8735095d7951aa4efdc94`.
- Corrected Translator candidate `7f3c4b2af2a29fa61a25cabe5d16ee2727c6ed4b`, direct parent `6ca7a3615c38ca106393977d9b6e501572f944bc`.
- Original RU `blocks/ru/B18.01_preferences_general.properties` at initial candidate, blob `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf`.
- Corrected RU `blocks/ru/B18.01_preferences_general.properties` at corrected candidate, blob `b25ffbe33a3df87991ae694f482e9d668bd2245d`.
- Correction report `reports/QP-TR-018.01-C01-I02.md` at corrected candidate, blob `68ee4d5c1cb567400ac760c34e1de9dc97a13179`.
- English source `blocks/en/B18.01_preferences_general.properties` at `7dfd3bb70b72adf0f8beaa460926e61f2b1108db`, blob `6409f980b0435507f1d43c18ca999430712e4483`.
- Unchanged professional occurrence index `blocks/term-usage/B18.01_preferences_general.csv` at both candidates, blob `57e8cda3d4eb314e046599e14349d96d82986291`.
- Approved UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative `docs/terminology-traceability.md` and issue register `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Reviewer role `prompts/reviewer.md`, `docs/browser-execution.md` at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`; load project `AGENTS.md`, `PROJECT_STATE.md`, block registry, applicable README, normative terminology contract. Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodologies, registry, localization profile).

## Independent review gates

1. **Commit boundaries.** Independently verify original and corrected Translator candidate ancestry, corrected commit's sole parent, and exactly two authorized changed paths: modified RU B18.01 resource and newly added immutable English correction report. All English sources, professional CSV, approved dictionaries, normative contract, issue register, old reports, prior accepted blocks, state and governance unchanged.
2. **Exact RU resource delta.** Fetch and independently compare complete original and corrected UTF-8 RU resources. Verify exactly **one changed physical line**, `Prefs.General.imageType.description`, by **one literal phrase substitution** `влияет на доступность и работу некоторых команд` -> `влияет на работу некоторых доступных команд`. Every other byte is identical: **55/55** other values and **61/61** other lines. No changes inside previously approved professional term fragments or their surrounding source semantics.
3. **Resolve F01.** Independently compare full corrected RU logical value against English `The image type influences some available commands, e.g. how stains are separated for display or cell detections.`. Confirm Russian `Тип изображения влияет на работу некоторых доступных команд` preserves influence on how existing/available commands work, without asserting image type *controls command availability*. Preserve `H&E`, `H-DAB`, fluorescence, automatic estimate/prompt/leave unset alternatives, stain separation and cell detection. Mark QP-RV-018.01-F01 RESOLVED only if this gate passes; distinguish real regressions from stylistic choices.
4. **Structural non-regression.** Verify 56 unique keys in source order, 62 physical lines including comments, blank-line positions and final LF, exact ` = ` separators, **2 physical continuation backslashes**, original two-space continuation indent, **11 literal `\\n` escapes** in corresponding positions, zero new placeholders; numerics and protected identifiers unaltered.
5. **Professional traceability non-regression.** Verify CSV exact unchanged blob `57e8cda3d4eb314e046599e14349d96d82986291`, 11-column header plus **13 occurrence records**, all `glossary_status=approved` and `usage_status=pending_review`; compare all translated fragments to corrected RU resource and term-by-term source fragments to unchanged EN. The first independent review already reconstructed 13 eligible occurrences in 9 keys and 11 canonical terms; confirm correction introduces/removes no indexed professional occurrence, including `Stain`, `Cell detection`, `H&E`, `H-DAB`, `Fluorescence`. Previously PASS contextual `Detection` and excluded geographic `Region` remain unchanged. No promotion or glossary edits are authorized.
6. **Risks and verdict.** State Java `Properties.load`/QuPath GUI NOT RUN unless verifiably executed, and all 13 professional usages remain Owner-gated. Report PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER, exact status of QP-RV-018.01-F01, counts of unchanged properties/physical lines, terminology index non-regression and any new findings. Owner must still explicitly approve all 13 professional usage records and final B18.01 acceptance after independent PASS.

## Publication boundary

Publish **only** the new immutable English report `reviews/QP-RV-018.01-C01-I02.md` in one checked non-force `main` commit after verifying current remote HEAD. Verify publication and exact report-only diff. Return a concise Russian handoff with published SHA, report path, verdict and residual risks.

Do **not** edit RU/EN resources, CSV index, dictionaries, issue register, assignments, governance, state or previous reports. Do not approve the 13 usages, accept B18.01, initiate C01-I03 or dispatch B18.02.
