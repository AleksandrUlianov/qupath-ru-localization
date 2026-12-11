# QP-RV-018.01-C01-I02 — Independent limited localization re-review

**Overall verdict:** **PASS**  
**Recommendation:** **ACCEPT for Owner consideration only** (not final block acceptance)  
**Previous blocking finding:** **QP-RV-018.01-F01 — RESOLVED** (Medium; formerly blocking)  
**Role:** Independent Localization Reviewer  
**Review task:** QP-RV-018.01; **Translation task:** QP-TR-018.01  
**Context:** `qupath-ru-localization`; **Block:** `B18.01_preferences_general`; **QuPath:** v0.7.1  
**Cycle / iteration:** C01-I02 (2/5); **date:** 2026-12-12  
**Review assignment:** `reviews/QP-RV-018.01-C01-I02-assignment.md` at project revision `4e95928af7b409678cecfe996c53f56bde89e2df`; Git blob `f8fbc1173180524abfb08ff64d044ada7b2c6a55`.  
**Corrected Translator candidate:** `7f3c4b2af2a29fa61a25cabe5d16ee2727c6ed4b`; direct parent `6ca7a3615c38ca106393977d9b6e501572f944bc`.

## 1. Independent scope, governance and authoritative evidence

This is a **limited, independent re-review** of one specified correction, complete source/target non-regression and professional terminology index non-regression. The prior independent *full* C01-I01 review is retained, not repeated. The Reviewer independently loaded project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md`, `blocks/README.md`, `dictionaries/README.md`; common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (Constitution, AGENTS, agent governance, context management, orchestration, context registry and software localization profile). Approval of contextual usages and acceptance of a block remain solely with the Owner.

| Pinned evidence | Commit | Verified blob SHA |
|---|---|---|
| Initial Translator assignment `assignments/QP-TR-018.01-C01-I01.md` | `774e664116e52e532d613f3edee315529193405a` | `bb6c9e79ed1d7105c52245b3581f513398eeb64e` |
| Initial candidate | `0a17ea8f3960c6d21e081a65f04a077bc5cac4e3` | Direct parent `774e664116e52e532d613f3edee315529193405a` |
| Prior full Reviewer report `reviews/QP-RV-018.01-C01-I01.md` | `9811fe43436212d8ecc81935259274bd1623ade2` | `ddd803c6011fda74b0681b7edd0fa47c66c77ffc` |
| Targeted Translator assignment `assignments/QP-TR-018.01-C01-I02.md` | `6ca7a3615c38ca106393977d9b6e501572f944bc` | `130d2f36bf80ecb215a8735095d7951aa4efdc94` |
| Corrected Translator report `reports/QP-TR-018.01-C01-I02.md` | Corrected candidate | `68ee4d5c1cb567400ac760c34e1de9dc97a13179` |
| English `blocks/en/B18.01_preferences_general.properties` | `7dfd3bb70b72adf0f8beaa460926e61f2b1108db` | `6409f980b0435507f1d43c18ca999430712e4483` |
| Initial Russian `blocks/ru/B18.01_preferences_general.properties` | Initial candidate | `e90c3d5e6c24c1e6ec79c16a1610e1a1443656cf` |
| Corrected Russian `blocks/ru/B18.01_preferences_general.properties` | Corrected candidate | `b25ffbe33a3df87991ae694f482e9d668bd2245d` |
| Professional `blocks/term-usage/B18.01_preferences_general.csv` | Both candidates | `57e8cda3d4eb314e046599e14349d96d82986291` |
| UI glossary `dictionaries/qupath_glossary_interface.csv` | `817c4623f5e0bc02ea03752579785180a3547d63` | `f683f5d686c1993eada4b7649e3d9d9436193f44` |
| Professional glossary `dictionaries/qupath_glossary_professional.csv` | `f1c41ca41326036df1f434f64a1ae374b562b00e` | `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4` |
| Normative `docs/terminology-traceability.md` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `78704de31a0216365f7d9d448237b26d952bb889` |
| Issue register `dictionaries/terminology-issues.csv` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `eebf4b4069bca8e82c4386e69090a07d6ac99b3a` |

**Commit boundary — PASS:** Independently verified via GitHub commit records and direct-parent comparison that the initial candidate has the specified initial parent; the corrected candidate is one commit ahead of precisely `6ca7a3615c38ca106393977d9b6e501572f944bc`. The corrective commit changes exactly two authorized paths: **modified** `blocks/ru/B18.01_preferences_general.properties` and **added** `reports/QP-TR-018.01-C01-I02.md`. The source, professional CSV, glossaries, normative contract, issue register, old reviews, accepted blocks, governance and project state are not modified by the corrective commit.

## 2. Exact resource delta and F01 resolution — PASS

Independently fetched and compared the full UTF-8 initial and corrected Russian resources. The corrected file equals the original file with **one exact literal substitution**, and no other character changes:

```diff
- влияет на доступность и работу некоторых команд
+ влияет на работу некоторых доступных команд
```

**Only changed property:** `Prefs.General.imageType.description` on **physical line 59**. The old phrase occurs exactly once in the original resource and the new phrase exactly once in the corrected resource. **55/55 other property values and 61/61 other physical lines are byte-identical**. The two escaped newlines within the affected property, punctuation, surrounding wording and all professional translated fragments are unchanged.

**English source, final sentence:**

```text
The image type influences some available commands, e.g. how stains are separated for display or cell detections.
```

**Corrected Russian, final sentence:**

```text
Тип изображения влияет на работу некоторых доступных команд, например на разделение красителей при отображении или обнаружение клеток.
```

**Independent semantic judgment:** The adjective `available` now correctly qualifies the commands; `влияет на работу` describes influence on their operation, not a purported ability to enable or disable command availability. The previously added unsupported assertion `влияет на доступность и работу` is absent. This correction restores the precise source meaning without inventing image-format or UI-enable/disable behavior. Earlier phrases remain intact: automatic image-type estimation at first opening (versus prompt or leave unset), explicit checking of estimates, protected `H&E` and `H-DAB`, fluorescence, stain separation for display, and cell detection.

**QP-RV-018.01-F01 — RESOLVED (formerly Medium BLOCKING); currently nonblocking. Zero new findings.** The previous independently reviewed 55 semantically PASS property values are retained by exact resource-content identity, not self-certification. No new complete review is claimed.

## 3. Technical and operational non-regression — PASS

- **56/56 unique ordered keys**, identical key set and source/target order. No missing, added or duplicated keys.
- Exactly **62 physical lines** in both source and corrected Russian resource; source `# Preferences` comment retained; original blank lines, source grouping, original ` = ` separators, indentation and terminal LF unchanged.
- Exactly **2 physical continuation backslashes**, on lines **39 and 40**, with original two-space indentation and concatenation behavior.
- Exactly **11 literal escaped `\\n`** sequences in the same properties and positions; **0 formatting placeholders** introduced.
- All originally protected identifiers unchanged and equal in original/corrected RU and pinned EN: `Groovy` 1, `Java` 1, `QuPath` 10, `Bio-Formats` 1, `INFO` 1, `DEBUG` 1, `TRACE` 1, `ALL` 1, `H&E` 1, `H-DAB` 1.
- The original numerical/operational restrictions are retained: maximum Java memory **10–90% of available memory**, default/recommended **50%**; tile cache strictly **>10%** and **<90% of maximum memory**, suggested **25%**; parallel processor limit **> 0 and <= available processors**, with out-of-range fallback. No change to memory denominators, performance warnings, experimental versus deprecated behavior, UI labels, logging levels or image-type-selection alternatives.
- `java.util.Properties.load` execution and QuPath GUI/runtime behavior were **NOT RUN**; non-regression checks are static.

