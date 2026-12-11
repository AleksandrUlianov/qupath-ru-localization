# QP-RV-018.01-C01-I01 — Independent full localization review

**Verdict:** **FAIL**  
**Recommendation:** **REVISE**  
**Review task:** QP-RV-018.01; **Translation task:** QP-TR-018.01  
**Context:** `qupath-ru-localization`; **Block:** `B18.01_preferences_general`; **QuPath:** v0.7.1  
**Cycle / iteration:** **C01-I01 (1/5)**; review date: 2026-12-12  
**Assignment:** `reviews/QP-RV-018.01-C01-I01-assignment.md` at `487fda743cf4ad4e78ec0365423bae680fd379a7`, Git blob `c818f1a3d2ad649d3204f5484fc5b6d2a8849c4e`.  
**Reviewed Translator candidate:** `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3`; sole parent `774e664116e52e532d613f3edee315529193405a`.

## 1. Independent review authorization and pinned evidence

Loaded project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `prompts/translator.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md`, `blocks/README.md`, and `dictionaries/README.md`. Common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (AGENTS, Constitution, methodology, registry, localization profile) governs reviewer independence. All substantive comparisons use the task-pinned Git blobs, not changing main.

| Evidence | Pinned commit | Verified Git blob |
|---|---|---|
| Translator assignment `assignments/QP-TR-018.01-C01-I01.md` | `774e664116e52e532d613f3edee315529193405a` | `bb6c9e79ed1d7105c52245b3581f513398eeb64e` |
| English `blocks/en/B18.01_preferences_general.properties` | `7dfd3bb70b72adf0f8beaa460926e61f2b1108db` | `6409f980b0435507f1d43c18ca999430712e4483` |
| Russian `blocks/ru/B18.01_preferences_general.properties` | candidate | `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf` |
| Professional `blocks/term-usage/B18.01_preferences_general.csv` | candidate | `57e8cda3d4eb314e046599e14349d96d82986291` |
| Translator report `reports/QP-TR-018.01-C01-I01.md` | candidate | `b42163003ff48673b3fb9f71ba9e2476b997ec1e` |
| UI glossary `dictionaries/qupath_glossary_interface.csv` | `817c4623f5e0bc02ea03752579785180a3547d63` | `f683f5d686c1993eada4b7649e3d9d9436193f44` |
| Professional glossary `dictionaries/qupath_glossary_professional.csv` | `f1c41ca41326036df1f434f64a1ae374b562b00e` | `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4` |
| Normative contract `docs/terminology-traceability.md` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `78704de31a0216365f7d9d448237b26d952bb889` |
| Issue register `dictionaries/terminology-issues.csv` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `eebf4b4069bca8e82c4386e69090a07d6ac99b3a` |

Verified candidate commit `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3` has the exact expected sole parent and **only three authorized new paths**: B18.01 Russian resource, B18.01 professional CSV and immutable Translator report. Verified source, both glossaries, traceability contract and issue register at the candidate commit resolve to the unchanged pinned blobs. No modification of prior accepted blocks, prior reports or project governance occurs in the Translator candidate commit.

## 2. Technical resource integrity — PASS (static)

Independently parsed source/target physical text, including continuation lines, and compared the complete key sequences and layout:

