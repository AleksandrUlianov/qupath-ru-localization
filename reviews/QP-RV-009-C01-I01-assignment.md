# QP-RV-009 — Independent localization review C01-I01

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-009; translation task: QP-TR-009
Block: B09_view_menu; QuPath v0.7.1
Cycle: 1; iteration: 1 of 5.
Scope: first-iteration independent technical, linguistic, UI, domain semantics, source anomaly and professional terminology review.

## Pinned evidence
- Translator assignment: assignments/QP-TR-009-C01-I01.md @ c77c639f7d5c24d1d03e32895c130aae19640705; blob 7bb90d3c54b2b0b807201eb571c4f98cb4475690.
- English source: blocks/en/B09_view_menu.properties @ a97ed61f2dcbde045f0ba106c5d6bf2932496171; blob d8838f6f637d0dfbf6a8445f87afe873099cef86.
- Candidate: 596f21ccdb1cec8a859b69bf7bb396cd4d6398c8; parent c77c639f7d5c24d1d03e32895c130aae19640705.
- Russian resource: blocks/ru/B09_view_menu.properties @ candidate; blob 514c8a40c343f050981f4e9c0b6f8acbc7247e02.
- Professional usage index: blocks/term-usage/B09_view_menu.csv @ candidate; blob c39721ddd1956b0aeb91c197947d3d67ce04c1f1.
- Translator completion report: reports/QP-TR-009-C01-I01.md @ candidate; blob 052a809398e67f7d07f37feaa74197bbf9350f8a.
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e; blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63; blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Terminology issues: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a.
- Normative terminology traceability: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob 78704de31a0216365f7d9d448237b26d952bb889.
- Reviewer prompt and browser execution protocol: prompts/reviewer.md and docs/browser-execution.md @ c77c639f7d5c24d1d03e32895c130aae19640705. Project AGENTS.md and applicable common AI Development Governance also binding.
- B01–B08 accepted contextual precedents are NOT blanket approval of new B09 uses.

## Independent review requirements
1. Inspect all 60 English and Russian property values independently, including labels and descriptions; verify exact unique ordered keys, structure (65 physical split lines), comments, blank lines, separators, terminal newline, 9 literal escaped newline sequences and protected technical values and identifiers. Distinguish static checks from actual Java Properties.load execution.
2. Independently validate Russian UI and operational meaning: multi-view grid row/column geometry and vertical/horizontal placement, last row/column deletion constraints, closing image before removing a viewer, channel viewer versus mini viewer and multiplex fluorescence, image rotation (visual only, coordinate system unaffected), tracking panning/zoom, active-viewer slide label, mouse/key visualizations, memory/cache, zoom/downsample behavior and all touch/trackpad gesture toggles.
3. Explicitly analyze QP-TR-009-A01 (Medium source inconsistency): English descriptions for Zoom.100, Zoom.10, Zoom.1 each incorrectly state 400%, conflicting with labels 100%/10%/1% and downsample 1/10/100. Confirm candidate preserved exact original numbers as authorized. Separately recommend a concrete Owner resolution: allow faithful contradictory text to stand, or authorize targeted corrected Russian display descriptions (100%, 10%, 1%) with source left unchanged, while respecting the original labels/downsample. Do not autonomously amend numeric strings or pronounce B09 accepted. State whether A01 should block final acceptance pending Owner decision, and how to disposition if Owner approves corrected target.
4. Evaluate QP-TR-009-A02: English typos 'size by side' and 'booth', ensuring Russian interpretation preserves intended side-by-side channel display and simultaneous zoom levels; source remains pinned. Evaluate T01: Downsample -> 'коэффициент понижения разрешения' (4), Slide -> 'предметного стекла' (2), and T02: 'Close viewer' versus description 'Close image in current viewer'; distinguish semantic and live GUI uncertainty.
5. Reconstruct professional glossary occurrences independently FROM SOURCE VALUES BEFORE comparing submitted CSV, longest valid compound precedence, repeated source-target matches, unique (block,key,term,index), contiguous per-term ordinals, exact canonical pairs and target inflections. Verify submitted claimed 11 occurrences across 6 terms (Cell 1, Channel 2, Fluorescence 1, Pixel 1, Slide 2, Downsample 4), 11 CSV fields, exact glossary blob, approved glossary_status, all pending_review and issue_id empty. Do not approve contextual usages.
6. Verify candidate parent, exact three authorized added files, immutable Translator report and unmodified dictionaries, English source, prior accepted blocks, project state. Report distinct gate PASS/FAIL/BLOCKED for technical, linguistic/semantic, UI glossary, professional traceability, publication and source-anomaly handling. Give stable finding IDs QP-RV-009-FNN for detected defects with key, severity, blocking flag, evidence and recommended fix. Keep source anomalies distinct from Translator defects. Distinguish verdict PASS/FAIL/BLOCKED and recommendation ACCEPT/REVISE/DEFER; if source A01 blocks unqualified acceptance, give explicit conditional recommendation and Owner decision required.

## Authorization boundary
Publish ONLY the immutable English review report reviews/QP-RV-009-C01-I01.md in exactly one checked non-force commit to main, after checking remote head. Do NOT edit source, translation, index, dictionaries, issues, governance, assignments or project state. Do not approve 11 term usages, accept B09, resolve source contradictions or initiate next Translator iteration. Return concise Russian handoff with verdict, findings/anomalies, recommendation, report path and published commit SHA.
