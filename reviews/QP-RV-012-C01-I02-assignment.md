# QP-RV-012 — Independent Limited Re-Review C01-I02

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Context:** `qupath-ru-localization`.
**Tasks:** Reviewer QP-RV-012; Translator QP-TR-012.
**Block:** B12_tma_menu, QuPath v0.7.1.
**Cycle/iteration:** C01-I02 (2/5).
**Assignment:** Limited independent verification of the single blocking terminology-index defect QP-RV-012-F01. The C01-I01 full linguistic and technical review already passed; do not broaden the correction scope without finding new independent evidence.

## Immutable evidence pins

- Initial candidate: `9901ab112606b24a05d0b3e31fa83e9328953714`, parent `cda8f7e7413d022b3cba4e14e0ebc0ace9a04cee`.
- Initial independent full review: `reviews/QP-RV-012-C01-I01.md` at `097c1cdf172de1c77def9b1d7d3a25f4b94c035a`, blob `62b246bb8216c45713920303c905a9631502cfa7` (FAIL/REVISE due exclusively to F01; 25/25 linguistics/structure PASS).
- Corrective Translator assignment: `assignments/QP-TR-012-C01-I02.md` at `3afe59e6894fd83d62e0265f0af7e033fd196899`, blob `c3e3bde77982b4a8fb817e77c1bc703d441e0783`.
- Corrected candidate: `fc02df10ac31dc78027952085f16a3d5f9090f7c`; direct parent `3afe59e6894fd83d62e0265f0af7e033fd196899`.
- Original index `blocks/term-usage/B12_tma_menu.csv` at `9901ab112606b24a05d0b3e31fa83e9328953714`, blob `5eb132f683fdb1e558155fa494f9eeac454f8d4c`.
- Corrected index `blocks/term-usage/B12_tma_menu.csv` at corrected candidate, blob `3f5bbad231766b9426f6cdb15daa5fda69b06d1b`.
- New immutable correction report `reports/QP-TR-012-C01-I02.md` at corrected candidate, blob `678656e2943b3e23845599a90ae4be5e3af8c481`.
- English source `blocks/en/B12_tma_menu.properties` at `52e4d5a6f59dd85cb02befbb20ea4221cc888a08`, blob `bdf39694a48b9ca9794d907cbdab70e7ebaac495`.
- Russian target `blocks/ru/B12_tma_menu.properties` at initial and corrected candidates, blob `0948fe45b418b6c6bc13853b59383066392de59f`.
- Professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Issue register `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Normative terminology traceability `docs/terminology-traceability.md` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `78704de31a0216365f7d9d448237b26d952bb889`.
- Project governance `AGENTS.md`, Reviewer role `prompts/reviewer.md`, browser execution protocol `docs/browser-execution.md`; common governance revision `c76033ac998791845e9e81fe8e8c77ebcacf2183`.

## Independent verification procedure

1. Confirm corrected candidate has exactly direct parent above and two authorized changes: one CSV modification with exactly one line inserted, no deletions, and one newly added immutable English correction report. Confirm exact pinned blob identities, English and Russian source stability, dictionaries, normative contract, issue register and prior reports unmodified.
2. **Independently compare original and corrected CSV using an actual quote-aware CSV parser.** Verify header unchanged, exactly 31 existing data records preserved byte-for-byte and in original relative order, exactly one new data record, no other status or field change, 32 unique logical keys and 11 columns for every row, positive contiguous occurrence indices per key/term, correct source order, terminal newline.
3. Independently validate the exact required inserted record and source/target fragments:
```csv
B12,Action.TMA.relabel.description,TMA core,Керн TMA,1,cores,кернов,92c6a91febb4870ab5f79e92b2d8a3c89067e5f4,approved,pending_review,
```
Confirm it occurs immediately before the existing `TMA grid` record for the same property. The English `cores` and `TMA grid` are disjoint source spans; clarify the invalid former overlap rationale T01 is superseded, not left normative.
4. Independently verify the full **32** occurrence set across eight canonical terms, with counts: TMA grid 13, TMA core 4, Object 6, Detection 3, Convex hull 2, Cell 2, Annotation 1, Measurement 1. Confirm every `glossary_blob_sha` exactly `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`, `glossary_status=approved`, `usage_status=pending_review`, empty issue ID; no hidden term approval.
5. Check full C01-I01 independently verified semantics, 25/25 keys, 32 physical lines and three literal escaped newlines remain applicable because EN/RU resource blobs are unchanged. Do **not** substitute the Translator's self-check for this review. A01/A02 source observations Low nonblocking; Java `Properties.load` and live QuPath GUI were NOT RUN.
6. State independently whether QP-RV-012-F01 is **RESOLVED** or **UNRESOLVED**, and report overall PASS/FAIL/BLOCKED, recommendation ACCEPT/REVISE/DEFER and all findings. A PASS/ACCEPT recommendation only permits Owner consideration; B12 is not automatically accepted, and all 32 usages require explicit contextual Owner approval.

## Authorized publication boundary

Publish ONLY the new immutable English report `reviews/QP-RV-012-C01-I02.md` in a single non-force checked `main` commit after verification. Do not edit resources, indices, dictionaries, issues, assignments, governance, project state, or historical reports. Return concise Russian handoff with verdict, report path, published SHA and residual risks. Do not approve the 32 usages, accept B12, start C01-I03, or dispatch B13.
