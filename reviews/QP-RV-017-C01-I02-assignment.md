# QP-RV-017 — Independent limited localization re-review, C01-I02

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Project / context:** QuPath Russian Localization / `qupath-ru-localization`.
**Tasks:** Reviewer QP-RV-017 independently verifies Translator QP-TR-017 correction.
**Block:** B17_simple_image_viewer, QuPath v0.7.1.
**Cycle/iteration:** C01-I02 (2/5).
**Assignment type:** Independent limited re-review of QP-RV-017-F01 (Medium, formerly BLOCKING), exact authorized resource delta, and professional-index non-regression. Not a new complete linguistic review.

## Exact pinned evidence

- Initial Translator assignment `assignments/QP-TR-017-C01-I01.md` at `6725ba7c4a5a15122ca768cf391851e4ed447108`, blob `b949c17b20f1f1a245ed1f1322238989006ec1c9`.
- Initial candidate `e37d7f81ed24db74998f7a31c04cd36d3a5fe31d`, parent `6725ba7c4a5a15122ca768cf391851e4ed447108`.
- Prior independent full review `reviews/QP-RV-017-C01-I01.md` at `11746f31dddc95de445415df80c0806fb7933df3`, blob `24d048671717ee21c1210f9e547d5485723a66e0`, verdict FAIL / REVISE, 12/13 linguistic PASS, 0 professional occurrences PASS.
- Targeted correction assignment `assignments/QP-TR-017-C01-I02.md` at `fcd63af3e88a074c09071742a0ea94709050f127`, blob `a1985abbb7a8f8fadfb5823f281a869d5d3fdfb3`.
- Corrected Translator candidate `5dc701ad9ebbb9ac0f493a7b502ad8862a67f337`, direct parent `fcd63af3e88a074c09071742a0ea94709050f127`.
- Original RU `blocks/ru/B17_simple_image_viewer.properties` at initial candidate, blob `2c14bcdd98c3fe5e6cbbd9b51ba50bff4e1fa8d8`.
- Corrected RU `blocks/ru/B17_simple_image_viewer.properties` at corrected candidate, blob `2143d1695b25c120e2e9605525c9fb6d740df307`.
- Correction report `reports/QP-TR-017-C01-I02.md` at corrected candidate, blob `245ae3eb4e6c4747601b2ab3ff0a4aba929515f3`.
- English source `blocks/en/B17_simple_image_viewer.properties` at `e4d830480fccc27848e048ef23634b325681fa58`, blob `2096a353429fa08ce78551df776b9a3f8eb9ba39`.
- Unchanged professional occurrence index `blocks/term-usage/B17_simple_image_viewer.csv` at both candidates, blob `b49ba7c4383f3226df17dda9fe3d222074a02e26`.
- UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative `docs/terminology-traceability.md` and issue register `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Load independent Reviewer role `prompts/reviewer.md`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/browser-execution.md`, `blocks/README.md`, dictionaries README and normative terminology contract. Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodologies, registry, localization profile).

## Independent review gates

1. **Commit boundaries.** Verify initial and corrected candidate SHAs and their exact parent relationships; compare correction candidate to direct parent. Exactly two authorized paths changed: one Russian properties resource and one newly added immutable English correction report. The English source, CSV, dictionaries, normative contract, issue register, governance, accepted blocks and prior reports are unchanged.
2. **Exact RU resource delta.** Fetch and independently compare complete UTF-8 original and corrected Russian resources. Verify exactly **one changed physical line**, `SimpleImageViewer.Action.saturation.description`, by exactly one literal phrase substitution `разрядностью более 8 бит` -> `разрядностью, отличной от 8 бит`, all other bytes identical. Preserve `насыщение`, contrast, and the other 12 property values (15 other lines).
3. **Resolve F01.** Independently compare full corrected RU logical value with pinned English `Set the saturation to improve the contrast for non-8-bit images`. Confirm `разрядностью, отличной от 8 бит` accurately means any bit-depth other than 8, not only greater than 8, and retains grammatical correctness without inventing image-format behavior. Mark QP-RV-017-F01 RESOLVED only if this gate passes.
4. **Structural non-regression.** Verify 13 unique ordered keys, 16 physical lines including final LF and two terminal blank lines, source comment, blank-line positions, exact separators ` = `, zero escaped newlines, placeholders, physical continuations; other 12/12 prior-semantic PASS values remain byte-identical.
5. **Professional traceability non-regression.** Verify header-only CSV unchanged exactly, blob `b49ba7c4383f3226df17dda9fe3d222074a02e26`; exactly 11-field normative header plus one LF and zero data rows, no term statuses to approve, and no new eligible professional occurrence introduced by corrected Russian phrase. Distinguish UI vocabulary from professional glossary.
6. **Residual risks and verdict.** T01 `saturation`/contrast and T02 `preferred size`/window growth already independently judged acceptable and unchanged. State Java `Properties.load`/GUI behavior NOT RUN, Owner final acceptance pending. Report PASS/FAIL/BLOCKED, ACCEPT/REVISE/DEFER and finding disposition and numerical gates.

## Publication boundary

Publish **only** the new immutable English review report `reviews/QP-RV-017-C01-I02.md` as one checked non-force commit to `main` after verifying current remote HEAD. Verify publication and exact changed-file scope. Return concise Russian handoff with published SHA, report path, verdict and residual risks.

Do not edit source/target resources, index, dictionaries, issue register, assignments, governance, state or previous reports. Do not accept B17, dispatch B18.01 or initiate C01-I03. The Owner retains final acceptance.
