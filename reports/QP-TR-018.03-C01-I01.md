# QP-TR-018.03-C01-I01 — Localization Translator completion report

**Status:** READY_FOR_REVIEW  
**Role:** Localization Translator  
**Task:** QP-TR-018.03  
**Context:** `qupath-ru-localization`  
**Block:** `B18.03_preferences_objects_viewer`  
**QuPath:** v0.7.1  
**Cycle / iteration:** C01-I01 (1/5)  
**Date:** 2026-12-13

## Pinned authority and provenance

- Authorized assignment `assignments/QP-TR-018.03-C01-I01.md` at publication parent `632b6127f27e3b38fcdc860c0f2fea02580cefde`, Git blob `e02a3201f7ce252b68bf45740637e127bf38e826`.
- English source `blocks/en/B18.03_preferences_objects_viewer.properties` at commit `2e0acc7a5386f00fe93068b420b42016caaf9d35`, blob `87adc6218b5635435dd5a6bbb5634e2583607ab8`. Original upstream baseline: QuPath v0.7.1, commit `e0df3f61c833a728e72a79d388251fcbb2c9a0be`, aggregate source blob `34cdde097af66e4f44b72d86c2442dde48e60708`.
- Approved interface dictionary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Approved professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- Normative `docs/terminology-traceability.md` and issue register `dictionaries/terminology-issues.csv` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `78704de31a0216365f7d9d448237b26d952bb889` and `eebf4b4069bca8e82c4386e69090a07d6ac99b3a`.
- Translator role `prompts/translator.md` and browser protocol `docs/browser-execution.md` at `554ea7a9d3eaea00336e1db0ff80137f5de3d8e1`. Project entry point, current project state, block registry and dictionary README loaded from publication parent.
- Common governance `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (AGENTS, Constitution, methodologies, context registry, software-localization profile).
- Previously Owner-accepted source-compatible UI names checked in B03/B05/B18.02 (e.g. `Tools.move = Переместить`, `Scalebar = Линейка`), without changing previous accepted resources. B18.02 27-row administrative verification is independently PASS/CLOSED according to the current project state.

## Authorized output blobs

| Output path | Git blob SHA |
|---|---|
| `blocks/ru/B18.03_preferences_objects_viewer.properties` | `2511715848105ff299c20a2b2d0d908a72d7bdaa` |
| `blocks/term-usage/B18.03_preferences_objects_viewer.csv` | `5ef052ed29be061f510e039ff6a6f091c9653ed6` |
| `reports/QP-TR-018.03-C01-I01.md` | Resolved in the enclosing commit tree |

The enclosing commit SHA is communicated in the Russian handoff; embedding a same-commit SHA here would make the report's content identity circular.

## Translation decisions

- **Object outlines:** annotations/TMA core object outlines use **display pixels**; detection-object outlines use **image pixels**. Both default thickness values remain `2`. Detection outlines can scale with zoom at high magnification; this behavior is identified as introduced in `v0.6.0`.
- **Object highlighting and colors:** selected objects can be recolored or indicated with slightly thicker outlines; the selected-color setting is conditional on the corresponding toggle. Source typo `highly` in the description is interpreted as intended `highlight`, not reproduced as an incorrect Russian behavior. Object default color depends on lack of assigned classification-based color; TMA core color and missing-core opacity are separate.
- **Clipboard:** maximum number of objects permitted in the system clipboard, potential copy failure or QuPath hang, and alternative GeoJSON export/import are preserved. No numeric maximum invented.
- **Viewer:** placeholder text appears only while the viewer is empty; background color applies beyond image bounds; selected objects are painted even when overlay opacity is `0`; channel colors and brightness/contrast may be retained when opening **similar images**, not every image.
- **Interpolation:** bilinear is an optional interpolation method; the default is nearest-neighbor. The professional canonical pairs `Bilinear` and `Nearest neighbor` are maintained.
- **Brightness/contrast:** automatic saturation specifies the percentages of bright and dark pixels separately, without inventing a fixed threshold or clipping value.
- **Navigation:** z-slider inversion changes vertical movement between z-slices, distinct from navigation and scrolling speeds. For speed percentages `100%` means normal; lower values mean slower. Navigation acceleration applies while pressing/releasing navigation keys. Missing TMA cores are skipped while navigating TMA grids, independently of their drawing opacity. Touch scrolling, pinch-zoom, rotation and inversion retain distinct options and hardware conditions.
- **Drawing and zoom:** freehand polygon/polyline drawing can finish an ROI by releasing the mouse button after click-drag; double-click remains the alternative. Double-click zoom with accepted Move tool label `«Переместить»` acts outside an object; `Alt` or `Ctrl/Cmd` makes it zoom out. Original typo key `Prefs.Viewer.iseScrollGestures` remains unchanged.
- **Scalebar and grid:** accepted UI term `линейка` used for scalebar; font size, weight, line thickness and coordinate-text font size are separate. Coordinates can be displayed in calibrated `µm`; horizontal and vertical grid spacing and `µm` unit toggles are distinct. Preserve `X`, `Y` and unit symbols.

## Technical self-validation

- **PASS:** exact **68 unique ordered source keys and 68 translated values**, with identical keys, ` = ` delimiters and intentionally misspelled `Prefs.Viewer.iseScrollGestures` key.
- **PASS:** exact **72 physical lines** in both source and target; identical structural blank lines at positions 19, 38, 55 and 72; unchanged terminal LF. No added physical continuations.
- **PASS:** exactly **2 literal escaped `\\n`** sequences in the corresponding properties. Numeric and technical literals `2`, `0`, `100%`, `v0.6.0`, `GeoJSON`, `QuPath`, `TMA`, `Alt`, `Ctrl/Cmd`, `µm`, `X`, `Y` preserved.
- **PASS:** all 68 English source values compared with the Russian localization for specified semantic distinctions. Approved interface terminology reused where applicable, including `Move → Переместить`, `Scalebar → Линейка`, `Polygon → Полигон`, `Polyline → Ломаная линия`.
- **PASS:** independently reconstructed all **43 eligible professional occurrences in 31 properties and 15 approved canonical terms** by scanning the entire approved glossary and source values, respecting longest-compound precedence (`Detection object`, `TMA core`, `TMA grid`).
- **PASS:** professional CSV uses exactly the normative 11-field header, 43 11-field records, exact approved glossary blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`, proper canonical EN/RU pairs, positive contiguous occurrence indexes per key and term, matching actual source and translated fragments, `glossary_status=approved`, `usage_status=pending_review`, empty issue IDs.
- **PASS:** all other prior source, dictionary, issue, previous report, governance and orchestration files remain untouched by the authorized diff.