- Exactly **56 unique, ordered EN keys and 56 matching RU keys**; no missing/extra/duplicate keys. Every property uses ` = ` separator and preserves its property key.
- Exactly **62 physical text lines** in both files; `# Preferences` comment retained; blank lines at physical positions **14, 23 and 62**, and terminal LF (an additional terminal empty split entry). Original blank-line grouping, indentation and separators are preserved.
- Exactly **two physical trailing continuation backslashes**, on lines **39 and 40**, in `Prefs.General.maxMemory.description`; two-space indentation on continuation lines and their logical joining preserved.
- Exactly **11 literal escaped `\\n`** sequences in the corresponding properties in both languages; no new escape/placeholder markup or accidental continuation operators; **zero formatting placeholders**.
- Protected tokens checked by exact occurrence counts: `Groovy 1`, `Java 1`, `QuPath 10`, `Bio-Formats 1`, `INFO 1`, `DEBUG 1`, `TRACE 1`, `ALL 1`, `H&E 1`, `H-DAB 1` — **all equal EN/RU**.
- Java memory maximum: **10–90% permitted**, **50% recommended default**, based on **available memory**. Tile cache: strictly **>10%** and **<90%**, suggested **25%**, relative to **maximum memory**; restart required for changes. These conditions and denominators are preserved.
- Parallelization: UI label specifies **threads**; description sets **processor count** with **> 0** and **<= available processors**, with fallback to available processors outside this range; no loss of strict/non-strict inequalities. Warnings about out-of-memory and log verbosity retained.
- Source/target UI labels `Help → Справка`, `None → Не задано`, `Viewer → Окно просмотра`, `Objects → Объекты`, `Experimental → Экспериментальный`, `Deprecated → Устаревший` and approved term categories cross-checked against the pinned UI glossary.

**Execution limitation:** `java.util.Properties.load` and actual QuPath GUI were **NOT RUN**; all assertions are static.

## 3. Complete independent translation assessment — 55 PASS / 1 FAIL

The following lists **all 56 exact keys** in original order. Each EN/RU complete value was separately compared at the pinned blobs, including numerical conditions, modality, hierarchy and type-selection meaning. Keyed source/target resource values are available in the pinned files above; the table records the independent assessment of each pair.

