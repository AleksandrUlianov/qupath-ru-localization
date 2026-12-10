# QP-RV-004 — Independent localization review assignment (C01-I01)

Status: ACTIVE — awaiting Owner-mediated independent Reviewer dispatch.
Context ID: qupath-ru-localization
Review task: QP-RV-004
Translation task: QP-TR-004
Block: B04_overlay_actions
QuPath version: v0.7.1
Cycle / iteration: C01 / I01 (1 of maximum 5)
Expected source keys: 30

## Exact pinned inputs

- Reviewer role: prompts/reviewer.md @ 562e35ba705f047d4546cc65047fdaea8b389c34
- Browser protocol: docs/browser-execution.md @ 562e35ba705f047d4546cc65047fdaea8b389c34
- Traceability contract: docs/terminology-traceability.md @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff (blob 78704de31a0216365f7d9d448237b26d952bb889)
- English source: blocks/en/B04_overlay_actions.properties @ 543dc6ac90d2c4346c0f16f8308f211c2bd63366 (blob 05218f0b9572e276f766a8f7a4fb5ee49478a025)
- Exact Russian candidate: blocks/ru/B04_overlay_actions.properties @ 72063cef947e363c77b92aabe1efffebebbf6957 (blob efb8253ef20cd525eb7ea3cb4ad6fe8b6ebe105e)
- Professional usage index: blocks/term-usage/B04_overlay_actions.csv @ 72063cef947e363c77b92aabe1efffebebbf6957 (blob 88b77457cf3f2e48ce7482592f21a5a878969b20)
- Translator report: reports/QP-TR-004-C01-I01.md @ 72063cef947e363c77b92aabe1efffebebbf6957 (blob 06bd3ab6e4502a5350974e0d3b207cbfed2ccc08)
- UI glossary: dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63 (blob f683f5d686c1993eada4b7649e3d9d9436193f44)
- Professional glossary: dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e (blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4)
- Issue register: dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff (blob eebf4b4069bca8e82c4386e69090a07d6ac99b3a)
- Prior B02 contextual decision: reviews/QP-TR-002-closure.md @ 6c51d57e4fd2d3dcb6a460c9b5ab2fa4ce203245
- Governance: ai-development-governance @ c76033ac998791845e9e81fe8e8c77ebcacf2183
- Authorized output only: reviews/QP-RV-004-C01-I01.md

## Independent review scope

Independently review all 30 translated keys; compare key names/order, raw property syntax, 35 split lines, comments/blank lines, separators, literal escaped \\n newlines in connections and centroid description, exact source-vs-translation structure, placeholders, and all published output blob identities. Verify the candidate commit against parent: only the three assigned new files. Do not claim Java runtime/GUI validation unless run.

Reconstruct professional glossary occurrences independently from English and Russian resources BEFORE consulting the Translator index; then reconcile with its claimed 41 occurrences across 26 keys. Confirm approved dictionary entries, compound precedence and overlapping phrases, actual source/translation fragments, repeated occurrences and ordinals, glossary blob pin, statuses and issue links. New B04 contextual uses are all pending_review and require Owner approval after reviewer PASS; glossary approved and earlier B02 contextual approval are not blanket approvals.

Key focus areas:
1. Pixel classification and pixel overlay: source 'Show/hide the pixel overlay (used for pixel classification)' vs candidate wording 'наложение пикселей'; determine if it describes a pixel-classification overlay rather than pixels overlaid; assess whether the Pixel indexing alongside the Pixel classification compound is valid.
2. Annotation objects and Detection objects: consistent canonical/contextual Russian rendering, show/hide vs fill/unfill, exact ROI display semantics; explicitly check Owner-approved B02 Detection precedent without treating it as approval for B04.
3. Counting grid vs TMA grid, tissue microarray and core labels; accuracy of 'керны' vs approved TMA core and full tissue microarray terminology, expansion in help descriptions.
4. Cell boundary, nucleus, centroids and ROI: exact GUI display semantics, plurality, grammar, ROI references, classification-dependent shape/color and labels.
5. Delaunay triangulation, object connections, source literal \\n escape; idiomatic scientific Russian and terms absent from the glossary without unauthorized dictionary modifications.
6. Translator's T01–T04 contextual findings: independently assess each and classify any defects with key-specific evidence and severity.

## Reviewer publication and report contract

Reviewer MUST operate in separate ChatGPT session from B04 Translator. Publish ONLY reviews/QP-RV-004-C01-I01.md in English as a new immutable independent report. Verify current remote head before writing; use non-force expected-head CAS and verify published diff. Do not edit translations, term-usage indexes, dictionaries, reports, assignments, project state, or other files. If a concurrent update occurs, recheck current head, rebase report-only commit, never overwrite other work.

Report exact candidate/ref/blobs, 30-key coverage, 41 claimed index rows and independently reconstructed occurrence count, technical/semantic/traceability PASS/FAIL/BLOCKED, stable finding IDs QP-RV-004-F01 etc, severity, affected keys, evidence, blocking status and recommended disposition. Include explicit Owner-reserved contextual decisions and report limitations; finish with overall PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER recommendation. Reviewer PASS does not equal Owner acceptance. Return short Russian handoff with report path and publication SHA. No new iterations or agent dispatch.
