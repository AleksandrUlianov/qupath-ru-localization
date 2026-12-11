# QP-RV-018.01 — Independent full localization review, C01-I01

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Project / context:** QuPath Russian Localization / `qupath-ru-localization`.
**Review task:** QP-RV-018.01.
**Translation task:** QP-TR-018.01.
**Block:** B18.01_preferences_general. **QuPath:** v0.7.1.
**Cycle/iteration:** C01-I01 (1/5).
**Assignment type:** Full independent technical, linguistic, UI terminology and normative professional occurrence review.

## Exact pinned evidence

- Initial Translator assignment `assignments/QP-TR-018.01-C01-I01.md` at baseline `774e664116e52e532d613f3edee315529193405a`, blob `bb6c9e79ed1d7105c52245b3581f513398eeb64e`.
- Translator candidate `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3`, sole parent `774e664116e52e532d613f3edee315529193405a`.
- English source `blocks/en/B18.01_preferences_general.properties` at `7dfd3bb70b72adf0f8beaa460926e61f2b1108db`, blob `6409f980b0435507f1d43c18ca999430712e4483`.
- Russian candidate `blocks/ru/B18.01_preferences_general.properties` at candidate, blob `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf`.
- Normative professional occurrence index `blocks/term-usage/B18.01_preferences_general.csv` at candidate, blob `57e8cda3d4eb314e046599e14349d96d82986291`.
- Immutable Translator report `reports/QP-TR-018.01-C01-I01.md` at candidate, blob `b42163003ff48673b3fb9f71ba9e2476b997ec1e`.
- Approved UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative traceability contract `docs/terminology-traceability.md` and issue register `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Reviewer role `prompts/reviewer.md`, browser execution `docs/browser-execution.md` pinned at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`. Load project `AGENTS.md`, `PROJECT_STATE.md`, `blocks/README.md`, dictionaries README and other applicable authoritative material. Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodologies, registry, localization profile).

## Independent review gates

1. **Commit boundaries.** Verify candidate SHA, sole parent, and exactly three new authorized paths (RU resource, professional CSV, immutable English Translator report). Source, dictionaries, normative contract, issue register, old accepted blocks, state and governance unchanged.
2. **Technical resource integrity.** Compare all **56 unique EN/RU keys** and source order, property separators and escaping, **62 physical lines** including source comment and terminal LF, **two physical continuation backslashes**, continuation indentation and **11 literal `\\n` escapes**. Preserve two-space indentation where present, original blank lines, source protected identifiers and correct counts. Flag any Java .properties parsing concerns. Static checks do not imply `java.util.Properties.load` was run.
3. **Complete independent linguistic/operational review.** Independently verify all **56 EN/RU values**: preference-category labels, appearance theme/font/badges/system menubar, startup message with Help menu, licensing, Groovy script, updates, title image name/privacy masking, project URI/file checks and latency, numerical memory/Java limits and cache denominator, experimental/deprecated command flags, TMA, detection hierarchy, logging levels and performance, parallel threads versus processor limits, first-open image type estimation/prompt/unset, H&E/H-DAB/fluorescence and staining/cell detections, and command bar. Preserve original modality (can/may, default/recommendation, on startup), constraints and conditional alternatives; do not silently infer behavior.
4. **Quantitative and protected identifiers.** Explicitly verify all inequality signs and denominators: `10-90%` inclusive for Java maximum, `50%` recommended, tile cache `>10%` and `<90%` relative to maximum memory, suggested `25%`, processor count `> 0` and `<=` available, out-of-range behavior. Protected `Groovy`, `Java`, `QuPath`, `Bio-Formats`, `INFO`, `DEBUG`, `TRACE`, `ALL`, `H&E`, `H-DAB`. Ensure literals and user-visible menu/UI references follow pinned interface glossary.
5. **Independent professional terminology reconstruction BEFORE candidate CSV comparison.** Scan **all 56 complete English property values** against the **entire pinned approved professional glossary**, applying contextual eligibility, variants/inflections, longest compound precedence, disjoint occurrences, contiguous per-key per-term indexing and actual fragments as required by the normative contract. Only then compare to Translator's **13 proposed rows in 9 property keys / 11 canonical terms**; do not treat counts as authoritative. Verify 11-column fields, exact glossary blob SHA, approved glossary statuses, pending_review usage statuses, fragment occurrence correctness, compound priority, duplicate count and no missing or spurious entries. Specifically assess two separate `Tile` occurrences, two `Detection` occurrences, `Pixel classification` vs embedded `Pixel`, `Cell detection` vs embedded `Detection`, and `Region` exclusion for geographic `Prefs.Locale = Language & region`. Distinguish detection actions from detected objects in hierarchy descriptions and resolve mapping only according to actual glossary and contextual rule.
6. **Translator observations T01–T03.** Independently assess contextual `Detection` → `обнаруженных объектов` in hierarchy, non-eligibility of locale/geographic `region`, and sensitive source continuations/memory denominators. Identify real defects separately from source ambiguity and stylistic alternatives. Record any new canonical usage requiring Owner approval and expert questions separately.
7. **Independent verdict and risks.** PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER with counts for 56 technical/linguistic values, independently reconstructed professional rows, findings with stable QP-RV-018.01-Fxx IDs and severity/impact, and existing residual risks: Java `Properties.load`/QuPath GUI NOT RUN unless verifiably run; final contextual usage approval and block acceptance exclusively Owner. Translator self-verification is not evidence of independent correctness.

## Publication boundary

Publish **only** the immutable English review report `reviews/QP-RV-018.01-C01-I01.md` as one checked, non-force commit to `main` after verifying remote HEAD. Verify publication and exact report-only diff. Return a concise Russian handoff with published SHA, report path, verdict, findings and residual risks.

Do **not** modify resources, index, dictionaries, issue register, assignment, prior reports, governance or state; do not approve 13 professional usages, accept B18.01, initiate C01-I02 or dispatch B18.02.
