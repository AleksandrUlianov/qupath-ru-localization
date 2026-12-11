# QP-TR-018.02-C01-I01 — Localization Translator completion report

**Status:** READY_FOR_REVIEW  
**Role:** Localization Translator  
**Task:** QP-TR-018.02  
**Context:** `qupath-ru-localization`  
**Block:** `B18.02_preferences_tools`  
**QuPath:** v0.7.1  
**Cycle / iteration:** C01-I01 (1/5)  
**Date:** 2026-12-12

## Pinned authority and provenance

- Initial main / authorized parent: `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`.
- Assignment: `assignments/QP-TR-018.02-C01-I01.md` at that parent, Git blob `94eaf968a497067a71a969d8ab4f258ae499d050`.
- English source: `blocks/en/B18.02_preferences_tools.properties` at `7c098d78e3503ec00a41fd30e3b097581b71925d`, Git blob `8a18c9851c0d332a6400a45d7cb1d743f400ce67`.
- Approved UI glossary: `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, Git blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary: `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, Git blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative `docs/terminology-traceability.md` and `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Translator role `prompts/translator.md` and browser execution protocol `docs/browser-execution.md` at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`. Project entry point, state, block/dictionary READMEs and normative contract loaded.
- Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (AGENTS, Constitution, methodology, registry, software-localization profile).

## Authorized output blob identities

| Path | Git blob SHA |
|---|---|
| `blocks/ru/B18.02_preferences_tools.properties` | `0df4cbc9b553446e6304480f99823ee994414757` |
| `blocks/term-usage/B18.02_preferences_tools.csv` | `f228ed88ab7ad988e16e33d8fc795d1d5274059a` |
| `reports/QP-TR-018.02-C01-I01.md` | Resolved in the enclosing commit tree |

The enclosing commit SHA is communicated in the Russian handoff. Embedding it within this same-commit immutable report would introduce a circular content identity dependency.

## Translation decisions

- **Drawing-tool behavior:** automatic return to the Move tool after drawing an ROI excludes brush and wand. Pixel snapping to integer coordinates may be overridden by individual tools. ROI clipping prevents crossing parent-annotation boundaries or encroaching on child annotations; `shift` retains its source case and temporary override meaning.
- **Brush and points:** diameter sets the default, tile brush selects available tiles, and higher magnification creates a finer brush. Multipoint mode adds points to an existing object where possible; otherwise each click creates a new point. Point radius governs display in the viewer.
- **Wand:** color space, gray/darkness mode, smoothing, sensitivity and overlay-assisted region creation remain distinct. The smoothing and sensitivity defaults `4.0` and `2.0` are unchanged. Lower sensitivity values reduce attention to local intensities. The deliberately misspelled property keys `Prefs.Drawing.wandSensivity` and `Prefs.Drawing.wandSensivity.description` are preserved exactly.
- **Image pyramids and TMA:** the pyramid is permitted for a single-resolution image when **either** width **or** height exceeds the threshold. TMA export uses a downsample factor: larger factors produce smaller exported image dimensions, while **1** means full-resolution exported cores and may be slow. The separate `TMA core` and `Downsample` professional glossary concepts are maintained.
- **Locales:** global default may affect both display and formatting locales; display locale governs messages, whereas formatting locale governs dates, numbers and decimal point. The emphatic `*strongly*` and modal `*may*` source text retain paired asterisks; two additional literal `\\n` within each long default/format description, including those before the decimal-number line and the reset instruction, remain in their exact ordinal positions. English (United States) and decimal separator `.` are preserved.
- **Measurements and undo:** per-object thumbnail and object-ID column settings are distinct. Maximum undo history levels are a different bound from maximum object count in the hierarchy, above which undo is disabled for performance.
- **Directories:** scripts directory is for menu-accessible scripts; the QuPath user directory may additionally contain logs and extensions and requires restart after configuration. No inferred extra functions were added.

## Static self-validation

