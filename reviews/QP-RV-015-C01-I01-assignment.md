# QP-RV-015 — Independent full localization review, C01-I01

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Project / context:** QuPath Russian Localization / `qupath-ru-localization`.
**Tasks:** Reviewer QP-RV-015 independently reviews Translator QP-TR-015.
**Block:** B15_svg_bioformats_extensions, QuPath v0.7.1.
**Cycle/iteration:** C01-I01 (1/5).
**Assignment type:** Full independent technical, linguistic, operational and normative terminology review.

## Exact pinned evidence

- Translator assignment: `assignments/QP-TR-015-C01-I01.md` at `c471f668a00b09670b06eafd221022b7f502f009`, blob `315262fefd8c0534f33c57ee9d1d528bc100b1f8`.
- Translator candidate: `a11e7247e42a2ef7111fba13da449e317e13f705`, direct parent `c471f668a00b09670b06eafd221022b7f502f009`.
- English source: `blocks/en/B15_svg_bioformats_extensions.properties` at `33bd9e9f70ca68da15c8c708f8413e063581b0a2`, blob `53b32a271ce0a97a0c8e83f3f62edd8a778a5718`.
- Russian candidate: `blocks/ru/B15_svg_bioformats_extensions.properties` at Translator candidate, blob `77dedfc6adc05afc5a43e844008823d1909f215d`.
- Professional occurrence index: `blocks/term-usage/B15_svg_bioformats_extensions.csv` at Translator candidate, blob `f988d2e8132a4df13d1fb072007f4b6535b01329`.
- Immutable Translator report: `reports/QP-TR-015-C01-I01.md` at Translator candidate, blob `ae7af655e5ed0e440e4cf19bd40572666abe8698`.
- UI glossary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative terminology traceability: `docs/terminology-traceability.md` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `78704de31a0216365f7d9d448237b26d952bb889`.
- Issue register: `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Local governance `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `blocks/README.md`; common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodology, registry, localization profile). Load applicable authoritative documents.

## Independent review gates

1. **Commit boundaries.** Verify candidate SHA, parent and exactly three added authorized paths: RU B15 properties, B15 professional index, immutable English Translator report. Confirm source/dictionaries/contracts/prior accepted blocks not changed.
2. **Technical resource integrity.** Compare all **30 unique keys** and source order, key-value separators, source comments/blank lines and exact EN/RU physical structure (**37 physical lines**, clarify terminal newline convention). Verify **three literal escaped `\\n`** sequences in the corresponding properties and **two `{0}` placeholders** without substitution; preserve protected identifiers and URL: QuPath, SVG, RGB, ROI, Bio-Formats, OME-TIFF, OME-Zarr, `.ome.zarr`. Confirm no continuation lines, and distinguish static syntax checks from `java.util.Properties.load` execution.
3. **Full linguistic and operational review.** Independently verify all **30** Russian values. SVG selected-region export versus current-viewer snapshot, raster-rendered RGB versus editable vector annotations/ROI, correct output format; Bio-Formats reading/writing and availability dependency, OME-TIFF region output with pyramids versus OME-Zarr export; `1` means non-pyramidal for consecutive-level downsampling, not an arbitrary scale; tile width/height; all z-slices versus one current z-slice, all timepoints versus current timepoint; export directory must not already exist, keeping QuPath open, export completion, thread counts. Confirm no invented functionality.
4. **Normative terminology reconstruction.** BEFORE inspecting candidate CSV, independently scan all **English source values** using the complete pinned professional glossary and normative traceability contract. Include morphological and contextually justified occurrences, disjoint repeats and compound longest-match priority (no nested double counting). Reconstruct ALL eligible professional occurrences and compare against candidate's asserted **21 across 11 keys and 10 canonical terms**; do not assume count is correct. CSV-aware parsing of all 11 fields; validate canonical English/Russian pairs, exact glossary blob, logical-key uniqueness, positive contiguous occurrence indices per key/term, source-order row positions and real source/target fragments. All `usage_status` must be `pending_review`; no issue ID unless contract requires.
5. **Explicit T01/T02 evaluation.** Decide whether `image pyramids` and adjectival `pyramidal` are contextually eligible mappings of `Pyramidal image` and correctly separated from `Pyramidal level`; verify compound priority for pyramid-related terms, including source `pyramidal level`. Reassess disjoint plural/singular `timepoints`/`timepoint` under `Time point` and all independently repeated `z-slices`/`z-slice` under `Z-slice`. Check candidate canonical tally: Region 2, RGB 2, Annotation 2, ROI 2, Pyramidal image 2, Downsample 2, Pyramidal level 1, Tile 2, Z-slice 3, Time point 3. Reject unjustified overlaps or omissions.
6. **Observations and risks.** Examine A01 repeated `using Bio-Formats` in original English `Extension.BioFormats.description`; distinguish source anomaly from translation error. Preserve R01 static-only runtime gap and R02 Owner approval of terminology; identify other defects with stable IDs and severity.
7. **Independent verdict.** Report PASS/FAIL/BLOCKED and ACCEPT/REVISE/DEFER with all findings, exact reconstructed terminology count, 30/30 linguistic assessments, technical integrity checks, and Owner gate. Translator self-verification is evidence to test, not a substitute for independent review.

## Publication boundary

Publish **only** the new immutable English review report `reviews/QP-RV-015-C01-I01.md` as one checked non-force commit to `main` after verifying current remote HEAD. Verify publication and exact changed-file scope. Return concise Russian handoff with published SHA, report path, verdict and residual risks. Do not edit resources, index, dictionaries, issue register, assignment, prior reports, governance or state; do not approve usages, accept B15, initiate C01-I02 or dispatch B16.
