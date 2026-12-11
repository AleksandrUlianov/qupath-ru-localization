# QP-RV-018.02 — Independent full localization review, C01-I01

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Project / context:** QuPath Russian Localization / `qupath-ru-localization`.
**Review task:** QP-RV-018.02.
**Translation task:** QP-TR-018.02.
**Block:** B18.02_preferences_tools. **QuPath:** v0.7.1.
**Cycle/iteration:** C01-I01 (1/5).
**Assignment type:** Full independent technical, linguistic, UI terminology and normative professional occurrence review.

## Exact pinned evidence

- Initial Translator assignment `assignments/QP-TR-018.02-C01-I01.md` at baseline `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`, blob `94eaf968a497067a71a969d8ab4f258ae499d050`.
- Translator candidate `6ff2506c1c3aa03ff0a9134ff882556d430a3df4`, sole parent `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`.
- English source `blocks/en/B18.02_preferences_tools.properties` at `7c098d78e3503ec00a41fd30e3b097581b71925d`, blob `8a18c9851c0d332a6400a45d7cb1d743f400ce67`.
- Russian candidate `blocks/ru/B18.02_preferences_tools.properties` at candidate, blob `0df4cbc9b553446e6304480f99823ee994414757`.
- Normative professional occurrence index `blocks/term-usage/B18.02_preferences_tools.csv` at candidate, blob `f228ed88ab7ad988e16e33d8fc795d1d5274059a`.
- Immutable Translator report `reports/QP-TR-018.02-C01-I01.md` at candidate, blob `68cfa2f9ac77699c14e47642e4285b7e1c732da7`.
- Approved UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative traceability contract `docs/terminology-traceability.md` and issue register `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Reviewer role `prompts/reviewer.md`, browser execution `docs/browser-execution.md` pinned at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`. Load project `AGENTS.md`, `PROJECT_STATE.md`, `blocks/README.md`, dictionaries README and other applicable authoritative material. Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodologies, registry, localization profile).

## Independent review gates

1. **Commit boundaries.** Verify candidate SHA, sole parent, and exactly three new authorized paths (RU resource, professional CSV, immutable English Translator report). Source, dictionaries, normative contract, issue register, old accepted blocks, state and governance unchanged.
2. **Technical resource integrity.** Compare all **46 unique EN/RU keys** and source order, property separators and escaping, **54 physical lines** including blank-line placement and terminal LF; no physical continuations; **14 literal `\\n` escapes** and **6 literal emphasis asterisks** in their corresponding properties. Preserve source protected identifiers and exact original misspelled keys `Prefs.Drawing.wandSensivity` and `Prefs.Drawing.wandSensivity.description`. Flag Java .properties parsing concerns. Static checks do not imply `java.util.Properties.load` was run.
3. **Complete independent linguistic/operational review.** Independently verify all **46 EN/RU values**: drawing tools and auto-return to Move except brush and wand, pixel snapping and overrides, ROI clipping against parent/child annotations with shift override, brush diameter, tile selection and magnification, multipoint counting and creation semantics, point radius/viewer, wand color space vs darkness and smoothing/sensitivity/overlays, single-resolution pyramid (either width OR height threshold), TMA export downsample vs full resolution, display/format locale and decimal separators, measurement-table thumbnails/IDs, undo levels versus hierarchy size, and QuPath script/user directory including restart. Preserve modalities, defaults, constraints and distinctions; do not infer unsupported behavior.
4. **Quantitative and protected identifiers.** Verify wand smoothing `4.0`, sensitivity `2.0`, export downsample `1` full resolution; spellings, case and contextual preservation of `QuPath`, `ROI`, `TMA`, `shift`, `Move` references, locale `English (United States)`, decimal separator `.`, user-directory restart, and paired emphasis `*strongly*` and `*may*` within escaped-newline properties. Check accepted UI glossary consistency and context-dependent renderings; check that the source's `either ... or` disjunction and `may override` remain intact.
5. **Independent professional terminology reconstruction BEFORE candidate CSV comparison.** Scan **all 46 complete English property values** against the **entire pinned approved professional glossary**, applying contextual eligibility, variants/inflections, longest compound precedence, disjoint occurrences, contiguous per-key per-term indexing and actual fragments as required by the normative contract. Only then compare to Translator's **27 proposed rows across 19 property keys and 11 canonical terms**; do not treat counts as authoritative. Verify 11-column fields, exact glossary blob SHA, approved glossary statuses, pending_review usage statuses, fragment occurrence correctness, compound priority, duplicate count and no missing or spurious entries. Specifically assess ROI 3, Pixel 2, Annotation 2 (both in same clipping description), Tile 2, Magnification 3, Object 5, Region 2, Resolution 2, Downsample 3, TMA core 1, Measurement 2. Verify TMA core compound precedence; `regions` for wand-created image areas must be distinguished from geographic locale region in B18.01. No automatic self-approval.
6. **Translator observations T01–T03.** Independently assess wand color type → `цветовое пространство` in light of both UI label and full description; second `downsample` in TMA export as numerical factor; and ROI contextual plural/parent-child hierarchy. Detect any legitimate additional normative glossary occurrence or missing record instead of simply trusting submitted totals. Differentiate defects from stylistic alternatives, source ambiguity and verified behavior.
7. **Independent verdict and risks.** PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER with counts for 46 technical/linguistic values, independently reconstructed professional rows, findings with stable QP-RV-018.02-Fxx IDs and severity/impact, and existing residual risks: Java `Properties.load`/QuPath GUI NOT RUN unless verifiably run; final contextual usage approval and block acceptance exclusively Owner. Translator self-verification is not evidence of independent correctness.

## Publication boundary

Publish **only** the immutable English review report `reviews/QP-RV-018.02-C01-I01.md` as one checked, non-force commit to `main` after verifying remote HEAD. Verify publication and exact report-only diff. Return a concise Russian handoff with published SHA, report path, verdict, findings and residual risks.

Do **not** modify resources, index, dictionaries, issue register, assignment, prior reports, governance or state; do not approve 27 professional usages, accept B18.02, initiate C01-I02 or dispatch B18.03.