## 4. Normative professional terminology index non-regression — PASS (13/13)

Both original and corrected Translator candidate trees yield **the exact same Git blob `57e8cda3d4eb314e046599e14349d96d82986291`** for the B18.01 professional CSV: complete byte-identical contents.

Independent C01-I01 full review reconstructed **13 eligible professional occurrences in 9 property keys and 11 canonical glossary terms**, with compound precedence `Pixel classification` and `Cell detection`, two `Tile` occurrences, two contextual object-related `Detection` occurrences, and exclusion of geographical `Region`. Since the English source is unchanged and the corrected Russian text substitutes only the ordinary UI phrase regarding command availability, this reconstructed eligible set remains exact.

For this limited review, the entire unchanged CSV was parsed and its **13 rows** were checked against the unchanged source and corrected target **complete logical property values**, including physical continuation concatenation. Results:

- Exact normative **11-column header** plus **13 records, each with 11 fields**.
- **13 unique occurrence identities**, contiguous per-key/per-canonical-term positive occurrence indices; **0 duplicate or spurious entries**.
- **13/13 actual source fragments** are present in the corresponding complete English property values; **13/13 translated fragments** are present in the corrected Russian properties.
- Exactly **13 `glossary_blob_sha` values** match `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`; all professional canonical EN/RU mappings were independently checked in the prior full review.
- Exactly **13 `glossary_status=approved`**, **13 `usage_status=pending_review`**, **0 issue IDs**, **0 usage approvals/promotions**.
- The changed phrase does not overlap any indexed target fragment; specifically, existing five records within `Prefs.General.imageType.description` remain unchanged: **H&E, H-DAB, Fluorescence, Stain, Cell detection**.
- Previously accepted contextual `Detection → обнаруженных объектов` in the hierarchy and exclusion of geographic locale `region` are unchanged; no independent new glossary term arises.

