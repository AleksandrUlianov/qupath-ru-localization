# QP-RV-018.02-C01-I01 — Independent full localization review

**Verdict:** **FAIL**  
**Recommendation:** **REVISE**  
**Review task:** QP-RV-018.02; **Translator task:** QP-TR-018.02  
**Context:** `qupath-ru-localization`; **Block:** `B18.02_preferences_tools`; **QuPath:** v0.7.1  
**Cycle / iteration:** C01-I01 (1/5); **date:** 2026-12-12  
**Assignment:** `reviews/QP-RV-018.02-C01-I01-assignment.md` at `1edd21510831e1b32d05ffa5a9fecf01ac69f1b9`, Git blob `57bf3c084972db37b3fb5e5b6a3b549632ac94b6`.  
**Candidate Translator commit:** `6ff2506c1c3aa03ff0a9134ff882556d430a3df4`; sole parent `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e`.

## 1. Independent scope, governance, pins and administrative compatibility

The independent Reviewer read the project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md`, `blocks/README.md`, `dictionaries/README.md`, the pinned Translator assignment and the immutable Translator report; common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (AGENTS, Constitution, methodologies, registry and localization profile) governs reviewer independence. Reviewer cannot accept the block or approve contextual terminology usages.

| Authoritative evidence | Exact pinned revision | Verified blob |
|---|---|---|
| Translator assignment `assignments/QP-TR-018.02-C01-I01.md` | `c8d3e50aeea737bfc6caf92bb25e3b84c332d96e` | `94eaf968a497067a71a969d8ab4f258ae499d050` |
| English `blocks/en/B18.02_preferences_tools.properties` | `7c098d78e3503ec00a41fd30e3b097581b71925d` | `8a18c9851c0d332a6400a45d7cb1d743f400ce67` |
| Russian `blocks/ru/B18.02_preferences_tools.properties` | Translator candidate | `0df4cbc9b553446e6304480f99823ee994414757` |
| Professional `blocks/term-usage/B18.02_preferences_tools.csv` | Translator candidate | `f228ed88ab7ad988e16e33d8fc795d1d5274059a` |
| Translator report `reports/QP-TR-018.02-C01-I01.md` | Translator candidate | `68cfa2f9ac77699c14e47642e4285b7e1c732da7` |
| Interface glossary `dictionaries/qupath_glossary_interface.csv` | `817c4623f5e0bc02ea03752579785180a3547d63` | `f683f5d686c1993eada4b7649e3d9d9436193f44` |
| Professional glossary `dictionaries/qupath_glossary_professional.csv` | `f1c41ca41326036df1f434f64a1ae374b562b00e` | `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4` |
| Normative contract `docs/terminology-traceability.md` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `78704de31a0216365f7d9d448237b26d952bb889` |
| Issue register `dictionaries/terminology-issues.csv` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `eebf4b4069bca8e82c4386e69090a07d6ac99b3a` |

The candidate is a one-parent commit and adds **exactly three authorized files**: the B18.02 RU resource, professional CSV and immutable English Translator report. All pinned source and dictionary artifacts are unchanged.

**Subsequent administration compatibility — PASS:** `main` at `1edd21510831e1b32d05ffa5a9fecf01ac69f1b9` is exactly **3 commits ahead** of the Translator candidate, with no B18.02 source, candidate, glossary, index, terminology-contract or issue-register modifications. The later diff affects `PROJECT_STATE.md`, `blocks/README.md`, `docs/orchestrator-handoff.md`, adds seven unrelated independent administrative verification reports, and adds this review assignment. The administrative-debt closure (304 historical rows, now zero debt) is compatible with the **27 separate pending_review B18.02 usages**, which are not prior administrative debt. Neither current main nor subsequent administrative reports supersede the pinned candidate.

## 2. Technical integrity — PASS (46/46 static)

- Exactly **46 unique source and 46 unique target property keys** in identical order; no missing, added or duplicated keys; identical ` = ` separators.
- Exactly **54 physical lines** each; blank-line positions and terminal LF identical. Source has **no physical continuation backslashes**, and none were introduced. No changed comment, blank-line or identifier structure.
- Precisely **14 literal escaped `\\n`** sequences in the corresponding properties in both languages: ROI clipping 1; multipoint counting 1; TMA export 1; default locale 4; display locale 2; format locale 4; user directory 1. No placeholders introduced.
- Exactly **6 literal paired emphasis asterisks** in the correct properties: two around `*strongly*` in each of default and format locale descriptions and two around `*may*` for display locale. Russian `*настоятельно*` / `*могут*` preserves emphasis and modality.
- Protected source identifiers were preserved: `QuPath` 4, `ROI` 5, `TMA` 2, literal `shift` 1; wand defaults `4.0` and `2.0` and export factor `1`. Both intentional source typos remain byte-identical as keys: `Prefs.Drawing.wandSensivity` and `Prefs.Drawing.wandSensivity.description`.
- Image pyramid threshold is conditional on **either** width **or** height exceeding the size, not both; TMA export downsample factor **1** means full resolution, potentially slow. Display locale vs format locale and the decimal point `.` remain distinct. All numerical default constraints are preserved.
- `java.util.Properties.load` and QuPath GUI were **NOT RUN**; the checks above verify static physical-text integrity, not runtime parsing or user-interface behavior.

## 3. Complete independent EN/RU linguistic and operational review — 43 PASS / 3 FAIL

All **46 EN/RU values** were independently read and compared, including clipping hierarchy, tool behavior, TMA export and locale formatting. The following table records the exact key-by-key result; the complete texts are pinned in the authoritative resource blobs.

| # | Exact property key | Result | Independent rationale |
|---:|---|---|---|
| 1 | `Prefs.Drawing.returnToMove` | **FAIL** | F01: approved existing UI tool label is 'Переместить' (Tools.move), whereas this setting uses 'Перемещение'. |
| 2 | `Prefs.Drawing.returnToMove.description` | **FAIL** | F01: the quoted target Move tool label is inconsistent with approved UI 'Переместить'; behavior and brush/wand exceptions are correct. |
| 3 | `Prefs.Drawing.pixelSnapping` | **PASS** | Pixel-snapping label understandable; imperative form optional. |
| 4 | `Prefs.Drawing.pixelSnapping.description` | **PASS** | Integer-coordinate pixel snapping; lines/points can override. |
| 5 | `Prefs.Drawing.clipROIsForHierarchy` | **PASS** | ROI hierarchy clipping toggle faithful. |
| 6 | `Prefs.Drawing.clipROIsForHierarchy.description` | **PASS** | Parent/child annotation limits; overlap rationale; shift override faithful. |
| 7 | `Prefs.Drawing.brushDiameter` | **PASS** | Brush default diameter label preserved. |
| 8 | `Prefs.Drawing.brushDiameter.description` | **PASS** | Sets default brush diameter. |
| 9 | `Prefs.Drawing.tileBrush` | **PASS** | Tile-brush tile-selection concept correct. |
| 10 | `Prefs.Drawing.tileBrush.description` | **PASS** | Selects tiles only where available; no tile-generation implication. |
| 11 | `Prefs.Drawing.brushScaleByMag` | **PASS** | Magnification-sensitive brush scaling correct. |
| 12 | `Prefs.Drawing.brushScaleByMag.description` | **PASS** | Greater magnification produces finer brush. |
| 13 | `Prefs.Drawing.useMultipoint` | **PASS** | Multipoint tool label unambiguous. |
| 14 | `Prefs.Drawing.useMultipoint.description` | **FAIL** | F02: source's named Counting tool is quoted as 'Подсчёт', but accepted menu/UI label is 'Инструмент подсчёта'; insertion into existing object and per-click alternative correct. |
| 15 | `Prefs.Drawing.pointRadius` | **PASS** | Point radius label correct. |
| 16 | `Prefs.Drawing.pointRadius.description` | **PASS** | Default display point radius in viewer. |
| 17 | `Prefs.Drawing.wandType` | **PASS** | Colorspace used to render source Wand color type; coherent with description. |
| 18 | `Prefs.Drawing.wandType.description` | **PASS** | Gray/darkness without color dependence, no unsupported algorithm. |
| 19 | `Prefs.Drawing.wandSigma` | **PASS** | Wand smoothing label valid. |
| 20 | `Prefs.Drawing.wandSigma.description` | **PASS** | Region enlargement/smoothing; 4.0 default preserved. |
| 21 | `Prefs.Drawing.wandSensivity` | **PASS** | Misspelled property key wandSensivity preserved exactly. |
| 22 | `Prefs.Drawing.wandSensivity.description` | **PASS** | Lower sensitivity suppresses local-intensity weighting, brushlike behavior; 2.0 default. |
| 23 | `Prefs.Drawing.wandUseOverlays` | **PASS** | Overlay mode label appropriate. |
| 24 | `Prefs.Drawing.wandUseOverlays.description` | **PASS** | Image overlays influence wand-created regions. |
| 25 | `Prefs.InputOutput.minPyramidDimension` | **PASS** | Minimum dimension for pyramid generation. |
| 26 | `Prefs.InputOutput.minPyramidDimension.description` | **PASS** | Either width OR height > threshold on single-resolution input; no AND. |
| 27 | `Prefs.InputOutput.tmaExportDownsample` | **PASS** | TMA downsample factor label consistent with glossary. |
| 28 | `Prefs.InputOutput.tmaExportDownsample.description` | **PASS** | Larger downsample factor means smaller exported TMA-core image; 1 gives full-resolution, may be slow. |
| 29 | `Prefs.Locale.default` | **PASS** | Default main locale label. |
| 30 | `Prefs.Locale.default.description` | **PASS** | Can update display and format locales; English (United States), decimal '.', emphasis and reset double-click preserved. |
| 31 | `Prefs.Locale.display` | **PASS** | UI message display locale label. |
| 32 | `Prefs.Locale.display.description` | **PASS** | UI message locale; other languages MAY be available with additional language support. |
| 33 | `Prefs.Locale.format` | **PASS** | Date/number formatting locale label. |
| 34 | `Prefs.Locale.format.description` | **FAIL** | Format locale, strongly recommended English US and decimal '.'; reset retained. |
| 35 | `Prefs.Measurements.thumbnails` | **PASS** | Per-object thumbnail option label. |
| 36 | `Prefs.Measurements.thumbnails.description` | **PASS** | Show thumbnail by default for each object in measurement table. |
| 37 | `Prefs.Measurements.ids` | **PASS** | Object ID column toggle label. |
| 38 | `Prefs.Measurements.ids.description` | **PASS** | Object-ID column in measurement table by default. |
| 39 | `Prefs.Undo.maxUndoLevels` | **PASS** | Maximum undo levels label. |
| 40 | `Prefs.Undo.maxUndoLevels.description` | **PASS** | Maximum undo-history levels preserved. |
| 41 | `Prefs.Undo.maxUndoHierarchySize` | **PASS** | Hierarchy-size undo gate label. |
| 42 | `Prefs.Undo.maxUndoHierarchySize.description` | **PASS** | Undo disabled beyond maximum hierarchy object count for performance. |
| 43 | `Prefs.Scripting.scriptsPath` | **PASS** | Script directory label. |
| 44 | `Prefs.Scripting.scriptsPath.description` | **PASS** | Menu-accessible QuPath scripts from directory. |
| 45 | `Prefs.Extensions.userPath` | **PASS** | QuPath user directory label. |
| 46 | `Prefs.Extensions.userPath.description` | **PASS** | Contains scripts/logs/extensions; QuPath restart after setting preserved. |

### QP-RV-018.02-F01 — Medium, BLOCKING: approved Move tool name not preserved

**Affected keys:** `Prefs.Drawing.returnToMove`; `Prefs.Drawing.returnToMove.description`.

Source UI reference: `Move Tool` / `'Move'`. Candidate RU label: `инструменту «Перемещение»` in both keys. The approved pinned UI dictionary gives `Move → Переместить`, and the separately Owner-accepted, existing QuPath RU toolbar resource `blocks/ru/B03_drawing_tools_toolbar.properties` has the actual named UI control `Tools.move = Переместить` (unchanged at `1edd21510831e1b32d05ffa5a9fecf01ac69f1b9`; blob `eaf19a2e71e2ae4b6ebaf51c45c06505debc2b81`). This is not a request to change QuPath tool behavior. It is a broken cross-reference: the preference label and description use a different *quoted tool name* from the one already presented to the end user.

**Proposed correction:** in **both** affected values, replace only quoted tool name `«Перемещение»` with `«Переместить»`, preserving all remaining text, source keys, escaped punctuation and the brush/wand exceptions. Do not edit the existing accepted B03 resource or the approved dictionary.

**Severity:** Medium; **Blocking:** YES; **Status:** OPEN; **Disposition:** REVISE.

### QP-RV-018.02-F02 — Medium, BLOCKING: approved Counting tool name not preserved

**Affected key:** `Prefs.Drawing.useMultipoint.description`.

Source refers explicitly to the user-facing `Counting tool`. Candidate RU: `С помощью инструмента «Подсчёт» добавлять точки ...`. The pinned approved UI dictionary `Counting tool → Инструмент подсчёта`, and the existing accepted `blocks/ru/B05_viewer_common_actions.properties` uses `CommonActions.showCountingTool = Инструмент подсчёта`. The quoted `«Подсчёт»` is not that control's displayed label, potentially preventing the reader from confidently identifying the relevant tool. The rest of the description correctly distinguishes adding points to an existing object where possible from creating a new point on each click.

**Proposed correction:** replace `С помощью инструмента «Подсчёт»` with `С помощью инструмента «Инструмент подсчёта»` as a minimal exact-string fix, or use the more idiomatic `С помощью «Инструмента подсчёта»` if approved by Lead Orchestrator/Owner. Preserve the rest of the value including its `\\n` escape. No edit to the accepted toolbar resource or glossary.

**Severity:** Medium; **Blocking:** YES; **Status:** OPEN; **Disposition:** REVISE.

### Contextual assessments (nonblocking)

- **T01 (Low):** `Wand color type → Цветовое пространство волшебной палочки` is a reasonable context-dependent translation because the immediately following source description explicitly states `Specify colorspace`. The `gray` option and darkness-without-specific-color behavior are intact. The UI label should be checked in real GUI, but this is not a demonstrated semantic defect.
- **T02 (Low):** `downsample` in `Prefs.InputOutput.tmaExportDownsample.description` is correctly interpreted as a numerical downsample factor. Increasing it results in a smaller image, and 1 is full resolution. No invented reduction to actual sample tissue size.
- **T03 (Low):** ROI clipping respects both parent and child annotations and `shift` override. Contextual plural `ROIs → области интереса (ROI)` and the two annotation inflections are valid. No error.
- **T04 (Low):** English (United States) is rendered `английский язык (США)`, which semantically identifies the stated locale; display and formatting locale distinctions and decimal point are preserved. No new UI locale value has been invented.

## 4. Professional terminology: independently reconstructed 27, CSV PASS 27/27

Before opening Translator's submitted index, independently scanned **all 46 complete English values** against the **entire pinned 98-entry professional glossary**, including lexical and morphological/plural variants, compound priority and contextual eligibility. Source-only reconstruction produced **27 eligible occurrences in 19 keys across 11 canonical terms**:

| Canonical professional term | Reconstructed occurrences |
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

**Coverage rules:** ROI abbreviations included as independent complete concepts; TMA core indexed as the longer compound, not nested TMA; two distinct Annotation spans in a single ROI clipping description, two separate Magnification spans in one brush-scaling description and two separate Downsample spans in the TMA export description. Wand-created `regions` belong to professional image regions, unlike geographic locale region in B18.01. `Resolution` applies to single-resolution input and full-resolution export. The source's named UI terms `Move` and `Counting tool` are interface terminology, not professional glossary entries.

Only after independent reconstruction was the submitted CSV fetched and analyzed. The entire CSV at Git blob `f228ed88ab7ad988e16e33d8fc795d1d5274059a` satisfies:

- Normative **11-column header** and **27/27 eleven-field records**; **19 keys, 11 canonical terms**, no duplicates.
- Every canonical professional EN/RU pair agrees with the pinned glossary, each glossary row status is `Утвержден` and every CSV `glossary_status=approved`.
- Every `glossary_blob_sha` equals the exact professional glossary **blob** `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`, not a commit SHA.
- All source/translated fragments appear in the correct complete property values; every repeated occurrence has a separate indexed source span, positive contiguous `occurrence_index` and disjoint source order.
- Exactly **27 `usage_status=pending_review`**, zero expert-review issue references and zero status promotions. Both newly identified UI label defects are outside professional glossary indexing; the professional CSV need not change.

**Terminology gate: PASS 27/27.** These 27 individual usages await Owner contextual approval and are **not** approved by this Reviewer.

## 5. Findings, residual risks, verdict and publication scope

| ID | Severity | Blocking | Exact affected key(s) | Disposition |
|---|---|---|---|---|
| **QP-RV-018.02-F01** | **Medium** | **YES** | `Prefs.Drawing.returnToMove`; `Prefs.Drawing.returnToMove.description` | **OPEN / REVISE** — use the existing accepted tool label `«Переместить»`. |
| **QP-RV-018.02-F02** | **Medium** | **YES** | `Prefs.Drawing.useMultipoint.description` | **OPEN / REVISE** — use the existing accepted `Инструмент подсчёта` label rather than `«Подсчёт»`. |
| T01–T04 | Low contextual | No | Wand colorspace, downsample factor, ROI hierarchy, locale descriptions | Acceptable; no changes requested. |
| Structural/index defects | — | No | — | **0**. |

**Residual risks: 2:**

- **R01 (Low):** `java.util.Properties.load`, real QuPath GUI tool labels/behavior, wand colorspace, ROI clipping, TMA export and locale formatting were **NOT RUN**. The report establishes static compatibility and glossary cross-reference correctness; runtime rendering remains unverified.
- **R02 (Owner acceptance gate):** all **27** contextual professional usages remain `pending_review`; Owner must approve or defer them, and separately decide the block after correction/re-review. There is no reviewer approval of terminology or acceptance of B18.02.

**Final independent verdict: FAIL / REVISE**: technical integrity **PASS 46/46** (54 lines, 14 literal escaped newlines, 6 asterisks); full EN/RU linguistic/operational review **43 PASS / 3 FAIL** across 46 values; professional occurrence index **PASS 27/27**; **two Medium blocking findings**, four contextual nonblocking observations, and two residual risks.

Publication authorization is restricted to this immutable English Reviewer report at `reviews/QP-RV-018.02-C01-I01.md` in **one checked non-force commit**. No candidate or previously accepted resource, dictionary, terminology CSV, issue register, assignment, administrative report, governance artifact or state is changed by the Reviewer. The Reviewer does **not** approve usages, accept B18.02, initiate C01-I02 or dispatch B18.03.
