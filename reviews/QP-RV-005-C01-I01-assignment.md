# QP-RV-005 — Independent localization review C01-I01

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-005; translation task: QP-TR-005
Block: B05_viewer_common_actions; QuPath v0.7.1; cycle/iteration C01-I01 (1/5)
Scope: full initial independent technical, semantic and terminology-traceability review. No Owner acceptance or context-usage promotion authorized.

## Pinned artifacts
- Project assignment: assignments/QP-TR-005-C01-I01.md @ 176ff14412a80f2d28c8772f4c7e3dd81721f1d4.
- Candidate commit: 8ad3379c0ee50cf621662ad0c58197fe117ce2c4; parent 176ff14412a80f2d28c8772f4c7e3dd81721f1d4.
- English source: blocks/en/B05_viewer_common_actions.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366; blob 02cc876c9bc40ce35f77bfc1e73279e673e75184.
- Russian candidate: blocks/ru/B05_viewer_common_actions.properties @ candidate; blob db3c45638b437d3fa99ec6107ed26575ec9c00c3.
- Terminology index: blocks/term-usage/B05_viewer_common_actions.csv @ candidate; blob 6cfb0c6836c1c7a2276b64876d2210525498f3e8.
- Translator report: reports/QP-TR-005-C01-I01.md @ candidate; blob 7500c6584c2ac9b63b9fdff6027f798d69c05b26.
- Reviewer role and browser protocol: prompts/reviewer.md, docs/browser-execution.md @ 176ff14412a80f2d28c8772f4c7e3dd81721f1d4.
- Normative traceability: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob 78704de31a0216365f7d9d448237b26d952bb889.
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e; blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63; blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Terminology issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; QP-TI-001 unrelated/nonblocking.
- Contextual precedent: reviews/QP-TR-002-closure.md and reviews/QP-TR-004-closure.md @ 176ff14412a80f2d28c8772f4c7e3dd81721f1d4; no blanket approval of new usages.

## Independent review
1. Verify candidate commit parent and only three authorized additions. Independently verify all 56 ordered unique English/Russian keys; preserve source boundaries, comments, blank lines, separators, 63 physical split lines, literal backslash-n escapes, quote syntax and grid dimensions/orientations. Check no unwanted placeholders or malformed resource values.
2. Review every UI label and description for accurate and idiomatic semantic correspondence, including overview, scalebar, Z-projection controls, navigation, synchronized viewers, resolution matching, attach/detach, grid layout, annotations, measurement tables, TMA core, detection objects, preferences, brightness/contrast, channels, point annotation and convex hull.
3. Independently reconstruct English professional terminology occurrences BEFORE comparing the submitted CSV. Audit 34 claimed rows across 22 property keys, 14 terms, source-order occurrence indexing, full coverage, compounds, glossary pairs/blob and statuses, actual source and target fragments, independent repeated Object mapping, CSV 11-column schema, issue references and all 34 pending_review statuses.
4. Explicitly assess Translator T01 (Z-project overlay translated as 'панель Z-проекции' based on controls); T02 (Detection object-category usage); T03 (full/short TMA core expressions). Check Slide -> препарата versus glossary Slide -> Предметное стекло; Scalebar -> линейка; and ambiguities in target attribution. Log findings, not presumptions.
5. Report technical integrity, semantic correctness, professional traceability, scope, open findings (stable QP-RV-005-F01 onward with severity, blocking, key and corrective action), risks and limitations, verdict PASS/FAIL/BLOCKED and recommendation ACCEPT/REVISE/DEFER. Independent PASS does not authorize B05 acceptance; 34 contextual usages require Owner decision. No runtime claim without execution.

## Publication
Publish ONLY immutable English reviews/QP-RV-005-C01-I01.md in one checked non-force commit to main. Do not modify translations, indexes, dictionaries, governance, assignments or project state. Return concise Russian handoff with verdict, report path and published commit SHA. Do not launch any correction iteration.