| # | Exact property key | Result | Independent assessment |
|---:|---|---|---|
| 1 | `Prefs.Appearance` | `PASS` | Appearance preferences category. |
| 2 | `Prefs.General` | `PASS` | General preferences category. |
| 3 | `Prefs.Undo` | `PASS` | Undo/Redo preference category; operations kept distinct. |
| 4 | `Prefs.Drawing` | `PASS` | Drawing tools category. |
| 5 | `Prefs.InputOutput` | `PASS` | Input/Output category. |
| 6 | `Prefs.Locale` | `PASS` | Locale language and geographical region; no image-region term. |
| 7 | `Prefs.Measurements` | `PASS` | Measurement tables category. |
| 8 | `Prefs.Scripting` | `PASS` | Scripting category. |
| 9 | `Prefs.Extensions` | `PASS` | Extensions category. |
| 10 | `Prefs.Objects` | `PASS` | Objects category. |
| 11 | `Prefs.Viewer` | `PASS` | Viewer category. |
| 12 | `Prefs.BioFormats` | `PASS` | Protected Bio-Formats identifier preserved. |
| 13 | `Prefs.Appearance.theme` | `PASS` | Theme label; natural Russian specificity. |
| 14 | `Prefs.Appearance.theme.description` | `PASS` | QuPath UI theme description. |
| 15 | `Prefs.Appearance.badges` | `PASS` | Toolbar badge toggle; labels match UI. |
| 16 | `Prefs.Appearance.badges.description` | `PASS` | Badges on toolbar buttons; examples of warnings/errors. |
| 17 | `Prefs.Appearance.font` | `PASS` | Font preference label. |
| 18 | `Prefs.Appearance.font.description` | `PASS` | Main UI font, not document font. |
| 19 | `Prefs.Appearance.systemMenubar` | `PASS` | System menubar toggle. |
| 20 | `Prefs.Appearance.systemMenubar.description` | `PASS` | System vs application menubars; default true. |
| 21 | `Prefs.General.showStartupMessage` | `PASS` | Welcome-message toggle. |
| 22 | `Prefs.General.showStartupMessage.description` | `PASS` | Every startup; docs, forum, source code and Help menu reference; escaped newline. |
| 23 | `Prefs.General.showLicenseMessage` | `PASS` | License-message toggle. |
| 24 | `Prefs.General.showLicenseMessage.description` | `PASS` | License and terms of use on startup. |
| 25 | `Prefs.General.startupScriptPath` | `PASS` | Startup script path label. |
| 26 | `Prefs.General.startupScriptPath.description` | `PASS` | Optional Groovy file run immediately after launch. |
| 27 | `Prefs.General.checkForUpdates` | `PASS` | Automatic update-check toggle. |
| 28 | `Prefs.General.checkForUpdates.description` | `PASS` | Checks on startup and notifies when a new release is available. |
| 29 | `Prefs.General.showImageNameInTitle` | `PASS` | Image-name display toggle. |
| 30 | `Prefs.General.showImageNameInTitle.description` | `PASS` | Current image in main window title; hiding for privacy. |
| 31 | `Prefs.General.maskImageNames` | `PASS` | Mask image-name toggle. |
| 32 | `Prefs.General.maskImageNames.description` | `PASS` | Image-name masking in projects to reduce bias. |
| 33 | `Prefs.General.skipProjectUriChecks` | `PASS` | Skip project file checks toggle. |
| 34 | `Prefs.General.skipProjectUriChecks.description` | `PASS` | Checks file existence; network latency conditional. |
| 35 | `Prefs.General.maxMemory` | `PASS` | Java maximum memory percentage label. |
| 36 | `Prefs.General.maxMemory.description` | `PASS` | Available-memory denominator; 10–90%, default 50%; pixel-classification may exceed max; physical continuations preserved. |
| 37 | `Prefs.General.tileCache` | `PASS` | Tile cache percentage label. |
| 38 | `Prefs.General.tileCache.description` | `PASS` | Maximum-memory denominator; strict >10%, <90%; suggested 25%, multichannel performance/OOM and restart. |
| 39 | `Prefs.General.logFiles` | `PASS` | Create log files toggle. |
| 40 | `Prefs.General.logFiles.description` | `PASS` | QuPath user-directory context, diagnostic and reporting uses; slightly awkward source wording retained without proven defect. |
| 41 | `Prefs.General.showExperimental` | `PASS` | Experimental commands toggle. |
| 42 | `Prefs.General.showExperimental.description` | `PASS` | Experimental commands may be buggy/incomplete, occasionally useful; caution softened slightly but still present. |
| 43 | `Prefs.General.showTMA` | `PASS` | TMA command toggle. |
| 44 | `Prefs.General.showTMA.description` | `PASS` | Tissue Microarrays reference and TMA identifier. |
| 45 | `Prefs.General.showDeprecated` | `PASS` | Deprecated command toggle. |
| 46 | `Prefs.General.showDeprecated.description` | `PASS` | Legacy commands not intended for continued use. |
| 47 | `Prefs.General.hierarchyDisplay` | `PASS` | Detection display within hierarchy label; refers to detected objects. |
| 48 | `Prefs.General.hierarchyDisplay.description` | `PASS` | Hierarchy-tree detections and performance-optimal None = Не задано. |
| 49 | `Prefs.General.logLevel` | `PASS` | Logging level label. |
| 50 | `Prefs.General.logLevel.description` | `PASS` | INFO/DEBUG recommended; TRACE/ALL more frequent and performance risk. |
| 51 | `Prefs.General.numThreads` | `PASS` | Parallel threads label. |
| 52 | `Prefs.General.numThreads.description` | `PASS` | Processor-count limit (>0 and <= available), out-of-range fallback, memory-risk mitigation; no changed bound. |
| 53 | `Prefs.General.imageType` | `PASS` | Image type label. |
| 54 | `Prefs.General.imageType.description` | `FAIL (F01)` | F01: adds effect on command availability, absent from 'influences some available commands'; H&E/H-DAB/fluorescence, prompt/leave unset, stain separation and cell detection otherwise correct. |
| 55 | `Prefs.General.commandBar` | `PASS` | Command bar display mode label. |
| 56 | `Prefs.General.commandBar.description` | `PASS` | Command-finder text field at top of viewer. |

