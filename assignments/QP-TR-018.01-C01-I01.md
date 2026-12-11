# QP-TR-018.01 — Translation assignment C01-I01

Status: ACTIVE — ready for Owner-mediated dispatch.
Context: qupath-ru-localization. QuPath v0.7.1. Block: B18.01_preferences_general. Cycle 1, iteration 1/5. Expected keys: 56.

## Pinned evidence
- English source blocks/en/B18.01_preferences_general.properties @ 7dfd3bb70b72adf0f8beaa460926e61f2b1108db, blob 6409f980b0435507f1d43c18ca999430712e4483.
- UI dictionary dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63, blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- Professional dictionary dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e, blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- Normative docs/terminology-traceability.md and dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff, blobs 78704de31a0216365f7d9d448237b26d952bb889 and eebf4b4069bca8e82c4386e69090a07d6ac99b3a.
- Translator role prompts/translator.md and docs/browser-execution.md @ 554ea7a9d3eaea00336e1db0ff80137f5de3d8e1; load AGENTS.md, PROJECT_STATE.md, block registry and applicable READMEs. Common governance AleksandrUlianov/ai-development-governance @ c76033ac998791845e9e81fe8e8c77ebcacf2183.

## Scope and verification
Translate all 56 values, preserving ordered keys, 62 physical lines, comments, blank lines, terminal LF, literal escapes, two continuation backslashes and indentation. Preserve numeric limits, inequality operators, percentages, protected identifiers Groovy, Java, QuPath, Bio-Formats, INFO, DEBUG, TRACE, ALL, H&E and H-DAB. Distinguish available memory from maximum Java memory, tile-cache fraction, processor limits versus thread label, masking names to reduce bias, project file existence checks, startup script and update checks, deprecated versus experimental commands, detection hierarchy display, automatic image-type estimation versus prompting or leaving unset, stain separation and cell detections. Preserve references to Help and None consistently with accepted UI translations. Reconstruct professional occurrences under normative contract; all eligible new usages pending_review; no glossary edits. Report exact structural checks and limitations; do not claim runtime testing unless executed.

## Authorized outputs
Only blocks/ru/B18.01_preferences_general.properties, blocks/term-usage/B18.01_preferences_general.csv and immutable English reports/QP-TR-018.01-C01-I01.md in one checked non-force main commit. Verify current remote HEAD, exact diff and output blob SHAs. Return concise Russian handoff. No independent review, acceptance, next iteration or B18.02 dispatch.
