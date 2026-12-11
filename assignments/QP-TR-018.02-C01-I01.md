# QP-TR-018.02 — Translation assignment C01-I01

Status: ACTIVE — Owner-mediated dispatch. Context: qupath-ru-localization. QuPath v0.7.1. Block B18.02_preferences_tools. 46 keys, 54 physical lines, iteration 1/5.

## Pinned evidence
- blocks/en/B18.02_preferences_tools.properties @ 7c098d78e3503ec00a41fd30e3b097581b71925d, blob 8a18c9851c0d332a6400a45d7cb1d743f400ce67.
- dictionaries/qupath_glossary_interface.csv @ 817c4623f5e0bc02ea03752579785180a3547d63, blob f683f5d686c1993eada4b7649e3d9d9436193f44.
- dictionaries/qupath_glossary_professional.csv @ f1c41ca41326036df1f434f64a1ae374b562b00e, blob 92c6a91febb4870ab5f79e92b2d8a3c89067e5f4.
- docs/terminology-traceability.md and dictionaries/terminology-issues.csv @ 6d3e41d7fe64948da0f8f6dfe777c2cd310706ff, blobs 78704de31a0216365f7d9d448237b26d952bb889 and eebf4b4069bca8e82c4386e69090a07d6ac99b3a.
- prompts/translator.md and docs/browser-execution.md @ 554ea7a9d3eaea00336e1db0ff80137f5de3d8e1; load AGENTS.md, PROJECT_STATE.md, block registry and applicable READMEs; common governance AleksandrUlianov/ai-development-governance @ c76033ac998791845e9e81fe8e8c77ebcacf2183.

## Scope
Translate all 46 values preserving exact source keys/order, 54 physical lines, blank lines, separators, terminal LF, literal escapes and emphasis asterisks, numeric defaults and protected identifiers. Distinguish pixel snapping, ROI clipping against parent and child annotations, brush diameter and magnification, multipoint counting, wand colorspace/smoothing/sensitivity/overlays, image pyramid threshold, TMA downsample factor and full resolution, display versus format locale, decimal separator, measurement thumbnails and object IDs, undo levels versus hierarchy size, script and user directories. Preserve misspelled source key wandSensivity. Use accepted UI labels and normative professional occurrence reconstruction, compound precedence, actual fragments, all eligible usages pending_review. Report exact structural checks and runtime limitations.

## Outputs
Only blocks/ru/B18.02_preferences_tools.properties, blocks/term-usage/B18.02_preferences_tools.csv, reports/QP-TR-018.02-C01-I01.md in one checked non-force main commit. Verify remote HEAD, exact diff and blobs. Russian handoff. No independent review, approval, acceptance or next dispatch.