### QP-RV-018.01-F01 — Medium BLOCKING — unsupported command-availability assertion

**Exact affected property:** `Prefs.General.imageType.description`.

**English source sentence:** `The image type influences some available commands, e.g. how stains are separated for display or cell detections.`

**Candidate Russian sentence:** `Тип изображения влияет на доступность и работу некоторых команд, например на разделение красителей при отображении или обнаружение клеток.`

The English states that the selected image type influences **some commands that are available**, giving examples of behavior (stain separation for display; cell detection). It does **not** explicitly say that image type controls **whether commands are available**. The Russian phrase `влияет на доступность и работу` adds a new independent functional claim about command availability. This cannot be derived from the exact pinned source without verifying implementation; it is inappropriate to infer a new UI-enablement dependency during translation.

**Proposed minimal correction:** replace `влияет на доступность и работу некоторых команд` with `влияет на работу некоторых доступных команд`; retain the remaining source-faithful clause, the two literal `\\n` escapes in that property, protected `H&E`/`H-DAB`, fluorescence, and first-open auto-estimate/prompt/unset alternatives byte-identically.

**Severity:** **Medium** (functional semantic assertion), **Blocking:** **YES**, **Status:** **OPEN**, **Recommendation:** **REVISE** in the next separately authorized bounded iteration, followed by independent re-review. No proof of the alleged availability behavior was available from the assigned pinned evidence. The difference is not a simple synonym or style preference.

Other context-sensitive decisions are acceptable: `Detection` in the hierarchy describes detected objects, not a workflow action; `Prefs.Locale` geographic region does not invoke an image-region glossary term; `Pixel classification`/`Cell detection` preserve compound meanings. The weaker modality of `могут содержать` versus `likely to be especially buggy` in experimental-command warnings is a minor nonblocking stylistic variation; it does not remove the warning or require a second change.

## 4. Independent professional terminology reconstruction — PASS (13/13)

**Reconstruction preceded inspection of the Translator's CSV.** Independently examined all 56 complete English logical values against all **98** canonical terms in the pinned professional glossary, accounting for inflection/case, longest compound precedence, actual disjoint spans and B18.01 context. Reconstructed **13 eligible professional occurrences** across **9 property keys** and **11 distinct canonical terms**:

| Exact property key | Canonical term | Actual English fragment | Actual Russian fragment | Occurrence index |
|---|---|---|---|---:|
| `Prefs.Measurements` | `Measurement` | `Measurement` | `измерений` | 1 |
| `Prefs.Objects` | `Object` | `Objects` | `Объекты` | 1 |
| `Prefs.General.maxMemory.description` | `Pixel classification` | `pixel classification` | `классификация пикселей` | 1 |
| `Prefs.General.tileCache` | `Tile` | `tile` | `тайлов` | 1 |
| `Prefs.General.tileCache.description` | `Tile` | `tiles` | `тайлов` | 1 |
| `Prefs.General.showTMA.description` | `Tissue microarray` | `Tissue Microarrays` | `тканевыми микроматрицами` | 1 |
| `Prefs.General.hierarchyDisplay` | `Detection` | `detection` | `обнаруженных объектов` | 1 |
| `Prefs.General.hierarchyDisplay.description` | `Detection` | `detections` | `обнаруженных объектов` | 1 |
| `Prefs.General.imageType.description` | `H&E` | `H&E` | `H&E` | 1 |
| `Prefs.General.imageType.description` | `H-DAB` | `H-DAB` | `H-DAB` | 1 |
| `Prefs.General.imageType.description` | `Fluorescence` | `fluorescence` | `флуоресценция` | 1 |
| `Prefs.General.imageType.description` | `Stain` | `stains` | `красителей` | 1 |
| `Prefs.General.imageType.description` | `Cell detection` | `cell detections` | `обнаружение клеток` | 1 |

