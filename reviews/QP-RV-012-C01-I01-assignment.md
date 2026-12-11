# QP-RV-012 — Independent Localization Review C01-I01

**Status:** ACTIVE — ready for Owner-mediated independent Reviewer dispatch.
**Context:** `qupath-ru-localization`.
**Review task / translation task:** QP-RV-012 / QP-TR-012.
**Block / version:** B12_tma_menu / QuPath v0.7.1.
**Cycle / iteration:** C01-I01 (1/5).
**Assignment type:** Full independent technical, semantic and normative terminology review.

## Exact pinned evidence

- Translator assignment: `assignments/QP-TR-012-C01-I01.md` at `cda8f7e7413d022b3cba4e14e0ebc0ace9a04cee`, Git blob `c0253d42c8551ed3ff73db7b712c08af33a26f49`.
- Translator candidate: `9901ab112606b24a05d0b3e31fa83e9328953714`, parent `cda8f7e7413d022b3cba4e14e0ebc0ace9a04cee`.
- English source: `blocks/en/B12_tma_menu.properties` at `52e4d5a6f59dd85cb02befbb20ea4221cc888a08`, blob `bdf39694a48b9ca9794d907cbdab70e7ebaac495`.
- Russian candidate: `blocks/ru/B12_tma_menu.properties` at candidate, blob `0948fe45b418b6c6bc13853b59383066392de59f`.
- Professional usage index: `blocks/term-usage/B12_tma_menu.csv` at candidate, blob `5eb132f683fdb1e558155fa494f9eeac454f8d4c`.
- Translator completion report: `reports/QP-TR-012-C01-I01.md` at candidate, blob `8d3369a08905632565ef26a0abb88c3d069ee0b7`.
- UI glossary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Issue register: `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Normative terminology traceability: `docs/terminology-traceability.md` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `78704de31a0216365f7d9d448237b26d952bb889`.
- Reviewer role `prompts/reviewer.md`, browser protocol `docs/browser-execution.md`, project `AGENTS.md` and common governance (Constitution, methodology and software localization profile) are binding. Common governance revision reported by Translator: `c76033ac998791845e9e81fe8e8c77ebcacf2183`.

## Independent verification requirements

1. **Publication provenance and boundaries.** Independently confirm the candidate parent and exactly three newly added authorized files: RU properties, B12 terminology CSV and immutable English Translator report. Verify no English source, dictionaries, accepted blocks, issues, assignments, governance, historical reports or project-state modifications in the candidate.
2. **Technical invariants.** Check all 25 unique English/Russian keys, original order, 32 physical split lines, comment/blank positions, key separators, terminal newline and all protected escapes. Verify three literal `\\n` escapes with aligned distribution per property. Do not claim standalone `Properties.load` execution unless run.
3. **Full linguistic and operational semantics.** Examine all 25 values for natural Russian GUI labels and descriptions and pinned UI-glossary correspondence. Distinguish grid/core, manual core diameter and rectangular annotation restriction, relative row/column direction, selected object scoping, relabeling, metadata reset versus grid deletion, and convex hull of detections versus physical TMA core boundary. Verify optional deletion and qualified measurement reliability associated with artifacts.
4. **Normative terminology reconstruction.** BEFORE inspecting the candidate CSV, scan English **property values** against the exact pinned professional glossary, accounting for case, compound, abbreviations, plural and contextual bare `core/cores`. Independently determine the total occurrence count and canonical-term distribution, including longest-match rules and overlapping terms. Only afterward compare against submitted index: all 11 fields, logical identities, contiguous source-order occurrence indices, exact source and target fragments, actual glossary blob, approved glossary statuses, pending-review usage statuses and empty issue IDs. **Do not assume 31 occurrences are correct.**
5. **Explicit T01 high-attention determination.** For `Action.TMA.relabel.description` (*Relabel the cores of a TMA grid*), independently determine if the bare `cores` constitutes an additional `TMA core` professional occurrence separate from `TMA grid` under the normative compound and overlap rules. These English spans are disjoint; assess whether `TMA grid` only is an omission. If non-compliant, report a clear independent finding with severity, corrective row expectations and a REVISE recommendation as appropriate. Do not silently reinterpret the contract, introduce a glossary revision or grant an implicit exception.
6. **Independent source observations.** Assess A01 (convex hull of detection points versus cells located near core edge), A02 (bare `core/cores` shorthand and explicit TMA), T01 above, and runtime R01. Separate upstream ambiguities from Translator defects. Distinguish annotations, detections and measurements context.
7. **Verdict and publication.** Report all independent gates, PASS/FAIL/BLOCKED, recommendation ACCEPT/REVISE/DEFER, precisely attributable findings/severities, residual runtime risks, and explicit boundary of static versus executed tests. No Owner acceptance or term approval is implied.

## Authorized publication

Publish ONLY new immutable English `reviews/QP-RV-012-C01-I01.md` in one checked non-force commit to `main`. Do not change RU/EN resources, indices, dictionaries, issues, assignments, prior reports or state. Verify publication and return concise Russian handoff with verdict, findings, report path and published commit SHA. Do not accept B12, initiate C01-I02 or dispatch B13; Lead Orchestrator handles Owner decision.
