# QP-RV-017 — Independent full localization review, C01-I01

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Project / context:** QuPath Russian Localization / `qupath-ru-localization`.
**Tasks:** Reviewer QP-RV-017 independently reviews Translator QP-TR-017.
**Block:** B17_simple_image_viewer, QuPath v0.7.1.
**Cycle/iteration:** C01-I01 (1/5).
**Assignment type:** Full independent technical, linguistic, UI terminology and normative professional occurrence review.

## Exact pinned evidence

- Translator assignment: `assignments/QP-TR-017-C01-I01.md` at baseline project revision `6725ba7c4a5a15122ca768cf391851e4ed447108`, blob `b949c17b20f1f1a245ed1f1322238989006ec1c9`.
- Translator candidate: `e37d7f81ed24db74998f7a31c04cd36d3a5fe31d`, direct parent `6725ba7c4a5a15122ca768cf391851e4ed447108`.
- English source: `blocks/en/B17_simple_image_viewer.properties` at `e4d830480fccc27848e048ef23634b325681fa58`, blob `2096a353429fa08ce78551df776b9a3f8eb9ba39`.
- Russian candidate: `blocks/ru/B17_simple_image_viewer.properties` at Translator candidate, blob `2c14bcdd98c3fe5e6cbbd9b51ba50bff4e1fa8d8`.
- Professional occurrence index: `blocks/term-usage/B17_simple_image_viewer.csv` at Translator candidate, blob `b49ba7c4383f3226df17dda9fe3d222074a02e26`.
- Immutable Translator report: `reports/QP-TR-017-C01-I01.md` at Translator candidate, blob `d2652b899ba5cd7cc30d594e56c888bdfb94fe75`.
- UI glossary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative terminology traceability: `docs/terminology-traceability.md` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `78704de31a0216365f7d9d448237b26d952bb889`.
- Issue register: `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Local governance `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `blocks/README.md`, `dictionaries/README.md`; common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodology, registry, localization profile). Load applicable authoritative documents.

## Independent review gates

1. **Commit boundaries.** Verify candidate SHA, parent and exactly three added authorized paths: RU B17 properties, B17 professional index, immutable English Translator report. Confirm source/dictionaries/contracts/prior accepted blocks not changed.
2. **Technical resource integrity.** Compare all **13 unique keys** and source order, key-value separators, source comment, blank lines, exact EN/RU physical structure (**16 physical lines** including trailing blank lines and terminal LF). Verify **zero literal escaped `\\n`**, zero formatting placeholders, zero physical continuation backslashes, stable spacing, protected identifiers and correct source reference text. Explicitly distinguish static syntax checks from `java.util.Properties.load` execution.
3. **Full linguistic and operational review.** Independently verify all **13** English/Russian values: Close image window, Copy image to clipboard (not project object), Save As label and saving image, Set saturation as a means to improve *contrast* for non-8-bit images (not asserting unsupported color-saturation changes), expand the image **to fit the window** (not suggesting an unconditional resize or shrink); when not expanded, limit growth to preferred size (not necessarily exact pixel dimensions); distinguish unavailable image from no image, and present untitled image from absent content. Evaluate concise Russian menu/UI labels and their matching descriptions. Examine whether `non-8-bit images` can legitimately be narrowed to `images with bit depth greater than 8 bits` or whether it excludes lower-depth non-8-bit inputs; determine if this is a real semantic defect rather than accepting Translator interpretation.
4. **Normative terminology reconstruction.** BEFORE looking at candidate CSV, independently scan all **13 English source values** using the **complete pinned professional glossary** and normative traceability contract. Include case, variants, compounds, independently disjoint occurrences and proper source-fragment matching; do not assume zero is correct. If no eligible professional occurrences are found, the CSV must consist of the **exact normative 11-field header plus terminal LF and zero data records**, with no glossary approvals or usage statuses. If any professional occurrence is eligible, report precise missing rows with stable finding IDs and severity.
5. **Explicit T01/T02 evaluation.** Assess Translator's use of `насыщение` for `saturation`, its operational contrast context and possible ambiguity in non-8-bit imagery. Assess `предпочтительный размер` for `preferred size`, ensuring both user-visible image growth and fallback size constraint remain precise. Check UI labels `Сохранить как`, `Копировать`, `Увеличить до размера окна` against approved interface glossary.
6. **Observations and risks.** Clearly distinguish genuine defects from source ambiguities, nonblocking stylistic alternatives and unverifiable implementation assumptions. Report static-only runtime gap (Java Properties.load, QuPath GUI NOT RUN), and whether Owner has any professional usage rows to approve.
7. **Independent verdict.** Report PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER with all findings, exact 13/13 linguistic assessments, technical integrity checks, independently reconstructed eligible terminology count, and any Owner gate. Translator self-verification is evidence to test, not a substitute for independent review.

## Publication boundary

Publish **only** the new immutable English review report `reviews/QP-RV-017-C01-I01.md` as one checked non-force commit to `main` after verifying current remote HEAD. Verify publication and exact changed-file scope. Return concise Russian handoff with published SHA, report path, verdict and residual risks. Do not edit resources, index, dictionaries, issue register, assignment, prior reports, governance or state; do not accept B17, initiate C01-I02 or dispatch B18.01.