**Terminology gate — PASS.** All **13 usage statuses await explicit Owner decision**; Reviewer does not promote them.

## 5. Findings, residual risks and verdict

| ID | Severity | Blocking now? | Affected key(s) | Disposition |
|---|---|---|---|---|
| **QP-RV-018.01-F01** | **Medium (previous)** | **No** | `Prefs.General.imageType.description` | **RESOLVED**: corrected sentence faithfully expresses influence on available commands, not on their availability. |
| New independent findings | — | No | — | **0**. |
| T01 — hierarchy Detection | Low contextual | No | `Prefs.General.hierarchyDisplay` and description | Previously reviewed acceptable; two index records unchanged, pending Owner contextual approval. |
| T02 — geographic Region | Low contextual | No | `Prefs.Locale` | Remains correctly excluded from the image-region professional glossary. |
| T03 — numerics/continuations | Low contextual | No | Memory, tile cache, parallel processors | Static invariant checks PASS and text unchanged. |

**Residual risks: 2:**

- **R01 (Low):** `java.util.Properties.load` and real QuPath GUI/runtime behavior, including memory/cache settings and image-type command effects, **NOT RUN**. Static syntax and semantic verification does not imply runtime execution.
- **R02 (Owner acceptance gate):** all **13 normative professional contextual usages** remain `pending_review`; Owner must approve or defer them, then separately decide final B18.01 block acceptance. The Reviewer cannot claim approval or acceptance.

**Final independent limited-review verdict: PASS / ACCEPT recommendation (Owner gate only)**. Prior finding **QP-RV-018.01-F01 RESOLVED**; zero new findings; exact-delta integrity PASS (55 unchanged property values, 61 unchanged physical lines), structural integrity PASS (56 keys, 62 lines, 2 continuations, 11 literal escaped newlines), professional index non-regression PASS (13/13 unchanged records, all pending_review). This verdict relies on the preserved independent full C01-I01 review for the 55 unchanged values; it is not a newly executed full linguistic review.

**Publication boundary:** Publish only this immutable English Reviewer report at `reviews/QP-RV-018.01-C01-I02.md` in a single checked non-force commit. Do **not** edit the source or translation, CSV, dictionaries, issue register, assignments, previous reports, governance or state; do not approve usages, accept B18.01, initiate another iteration or dispatch B18.02.
