# QP-RV-011 — Independent Localization Review C01-I01

**Status:** ACTIVE — ready for Owner-mediated independent Reviewer dispatch.
**Context:** `qupath-ru-localization`.
**Review task / translation task:** QP-RV-011 / QP-TR-011.
**Block / version:** B11_window_menu / QuPath v0.7.1.
**Cycle / iteration:** C01-I01 (1/5).
**Assignment type:** Full independent technical, semantic and normative terminology review.

## Exact pinned evidence

- Translator assignment: `assignments/QP-TR-011-C01-I01.md` at `650ab945d565482f37761f81e1271fc79adfbf2c`, blob `f0e10e18f01f045c9d182d6a954ae218258659b0`.
- Translator candidate: `694a064f4029e61934c558b8f30ac245ca982521`, parent `650ab945d565482f37761f81e1271fc79adfbf2c`.
- English source: `blocks/en/B11_window_menu.properties` at `366742346036dbe4843bacf4556662c441655865`, blob `4cca77dcfbf1908a9f41434167e2a02e1c109212`.
- Russian candidate: `blocks/ru/B11_window_menu.properties` at candidate, blob `3034b84f849aec8b91c8bedf026ce1768e646d5c`.
- Professional usage index: `blocks/term-usage/B11_window_menu.csv` at candidate, blob `b49ba7c4383f3226df17dda9fe3d222074a02e26`.
- Translator completion report: `reports/QP-TR-011-C01-I01.md` at candidate, blob `b6a4c12c160f075ce78545a38fd8116d302279b1`.
- UI glossary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Issue register: `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Normative terminology traceability: `docs/terminology-traceability.md` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `78704de31a0216365f7d9d448237b26d952bb889`.
- Reviewer role `prompts/reviewer.md`, browser protocol `docs/browser-execution.md`, project `AGENTS.md` and common governance (Constitution, methodology and software localization profile) are binding. Common governance revision reported by Translator: `c76033ac998791845e9e81fe8e8c77ebcacf2183`.

## Independent verification requirements

1. **Publication provenance and boundaries.** Independently confirm the candidate parent and exactly three newly added authorized files: RU properties, B11 terminology header-only CSV, and immutable English Translator report. Verify no English source, dictionaries, accepted blocks, issues, assignments, governance, historical reports or project-state modifications in the candidate.
2. **Technical invariants.** Check all nine unique English/Russian keys, original order, 13 physical split lines, comment/blank positions, key separators, terminal newline and all protected escapes. Verify exactly one literal `\\n` escape in each resource, a physical continuation backslash immediately following it at end of line and exactly two spaces of indentation at the beginning of the next physical line in `Action.Window.systemMenubar.description`. Independently assess Java `.properties` continuation interpretation and effective value, especially that physical continuation is not mistaken for a second literal newline. Do not claim standalone `Properties.load` execution unless run.
3. **Full linguistic and operational semantics.** Examine all nine values for natural Russian GUI labels and descriptions and pinned UI-glossary correspondence. Distinguish centering *all* application windows versus *only partially or completely off-screen* windows; system menu bar (where supported) versus a separate menu bar in each window; current image's name in the **main window title bar** versus other locations. Detect ambiguity or unwarranted semantic expansion.
4. **Normative terminology reconstruction.** BEFORE inspecting the candidate CSV, scan English **property values** against the exact pinned approved professional glossary, accounting for case, compound and inflected forms and avoiding property-key or UI-glossary strings. Independently determine whether the claimed **zero professional occurrences** is correct. If zero, verify precisely the normative 11-field header-only CSV, valid empty index, no statuses/issues and correct repository blob. If nonzero, report omissions and failure; never infer zero solely from the Translator report.
5. **Source formatting observation A01.** Independently assess `QP-TR-011-A01` (the `\\n\\` + indented physical continuation), whether syntax is valid static Java-properties encoding, whether Russian preserved it, any runtime display risk; separate upstream formatting and translator-origin defects. Report any other source anomalies found.
6. **Verdict and publication.** Report all independent gates, PASS/FAIL/BLOCKED, recommendation ACCEPT/REVISE/DEFER, precisely attributable findings/severities, residual runtime risks, and explicit boundary of static versus executed tests. No Owner acceptance or term approval is implied.

## Authorized publication

Publish ONLY new immutable English `reviews/QP-RV-011-C01-I01.md` in one checked non-force commit to `main`. Do not change RU/EN resources, indices, dictionaries, issues, assignments, prior reports or state. Verify publication and return concise Russian handoff with verdict, findings, report path and published commit SHA. Do not accept B11, initiate C01-I02 or dispatch B12; Lead Orchestrator handles Owner decision.
