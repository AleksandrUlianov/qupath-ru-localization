# QP-RV-008 — Independent localization review C01-I01

Status: ACTIVE — ready for Owner-mediated Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-008; translation task: QP-TR-008
Block: B08_classify_analyze_menu; QuPath v0.7.1
Cycle: 1; iteration: 1 of 5.
Scope: full first-iteration independent technical, linguistic, mathematical/biomedical semantic, glossary and professional terminology occurrence review.

## Exact pinned evidence
- Translator assignment: assignments/QP-TR-008-C01-I01.md @ 22e254baf8158a8c42d5416264ce2972a26e1b18; blob d72ed26cb544bdc6eaba47f5fc7f0fe221a1d54f.
- English source: blocks/en/B08_classify_analyze_menu.properties @ 54b58adbcdf9604be52e16eb32c8fb70c63c013b; blob 6ed39dd5179b2840c7f49d8e1ed9093e13755fea.
- Candidate commit: dd9dfaed75bb20a3df5a335de02676037baf7350; parent 22e254baf8158a8c42d5416264ce2972a26e1b18.
- Russian resource: blocks/ru/B08_classify_analyze_menu.properties @ candidate; blob 3af5335ae15b07573567e78bce75a8f46a66eb2e.
- Professional usage index: blocks/term-usage/B08_classify_analyze_menu.csv @ candidate; blob f9138af1a65833eaaf474f2090985ab10e9c02f3.
- Translator report: reports/QP-TR-008-C01-I01.md @ candidate; blob 74e62684a15fd52059f910d4a6e0563072b3ddf0.
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e; blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63; blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Terminology issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff.
- Normative traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff; blob 78704de31a0216365f7d9d448237b26d952bb889.
- Reviewer role and browser protocol: prompts/reviewer.md and docs/browser-execution.md @ 22e254baf8158a8c42d5416264ce2972a26e1b18. Project AGENTS.md and applicable common AI Development Governance also binding.
- Prior B01–B07 accepted contextual mappings are precedents, NOT blanket approval of new B08 usages.

## Independent validation requirements
1. Independently compare every one of the 29 English/Russian key-value pairs. Verify ordered uniqueness, exact key spelling (especially upstream singular Action.Analyze.Features.shapeFeature.description), exact 40 physical split lines, comments, blank lines, terminal newline, 4 per-key literal backslash-n escaped sequences and protected technical tokens/abbreviations including 2D and approved DAB -> ДАБ mapping. Do not equate static resource inspection with an executed Java Properties.load check.
2. Independently assess all translations for UI consistency, Russian grammar and technical meaning: object vs pixel classification, reset classifications of detections, preprocessing and color deconvolution, stain vectors and precisely TWO stains (hematoxylin/eosin OR hematoxylin/DAB), brightfield, tile intensity measurements, classifier training and merging classified tiles; weighted SUM of corresponding neighboring-object measurements, intensity versus shape features, features of detection objects, spatial analysis and centroids.
3. Independently verify signed versus unsigned distance rules precisely: closest annotation FOR EACH CLASSIFICATION, unsigned zero when centroid lies inside an annotation, signed negative distance to annotation BOUNDARY when inside, and centroid-to-centroid distances for each classification. Ensure no source mathematical distinctions are lost and assess whether Russian 'для каждого класса' correctly reflects 'for each classification'. Examine whether 'обнаруженных объектов' accurately denotes classified detections versus detection process.
4. Before consulting CSV, independently reconstruct all professional occurrences by reading English SOURCE property VALUES and pinned professional dictionary, with compound precedence, repeated independent tokens, per-key source-order ordinals and distinct target attribution; compare with claimed 69 occurrences, 33 canonical terms. Verify all 11 RFC-4180 fields, actual fragments and Russian inflections, glossary pair identity, exact glossary blob, statuses 69 glossary_status=approved and 69 usage_status=pending_review, empty issue IDs and no invented/dropped nested terms. Pay special attention to Detection / Detection object, Classification, Stain vector / Stain, Hematoxylin, Centroid, Region, Intensity / Feature and any compound terms.
5. Explicitly assess Translator observations T01–T07 and report their disposition: contextual Detection, Classification, brightfield and DAB, stain compound/hematoxylin counting, inflected Centroid/Region and signed-distance math, upstream shapeFeature key singular, generic intensity-based features versus compound intensity/shape features.
6. Independently verify candidate parent and EXACTLY three newly added authorized files, with no alterations to English source, dictionaries, old blocks, project state or previous evidence. Record separate PASS/FAIL/BLOCKED gates for technical integrity, semantics/math, UI glossary, professional traceability and publication scope. For any findings assign stable QP-RV-008-FNN IDs with key, severity, blocking flag, evidence and exact fix; list nonblocking risks separately. Declare overall PASS/FAIL/BLOCKED and recommendation ACCEPT/REVISE/DEFER, with explicit lack of runtime QuPath GUI/Java verification where not performed.

## Authorized publication
Publish ONLY immutable English reviews/QP-RV-008-C01-I01.md in ONE checked non-force commit to main, after verifying the current remote head. Do NOT modify the translation, terminology index, source, dictionaries, issues, governance, assignments or project state. Reviewer PASS or ACCEPT recommendation never approves 69 pending usages or final B08 acceptance; those require explicit Owner approval. Do not start a later Translator iteration. Return concise Russian handoff with verdict, findings/risks, recommendation, report path and published commit SHA.