**Counts:** Measurement 1, Object 1, Pixel classification 1, Tile 2, Tissue microarray 1, Detection 2, H&E 1, H-DAB 1, Fluorescence 1, Stain 1, Cell detection 1 = **13**.

**Eligibility / compound precedence:**
- `Prefs.Locale = Language & region` uses geographic/locale **region**, not glossary `Region` meaning an image region; correctly excluded.
- `pixel classification` is one **Pixel classification** occurrence, not separate nested `Pixel` and `Classification`.
- `cell detections` is one **Cell detection** occurrence, not nested `Cell` plus `Detection`; `H-DAB` excludes a nested independent `DAB`.
- The two independent **Tile** occurrences are in `Prefs.General.tileCache` and its description; the two **Detection** occurrences are in `Prefs.General.hierarchyDisplay` and its description.
- Source hierarchy `detection(s)` refers to detection objects. Indexing the approved canonical glossary `Detection → Обнаружение объектов` with the actual contextual inflection `обнаруженных объектов` is valid; the CSV contract explicitly permits actual target fragments differing from canonical term translations. This contextual choice is reserved for Owner approval, not a glossary change.
- `Stain` corresponds to actual `stains → красителей`, not a reference to color saturation.

The complete candidate CSV was then inspected, including all 13 records. **PASS:** exact normative **11-column RFC4180-compatible header**, 13 well-formed 11-field records, unique 4-component logical keys, positive contiguous occurrence indices per key and canonical term, source-order non-overlap, correct source and translated literal fragments, canonical EN/RU glossary pair verification, **13/13 exact professional glossary blob** `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`, **13 `glossary_status=approved`**, **13 `usage_status=pending_review`**, **0 issues**, and no missing or spurious entries. The F01 suggestion does not affect a professional occurrence or require a CSV change.

## 5. Findings, observations and residual risks

| Finding / observation | Severity | Blocking | Exact affected key(s) | Disposition |
|---|---|---|---|---|
| **QP-RV-018.01-F01** | **Medium** | **YES** | `Prefs.General.imageType.description` | **OPEN / REVISE** — remove unsupported claim about command availability. |
| T01 Detection hierarchy mapping | Low contextual | No | `Prefs.General.hierarchyDisplay`; `Prefs.General.hierarchyDisplay.description` | Acceptable contextual `обнаруженных объектов`; 2 occurrences `pending_review`. |
| T02 geographic Region exclusion | Low contextual | No | `Prefs.Locale` | Correctly excluded image-region glossary term. |
| T03 memory/continuation sensitivity | Low contextual | No | `Prefs.General.maxMemory.description`; `Prefs.General.tileCache.description`; `Prefs.General.numThreads.description` | Static numerical, delimiter and continuation gates PASS. |
| Additional CSV or structural defects | — | No | — | **0**. |

**Residual risks: 2:**
- **R01 (Low):** `java.util.Properties.load` and QuPath GUI/runtime behavior (memory limits, image types, caches, processor use, stain separation) were **NOT RUN**. Static syntax and semantic checks do not prove dynamic parsing/rendering or availability conditions.
- **R02 (Owner acceptance gate):** all **13** professional contextual usages remain `pending_review`; the Owner must explicitly approve or defer them, and separately decide B18.01 acceptance after resolution of F01. Approval of glossary rows is not approval of these occurrences.

**Final independent verdict:** **FAIL / REVISE**. Technical resource **PASS 56/56**; independent linguistic/operational review **55 PASS / 1 FAIL**; professional traceability **PASS 13/13** (11 terms, 9 keys); **one Medium blocking finding**, three nonblocking contextual observations, **two residual risks**.

No translation, index, dictionary, issue register, assignment, project state, prior report, governance artifact or accepted block was modified by this Reviewer. The only authorized publication is this immutable English report `reviews/QP-RV-018.01-C01-I01.md` in one checked non-force commit. This review does **not** approve terminology usages, accept B18.01, initiate another iteration or dispatch B18.02.