## Professional occurrence coverage

| Approved canonical term | Occurrences |
|---|---:|
| Object | 14 |
| Annotation | 2 |
| Pixel | 4 |
| TMA core | 6 |
| Detection | 2 |
| Detection object | 2 |
| Magnification | 1 |
| Classification | 1 |
| Channel | 3 |
| Bilinear | 2 |
| Nearest neighbor | 1 |
| Z-slice | 1 |
| TMA grid | 1 |
| Slide | 2 |
| ROI | 1 |
| **Total** | **43** |

Compound precedence: `Detection object` is never split into nested `Detection`/`Object` records; the `TMA core` and `TMA grid` compounds are indexed independently of nested elements. The generic `object` immediately following `TMA core` in `TMA core object outlines` and `TMA core objects` denotes a distinct source word and is indexed separately as `Object`. Source mentions of `slide` in gesture-navigation descriptions are interpreted in the image/slide context, and `Pixel` denotes image/display pixels according to the exact source value.

All contextual usage records remain `pending_review`; no automatic Owner approval or dictionary modification occurred.

## Findings, residual risks and handoff

| ID | Severity | Blocking | Observation / disposition |
|---|---|---|---|
| T01 | Low contextual | No | The source `highly` in `Prefs.Objects.selectedColor.description` appears to intend `highlight`; translated as `выделения`. Independent Reviewer should confirm the contextual inference. |
| T02 | Low contextual | No | `TMA core objects` and associated `Object` spans are independently indexed in the CSV; approved glossary compound precedence is otherwise preserved. Reviewer should verify segmentation. |
| T03 | Low contextual | No | `slide` in the two gesture-navigation descriptions is rendered `предметному стеклу`; glossary mapping used, pending independent semantic assessment. |
| R01 | Low | No | `java.util.Properties.load` and QuPath GUI were **NOT RUN**; checks are static only. |
| R02 | Owner gate | No | All **43** new professional contextual usages require Owner approval; `usage_status=pending_review` in every row, and B18.03 is not accepted. |

**Proposed glossary additions:** none. **New unresolved expert terminology issues:** none. The pre-existing `QP-TI-001` remains deferred and unrelated.

## Publication boundary

Exactly three authorized new paths in one checked non-force `main` commit with sole parent `632b6127f27e3b38fcdc860c0f2fea02580cefde`: B18.03 Russian resource, per-block professional index and this immutable English Translator report. No English source, dictionary, issue register, old report, accepted block, project state, governance or assignment file may change.

**Next:** Lead Orchestrator can coordinate an independent QP-RV-018.03 full review. Translator does **not** initiate Reviewer, approve terminology usages, accept B18.03, dispatch B18.04 or modify orchestration state.
