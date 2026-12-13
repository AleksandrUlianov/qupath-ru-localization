# QP-RV-018.03-C01-I01 — Independent full localization review

**Overall verdict:** **PASS**  
**Recommendation:** **ACCEPT for Owner consideration only** (not final block acceptance)  
**Independent blocking findings:** **0**  
**Review task:** QP-RV-018.03; **Translation task:** QP-TR-018.03  
**Context:** `qupath-ru-localization`; **Block:** `B18.03_preferences_objects_viewer`; **QuPath:** v0.7.1  
**Cycle / iteration:** C01-I01 (1/5); **date:** 2026-12-13  
**Review assignment:** `reviews/QP-RV-018.03-C01-I01-assignment.md` at project revision `c35fb080d5a36157fdd83057a93ef66411a7c222`; blob `69d2a2e11ed1462868b5f79f46c08890d307d68d`.  
**Translator candidate:** `eb2f402d0eb7ba0cb32433ee56e04b7a0c27a6ab`; direct sole parent `632b6127f27e3b38fcdc860c0f2fea02580cefde`.

## 1. Independent review authority, exact pinned evidence and commit boundary

The Reviewer independently loaded common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (AGENTS, Constitution, agent governance, context management, orchestration, context registry, software-localization profile), and project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md`, `blocks/README.md`, `dictionaries/README.md`. Approved UI and professional dictionaries remain individually authoritative; Reviewer does not accept blocks or approve contextual terminology.

| Pinned evidence | Commit/ref | Git blob SHA |
|---|---|---|
| Translator assignment `assignments/QP-TR-018.03-C01-I01.md` | `632b6127f27e3b38fcdc860c0f2fea02580cefde` | `e02a3201f7ce252b68bf45740637e127bf38e826` |
| English `blocks/en/B18.03_preferences_objects_viewer.properties` | `2e0acc7a5386f00fe93068b420b42016caaf9d35` | `87adc6218b5635435dd5a6bbb5634e2583607ab8` |
| RU `blocks/ru/B18.03_preferences_objects_viewer.properties` | Candidate | `2511715848105ff299c20a2b2d0d908a72d7bdaa` |
| Professional `blocks/term-usage/B18.03_preferences_objects_viewer.csv` | Candidate | `5ef052ed29be061f510e039ff6a6f091c9653ed6` |
| Translator `reports/QP-TR-018.03-C01-I01.md` | Candidate | `ad2350831d46929267469a0ebcbbd8fa9056f58f` |
| Approved UI glossary `dictionaries/qupath_glossary_interface.csv` | `817c4623f5e0bc02ea03752579785180a3547d63` | `f683f5d686c1993eada4b7649e3d9d9436193f44` |
| Approved professional glossary `dictionaries/qupath_glossary_professional.csv` | `f1c41ca41326036df1f434f64a1ae374b562b00e` | `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4` |
| Normative contract `docs/terminology-traceability.md` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `78704de31a0216365f7d9d448237b26d952bb889` |
| Issue register `dictionaries/terminology-issues.csv` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `eebf4b4069bca8e82c4386e69090a07d6ac99b3a` |

**Commit integrity — PASS:** GitHub commit record and independent parent comparison show the pinned Translator candidate has exactly one parent, `632b6127f27e3b38fcdc860c0f2fea02580cefde`, and exactly **three additions**: the RU resource, professional CSV and immutable English Translator report with the required blob identities. EN source, dictionaries, accepted B03/B05/B10/B18.02 blocks, old reports, normative contract, issue register and governance were not changed. The single later project-state/handoff/Reviewer-assignment commit between candidate and `c35fb080d5a36157fdd83057a93ef66411a7c222` changes none of the B18.03 evidence. Direct candidate vs current-main blob checks: **7/7 protected evidence artifacts byte-identical**.

## 2. Technical integrity — PASS 68/68

- Independently parsed **68 unique EN property keys** and **68 unique RU keys**: exact identical ordered key sequence, every original ` = ` separator retained; no additional, omitted or duplicated keys.
- Exactly **72 physical lines** in both resource files, unchanged comment/blank structural positions (blank positions 19, 38, 55, 72), identical trailing LF, no physical continuations.
- Exactly **two literal escaped `\\n`** sequences in the corresponding clipboard description property in both source and RU. No unrecognized Java-property escapes found in raw static check; no new placeholders.
- Source misspelling `Prefs.Viewer.iseScrollGestures` and matching `.description` preserved verbatim as property keys. Source typo `highly` in a **value** is interpreted semantically, never modified.
- Exact protected literal counts EN=RU: `µm` 3, `X` 3, `Y` 3, `GeoJSON` 1, `QuPath` 2, `TMA` 8, `Alt` 1, `Ctrl/Cmd` 1, `v0.6.0` 1, `100%` 2. Percent signs used to introduce textual percentages are present in EN but legitimately translated to `процент` in RU, while the actual control percent suffixes and normal speed values are intact.
- Two default stroke widths **2** preserved, zero overlay opacity **0**, normal scroll/navigation speeds **100%**, image/display pixel unit distinction and double-click zoom modifiers unchanged.
- `java.util.Properties.load` execution and QuPath GUI were **NOT RUN**; checks are static and not a claim about runtime behavior.

## 3. Complete independent EN/RU linguistic and operational review — PASS 68/68

Every original English value and corresponding Russian value was independently read and assessed. No meaning, modality, hierarchy, unit, button/gesture, or UI-reference errors requiring correction were found.

| # | Exact property key | Result | Independent rationale |
|---:|---|---|---|
| 1 | `Prefs.Objects.clipboard` | PASS | Clipboard capacity: maximum number of objects preserved. |
| 2 | `Prefs.Objects.clipboard.description` | PASS | Clipboard limit, failure/hang warning and GeoJSON export/import alternative preserved. |
| 3 | `Prefs.Objects.annotationLineThickness` | PASS | Annotation-outline thickness label clear. |
| 4 | `Prefs.Objects.annotationLineThickness.description` | PASS | Outline thickness for annotations and TMA core objects in display pixels, default 2. |
| 5 | `Prefs.Objects.detectionLineThickness` | PASS | Detection-outline label uses accepted contextual name. |
| 6 | `Prefs.Objects.detectionLineThickness.description` | PASS | Detection-object outline in image pixels, default 2. |
| 7 | `Prefs.Objects.newDetectionRendering` | PASS | Zoom-dependent detection outline label faithful. |
| 8 | `Prefs.Objects.newDetectionRendering.description` | PASS | Detection-object outline scales with zoom at high magnification; v0.6.0 preserved. |
| 9 | `Prefs.Objects.useSelectedColor` | PASS | Selected-color option describes recoloring. |
| 10 | `Prefs.Objects.useSelectedColor.description` | PASS | Otherwise slightly thicker outline; no overlay-opacity conflation. |
| 11 | `Prefs.Objects.selectedColor` | PASS | Chosen object color label faithful. |
| 12 | `Prefs.Objects.selectedColor.description` | PASS | T01 source typo 'highly' contextually interpreted as highlight, with matching selected-color option cross-reference. |
| 13 | `Prefs.Objects.defaultColor` | PASS | Default object color label faithful. |
| 14 | `Prefs.Objects.defaultColor.description` | PASS | Only objects lacking classification-based color receive default, no unconditional override. |
| 15 | `Prefs.Objects.tmaCoreColor` | PASS | TMA core color label faithful. |
| 16 | `Prefs.Objects.tmaCoreColor.description` | PASS | Default color for TMA-core objects; object is a distinct source lexeme. |
| 17 | `Prefs.Objects.tmaCoreMissingOpacity` | PASS | Missing TMA opacity option distinguished from navigation skip. |
| 18 | `Prefs.Objects.tmaCoreMissingOpacity.description` | PASS | Opacity controls rendering of missing TMA core objects. |
| 19 | `Prefs.Viewer.placeholderText` | PASS | Viewer-empty placeholder option faithful. |
| 20 | `Prefs.Viewer.placeholderText.description` | PASS | Placeholder displayed only while viewer empty. |
| 21 | `Prefs.Viewer.backgroundColor` | PASS | Viewer background color option faithful. |
| 22 | `Prefs.Viewer.backgroundColor.description` | PASS | Background beyond actual image bounds preserved. |
| 23 | `Prefs.Viewer.alwaysPaintSelected` | PASS | Always paint selected objects option. |
| 24 | `Prefs.Viewer.alwaysPaintSelected.description` | PASS | Selected objects rendered even overlay opacity 0. |
| 25 | `Prefs.Viewer.keepDisplaySettings` | PASS | Channel setting persistence option. |
| 26 | `Prefs.Viewer.keepDisplaySettings.description` | PASS | Only similar images; channel color and brightness/contrast retained. |
| 27 | `Prefs.Viewer.interpolateBilinear` | PASS | Bilinear interpolation option. |
| 28 | `Prefs.Viewer.interpolateBilinear.description` | PASS | Default nearest-neighbor method explicitly preserved. |
| 29 | `Prefs.Viewer.autoSaturationPercent` | PASS | Auto brightness/contrast saturation percent label. |
| 30 | `Prefs.Viewer.autoSaturationPercent.description` | PASS | Percentages of bright and dark pixels saturated; no threshold invented. |
| 31 | `Prefs.Viewer.invertZSlider` | PASS | Inverted Z slider label. |
| 32 | `Prefs.Viewer.invertZSlider.description` | PASS | Vertical z-slice slider direction, contextual default orientation preserved. |
| 33 | `Prefs.Viewer.scrollSpeed` | PASS | Scrolling speed independent setting. |
| 34 | `Prefs.Viewer.scrollSpeed.description` | PASS | 100% normal, lower values slower scroll. |
| 35 | `Prefs.Viewer.navigationSpeed` | PASS | Navigation speed independent setting. |
| 36 | `Prefs.Viewer.navigationSpeed.description` | PASS | 100% normal, lower values slower navigation. |
| 37 | `Prefs.Viewer.navigationAcceleration` | PASS | Navigation acceleration setting. |
| 38 | `Prefs.Viewer.navigationAcceleration.description` | PASS | Acceleration/deceleration while holding/releasing navigation key. |
| 39 | `Prefs.Viewer.skipMissingCores` | PASS | Missing TMA cores navigation option. |
| 40 | `Prefs.Viewer.skipMissingCores.description` | PASS | Arrow-key navigation skips absent cores in TMA grid. |
| 41 | `Prefs.Viewer.iseScrollGestures` | PASS | Deliberate misspelled iseScrollGestures property retained. |
| 42 | `Prefs.Viewer.iseScrollGestures.description` | PASS | T03: slide translated as microscope slide in touch-navigation context; source meaning preserved. |
| 43 | `Prefs.Viewer.invertScrolling` | PASS | Invert scrolling option. |
| 44 | `Prefs.Viewer.invertScrolling.description` | PASS | System settings may be counteracted, not guaranteed. |
| 45 | `Prefs.Viewer.useZoomGestures` | PASS | Pinch zoom gesture option. |
| 46 | `Prefs.Viewer.useZoomGestures.description` | PASS | Touchscreen/touchpad pinch zoom retained. |
| 47 | `Prefs.Viewer.useRotateGestures` | PASS | Rotation gesture option. |
| 48 | `Prefs.Viewer.useRotateGestures.description` | PASS | T03: slide denotes viewed specimen slide/image, translation appropriate. |
| 49 | `Prefs.Viewer.enableFreehand` | PASS | Freehand polygon/polyline option and established UI names. |
| 50 | `Prefs.Viewer.enableFreehand.description` | PASS | Click-drag release ends ROI alternatively to double-click; optional mode. |
| 51 | `Prefs.Viewer.doubleClickToZoom` | PASS | Double-click zoom option. |
| 52 | `Prefs.Viewer.doubleClickToZoom.description` | PASS | Move tool, double-click outside object and Alt or Ctrl/Cmd zoom-out preserved. |
| 53 | `Prefs.Viewer.scalebarFontSize` | PASS | Scalebar font-size option uses approved UI label Линейка. |
| 54 | `Prefs.Viewer.scalebarFontSize.description` | PASS | Scalebar font size independent. |
| 55 | `Prefs.Viewer.scalebarFontWeight` | PASS | Scalebar font weight independent. |
| 56 | `Prefs.Viewer.scalebarFontWeight.description` | PASS | Weight rendered as начертание, natural for text. |
| 57 | `Prefs.Viewer.scalebarLineWidth` | PASS | Scalebar line thickness independent. |
| 58 | `Prefs.Viewer.scalebarLineWidth.description` | PASS | Scalebar line width not conflated with text. |
| 59 | `Prefs.Viewer.locationFontSize` | PASS | Location text font size separate. |
| 60 | `Prefs.Viewer.locationFontSize.description` | PASS | Coordinates text font size preserved. |
| 61 | `Prefs.Viewer.calibratedLocationString` | PASS | Calibrated coordinates option. |
| 62 | `Prefs.Viewer.calibratedLocationString.description` | PASS | Pixel positions displayed in µm if possible. |
| 63 | `Prefs.Viewer.gridSpacingX` | PASS | Horizontal grid spacing label X. |
| 64 | `Prefs.Viewer.gridSpacingX.description` | PASS | Horizontal grid spacing preserved. |
| 65 | `Prefs.Viewer.gridSpacingY` | PASS | Vertical grid spacing label Y. |
| 66 | `Prefs.Viewer.gridSpacingY.description` | PASS | Vertical grid spacing preserved. |
| 67 | `Prefs.Viewer.gridScaleMicrons` | PASS | Grid spacing µm units. |
| 68 | `Prefs.Viewer.gridScaleMicrons.description` | PASS | µm toggle only when available. |

**Approved UI consistency — PASS:** Compared named controls and tool references against the approved UI glossary and previously Owner-accepted resources: `Move → Переместить` equals `Tools.move = Переместить` in B03 and corrected B18.02; `Scalebar → Линейка` equals `ViewerActions.scalebar = Показать линейку` in B05; `Polygon → Полигон`, `Polyline → Ломаная линия` match B03. The active source's `Nearest neighbor` is correctly described as `ближайшему соседу` in the interpolation description; `Bilinear` as `билинейную`. Generic prose need not be a verbatim standalone UI label where no quoted control is referenced.

## 4. Normative professional traceability — independent reconstruction PASS 43/43

**Independent source-first reconstruction was performed before inspecting the candidate CSV.** The Reviewer parsed all 68 complete EN source values and scanned the **entire pinned approved 98-entry professional glossary**, including exact matches and contextual plural/hyphenated variants, applying maximal compound matching, disjoint source spans and source-order per-key/per-term indexing. The resulting independent source occurrence set has **43 eligible occurrences, 31 distinct keys and 15 approved canonical terms**:

| Canonical professional term | Independent count |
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

**Compound precedence:** Both `detection object` and plural `detection objects` form **Detection object**, excluding nested **Detection** and **Object**. Every independent generic `object(s)` word immediately **after** a full `TMA core(s)` compound remains an eligible distinct **Object** source occurrence (`TMA core object outlines`, `TMA core objects` in color/missing-opacity descriptions). Six **TMA core** occurrences remain compounds, and `TMA grid` is one compound. Neither source property keys nor glossary example-key hints were treated as occurrences. `nearest-neighbor` and plural `z-slices` are contextual exact glossary variants.

Only after recording the 43 independent English occurrences did the Reviewer inspect the submitted CSV Git blob `5ef052ed29be061f510e039ff6a6f091c9653ed6`. **PASS:**
- Exact normative **11-column header**, exactly **43 11-field records**, unique four-part occurrence IDs, **31 keys / 15 terms**; all 43 canonical English/Russian pairs match approved entries from the pinned 98-entry glossary.
- All indexed English source fragments exist at disjoint positions within the correct complete property values; multiple identical `objects` fragments in the clipboard description retain indexes **1, 2**; per-key/per-term positive contiguous ordinal indexes and compound priority verified.
- Every recorded Russian translated fragment appears in its correct translated property; no missing, duplicated, spurious or overlapping records detected.
- All 43 records carry the *professional glossary Git blob* `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`, `glossary_status=approved`, `usage_status=pending_review`, empty issue ID; **0** status promotions.
- The 15-term list and 43-record count were corroborated, **not assumed from the Translator report**. No new glossary entry/expert issue required.

**T01 — source typo:** `Prefs.Objects.selectedColor.description` contains source `to highly the selected object`; the preceding `Highlight selected objects` and setting `Use selected color` establish that `highlight` is intended. Translating as `для выделения выбранного объекта` is faithful and does not change the pinned English source. **PASS, Low observation, nonblocking**.

**T02 — compound segmentation:** `TMA core objects` correctly indexes `TMA core` and **separately** `Object` (a distinct following word); unlike `detection objects`, where the *whole phrase* matches the already approved longer `Detection object` term. **PASS, Low observation, nonblocking**.

**T03 — slide in gesture navigation:** Both `navigate the slide` phrases refer to the displayed histological glass slide/scan rather than a presentation slide; `навигации по предметному стеклу` agrees with approved `Slide → Предметное стекло` and QuPath's context. No claim of physically moving the slide is made. **PASS, Low observation, nonblocking**.

## 5. Findings, residual risks, verdict and publication

| Finding / observation | Severity | Blocking | Exact key(s) | Disposition |
|---|---|---|---|---|
| New linguistic, structural, UI or professional defects | — | No | — | **0** |
| T01 — `highly` interpreted as highlight | Low contextual | No | `Prefs.Objects.selectedColor.description` | **PASS**, correct source-typo handling; do not modify pinned EN. |
| T02 — TMA core vs Object segmentation | Low contextual | No | `Prefs.Objects.annotationLineThickness.description`, `Prefs.Objects.tmaCoreColor.description`, `Prefs.Objects.tmaCoreMissingOpacity.description` | **PASS**, independent disjoint occurrences. |
| T03 — `slide` navigation context | Low contextual | No | `Prefs.Viewer.iseScrollGestures.description`, `Prefs.Viewer.useRotateGestures.description` | **PASS**, correct domain interpretation. |

**Residual risks: 2:**
- **R01 (Low):** `java.util.Properties.load` and live QuPath GUI/runtime behavior (rendering, overlays, touch gestures, mouse input, viewport, calibration and UI layout) **NOT RUN**. Static syntax plus semantic accuracy cannot prove dynamic behavior or visual fit.
- **R02 (Owner acceptance gate):** all **43 professional contextual usages** remain `pending_review`; Owner must approve/defer the individual usages and separately decide B18.03 acceptance. Glossary row approval and the independent review PASS do not constitute contextual usage approval.

**Final independent verdict: PASS / ACCEPT recommendation (Owner gate only).** Technical **68/68 PASS**; full independent EN/RU value review **68/68 PASS**; professional traceability **43/43 PASS** (31 keys, 15 terms); **0 blocking findings**, 3 nonblocking observations, 2 residual risks. Publication scope is precisely this immutable English Reviewer report `reviews/QP-RV-018.03-C01-I01.md` in one checked non-force `main` commit. Do not edit resources, term-usage CSV, dictionaries, issue register, old reports, project state or governance; do not approve usage statuses, accept B18.03, initiate another iteration or dispatch B18.04.