- **PASS:** exact **46 unique ordered English and Russian property keys**; same property-key spelling, including both `wandSensivity` identifiers; no missing, added or duplicated keys.
- **PASS:** exact **54 physical lines** in both resources; identical positions of structural blank lines and exact ` = ` separators, terminal LF and original no-continuation physical structure.
- **PASS:** **14 literal `\\n` escapes** in corresponding properties; **six literal emphasis asterisks** at corresponding property positions; no placeholders introduced; default numeric literals `4.0`, `2.0`, and export factor `1` retained.
- **PASS:** protected identifiers `QuPath`, `ROI`, `TMA`, and source-case `shift` were checked against context and preservation requirements; no alteration to source keys.
- **PASS:** English/Russian context assessed for all 46 values; key operational distinctions specified in the assignment were examined.
- **PASS:** all professional index rows have exactly **11 CSV fields**, correct canonical EN/RU terms, the exact approved professional glossary blob SHA, actual English and Russian source fragments and occurrence indexes. All **27 glossary statuses approved**, **27 contextual usage statuses pending_review**, zero issue IDs; dictionary and register remain unchanged.

## Professional occurrence traceability

Independently scanned all 46 complete English source values against the pinned professional glossary, accounting for case, plural forms, source-order disjoint occurrences, compound precedence and contextual meaning.

**27 professional occurrences, 19 property keys, 11 canonical terms:**

| Canonical professional term | Occurrences |
|---|---:|
| ROI | 3 |
| Pixel | 2 |
| Annotation | 2 |
| Tile | 2 |
| Magnification | 3 |
| Object | 5 |
| Region | 2 |
| Resolution | 2 |
| Downsample | 3 |
| TMA core | 1 |
| Measurement | 2 |
| **Total** | **27** |

- Each of two separate `annotation` occurrences in the same clipping description has its own `occurrence_index` (1 and 2) and distinct Russian fragment (`аннотации`, `аннотацию`).
- Two `magnification` occurrences in the brush scaling description have separate occurrence indexes and target inflections.
- Two `downsample` occurrences in the export description have separate indexes, including the second target phrase `коэффициент понижения разрешения`. `TMA core` is one compound occurrence; nested `TMA` or generic objects are not separately indexed.
- `ROI` is treated as the whole approved domain abbreviation, avoiding unrelated nested terms. `regions` describing wand-created image areas map to professional `Region`, in contrast to unrelated geographic locale terminology elsewhere in the project.
- Source/target fragments are literal contextual spans, not inferred from keys or glossary example-key hints.
- All new contextual usages require Owner approval; none were promoted.

## Findings, open questions and limitations

| ID | Severity | Blocking | Observation / disposition |
|---|---|---|---|
| T01 | Low | No | `Wand color type` uses explicit `цветовое пространство` to preserve the description's colorspace meaning; Reviewer should check GUI label consistency. |
| T02 | Low | No | TMA export's second `downsample` is explicitly translated as `коэффициент понижения разрешения` to preserve the numerical factor context. |
| T03 | Low | No | `ROI` plural is rendered `области интереса (ROI)` according to the professional glossary; source clipping parent/child hierarchy remains explicit. |
| R01 | Low | No | `java.util.Properties.load` and real QuPath GUI/runtime behavior **NOT RUN**; checks are static. |
| R02 | Owner gate | No | **27** contextual professional usages remain `pending_review`; glossary approval does not constitute Owner contextual approval or block acceptance. |

**Unresolved professional issues:** none newly created. Existing `QP-TI-001` belongs to B01 and was not changed. **Proposed glossary changes:** none.

## Scope and next handoff

The Owner expressly authorized exactly three new paths in one checked, non-force `main` commit based on parent `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`: B18.02 Russian resource, B18.02 professional occurrence index and this immutable English Translator report. No English source, prior accepted block, glossary, normative contract, issue register, old report, project state or governance file may be modified.

The Lead Orchestrator can coordinate independent QP-RV-018.02 review. Translator does **not** initiate independent review, approve usage statuses, accept B18.02 or start another iteration.
