# QP-RV-018.04-C01-I01 — Independent full localization review

**Overall verdict:** **PASS**  
**Recommendation:** **ACCEPT for Owner consideration only** (not final B18.04 acceptance)  
**Independent blocking findings:** **0**  
**Review task:** QP-RV-018.04; **Translator task:** QP-TR-018.04  
**Context:** `qupath-ru-localization`; **Block:** `B18.04_preferences_system`; **QuPath:** v0.7.1  
**Cycle / iteration:** C01-I01 (1/5); **date:** 2026-12-13  
**Review assignment:** `reviews/QP-RV-018.04-C01-I01-assignment.md` at pinned project revision `4632395d24e9ce586e30337dea260cf0a0c10979`, Git blob `5b265161c42aab3ed3e59cc56c7a1539bacf6bd5`.  
**Translator candidate:** `47a3833ab1685ca61a806f35a1e5f4753b3d5767`, sole parent `77d4e05c14fab701ceae2aae8fdb14f8eafe3b73`.

## 1. Independent authority, pinned evidence and candidate boundary

Loaded project `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `docs/terminology-traceability.md`, `blocks/README.md`, `dictionaries/README.md`, Translator assignment, candidate and immutable Translator report; common `AleksandrUlianov/ai-development-governance` at `c76033ac998791845e9e81fe8e8c77ebcacf2183` (AGENTS, Constitution, methodology documents, context registry and localization profile). Per governance, Reviewer evaluates independently and may publish only the assigned immutable English report. Owner alone decides professional usage statuses and final block acceptance.

| Pinned evidence | Commit/ref | Git blob SHA |
|---|---|---|
| Translator assignment `assignments/QP-TR-018.04-C01-I01.md` | `77d4e05c14fab701ceae2aae8fdb14f8eafe3b73` | `a744e2045a38e2c26e265f8c58e5172fdc089955` |
| English `blocks/en/B18.04_preferences_system.properties` | `4bd1609507574e564c5f27b7ccfdd8fac1e0d75a` | `83e4ae50da6689ea3e0007eeca4a818355902771` |
| RU `blocks/ru/B18.04_preferences_system.properties` | Candidate | `eb22298c6893510ecf47dea126d2546716c6235f` |
| Professional `blocks/term-usage/B18.04_preferences_system.csv` | Candidate | `e9005dfb89f8e816d520e9108513c9b3ff318da3` |
| Translator `reports/QP-TR-018.04-C01-I01.md` | Candidate | `e59cd86ba070956437d9097d5d7533e1b0ac00dc` |
| Approved UI glossary `dictionaries/qupath_glossary_interface.csv` | `817c4623f5e0bc02ea03752579785180a3547d63` | `f683f5d686c1993eada4b7649e3d9d9436193f44` |
| Approved professional glossary `dictionaries/qupath_glossary_professional.csv` | `f1c41ca41326036df1f434f64a1ae374b562b00e` | `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4` |
| Normative contract `docs/terminology-traceability.md` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `78704de31a0216365f7d9d448237b26d952bb889` |
| Issue register `dictionaries/terminology-issues.csv` | `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff` | `eebf4b4069bca8e82c4386e69090a07d6ac99b3a` |

**Candidate publication boundary — PASS:** GitHub commit record and independent parent comparison show exactly three authorized additions: B18.04 RU resource, professional CSV and immutable English Translator report, with the exact pinned blob identities, in a single-parent commit. No accepted translation, source, dictionary, issue register or governance artifact was modified. Current `main` at `4632395d24e9ce586e30337dea260cf0a0c10979` is one subsequent administrative assignment/state commit ahead of the candidate, changing only `PROJECT_STATE.md`, `docs/orchestrator-handoff.md` and adding this Reviewer assignment. Source/target/index/glossaries/terminology contract/issue register match the candidate exactly at **7/7 verified Git blob identities**.

## 2. Technical integrity — PASS 19/19

- Exactly **19 unique EN and 19 unique RU property keys**, identical key sets, order and ` = ` delimiters; no missing, added or duplicated keys.
- Exactly **23 physical lines** each, identical source blank-line positions and terminal LF; zero physical line continuations.
- Exactly **2 literal escaped `\\n`** sequences in the corresponding properties: `Prefs.maxMemoryFailed` and `Prefs.BioFormats.localOnly.description`; no added placeholders or invalid raw backslash escapes.
- Source/target protected literal occurrence counts match: `QuPath` **4**, `Bio-Formats` **14**, `ReadTheDocs` **1**, `FAQs` **1**, `.bfmemo` **1**, `ms` **1**, literal `< 0` **1**, and `English (United States)` **1**. The locale-reset dialog retains outer double quotes, inner single quotes, and a final question mark on both sides.
- No numeric default invented. The successful memory setting requires a restart; the locale-change restart is only conditional; a **negative** memoization time (`< 0`) disables memoization, no reversal of comparison.
- `java.util.Properties.load` and live QuPath GUI were **NOT RUN**; this is static file and semantic verification, not runtime proof.

## 3. Complete independent EN/RU semantics and UI consistency — PASS 19/19

All nineteen original English values and corresponding Russian values were independently compared. No technical or modality defect found.

| # | Exact property key | Result | Independent rationale |
|---:|---|---|---|
| 1 | `Prefs.localeChanged` | PASS | Locale region and language updated; restart is possible, not mandatory. |
| 2 | `Prefs.localeReset` | PASS | Locale-reset action preserved. |
| 3 | `Prefs.localeResetMessage` | PASS | Confirmation asks to restore exact `English (United States)` locale, retaining outer double and inner single quotation. |
| 4 | `Prefs.maxMemoryChanged` | PASS | Successfully changed maximum-memory setting requires restart before effect. |
| 5 | `Prefs.maxMemoryFailed` | PASS | Failure to set maximum memory is distinct from success; FAQs, ReadTheDocs and QuPath configuration-file workaround preserved. |
| 6 | `Prefs.BioFormats.enable` | PASS | Enable Bio-Formats reader, no forced activation of all inputs. |
| 7 | `Prefs.BioFormats.enable.description` | PASS | QuPath allowed to use Bio-Formats to read images. |
| 8 | `Prefs.BioFormats.localOnly` | PASS | Local-only file scope, distinct from URL scope. |
| 9 | `Prefs.BioFormats.localOnly.description` | PASS | Bio-Formats limited to local files; allowing remote URLs may impair performance by routing to the wrong image server. |
| 10 | `Prefs.BioFormats.useParallelization` | PASS | Parallel tile-reading option preserved. |
| 11 | `Prefs.BioFormats.useParallelization.description` | PASS | Parallel **reading** of image tiles, not creation or export. |
| 12 | `Prefs.BioFormats.memoizationTimeMillis` | PASS | Memoization time in `ms`; no default fabricated. |
| 13 | `Prefs.BioFormats.memoizationTimeMillis.description` | PASS | File opening-time threshold triggers `.bfmemo` cache creation; negative (`< 0`) disables memoization, no unintended comparison reversal. |
| 14 | `Prefs.BioFormats.pathMemoization` | PASS | Memoization cache directory, not import directory. |
| 15 | `Prefs.BioFormats.pathMemoization.description` | PASS | Cache files written into chosen location; default same directory as original image. |
| 16 | `Prefs.BioFormats.alwaysUseExtensions` | PASS | Always use Bio-Formats for specifically listed image extensions. |
| 17 | `Prefs.BioFormats.alwaysUseExtensions.description` | PASS | Each extension listed separately with spaces; specified extension reader preference maintained. |
| 18 | `Prefs.BioFormats.skipExtensions` | PASS | Exclude Bio-Formats reader for listed image extensions. |
| 19 | `Prefs.BioFormats.skipExtensions.description` | PASS | Whitespace-separated extension values; never-use distinction maintained. |

**Approved UI terminology — PASS:** Compared `Prefs.localeReset` and locale update, Bio-Formats `Enable → Включить`, file/directory, memory and image tile terminology against the pinned approved 150-entry interface glossary and accepted B18.01–B18.03 preference context. No conflicting named UI references were introduced. No unapproved interface or professional dictionary edit is proposed.

## 4. Professional terminology: source-first reconstruction PASS 2/2

**Before inspecting the submitted occurrence CSV**, independently scanned all **19 complete English source values** against the **entire pinned approved 98-entry professional glossary**, testing exact lexical matches and relevant singular/plural variants, compound priority and **contextual eligibility**. Identified three textual matches at first pass:
- `Region` in `Prefs.localeChanged` — **not eligible**: geographic/locale region, not imaging spatial `Region → Область`. Its target is correctly `Регион`; professional exclusion is consistent with the previously accepted B18.01 context.
- `Tile` in `Prefs.BioFormats.useParallelization` — **eligible** source `tile`, translated `тайлов`.
- `Tile` in `Prefs.BioFormats.useParallelization.description` — **eligible** plural source `tiles`, translated `тайлов`.

**Independent eligible result = 2 occurrences / 2 keys / 1 approved canonical term (Tile → Тайл).** There are no other eligible professional occurrences in this block; memoization is not an entry in the approved professional glossary.

Only after recording the source-first eligibility did the Reviewer inspect the submitted Git blob `e9005dfb89f8e816d520e9108513c9b3ff318da3`: normative **11-column** header, exactly **2 eleven-field data rows**, two distinct logical IDs with per-key `occurrence_index=1`; exact complete-property EN/RU fragments, canonical `Tile → Тайл`, correct pinned glossary **blob** `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`; each row `glossary_status=approved`, `usage_status=pending_review`, empty issue ID; no additional, omitted, duplicated or spurious rows. This count was independently reconstructed, not assumed from Translator reporting.

**T01 (Low, nonblocking):** `Region` in locale-change notification is geographic, not image-space; not an eligible professional occurrence. The Russian `Регион` is appropriate and should not be replaced with professional `Область`.

**T02 (Low, nonblocking):** `memoization → мемоизация` accurately describes Bio-Formats memo-file caching based on measured file-opening duration. Its technical behavior, `.bfmemo` and `< 0` disabling condition are preserved. No unregistered glossary term was assumed approved and no glossary additions are necessary.

**Terminology gate — PASS 2/2; Owner contextual approval is still required.**

## 5. Findings, residual risks, verdict and publication

| Finding or observation | Severity | Blocking | Exact key(s) | Disposition |
|---|---|---|---|---|
| Independent semantic/technical/traceability defects | — | No | — | **0 findings**. |
| T01 — geographic Region exclusion | Low contextual | No | `Prefs.localeChanged` | PASS; professional index exclusion correct. |
| T02 — memoization terminology | Low contextual | No | `Prefs.BioFormats.memoizationTimeMillis`; `Prefs.BioFormats.memoizationTimeMillis.description`; `Prefs.BioFormats.pathMemoization`; `Prefs.BioFormats.pathMemoization.description` | PASS; technically accurate, no registered glossary entry. |

**Residual risks: 2:**
- **R01 (Low):** `java.util.Properties.load` and live QuPath GUI/runtime behavior (locale reset, restart, memory configuration, Bio-Formats URL routing, memoization thresholds, caching, tile parallelization and file extension handling) **NOT RUN**. Only static structure/semantics have been verified.
- **R02 (Owner acceptance gate):** both new professional contextual `Tile` usages remain `pending_review`; only Owner can approve/defer them and separately decide final B18.04 acceptance. Glossary row approval and the independent review PASS do not grant approval.

**Final independent verdict: PASS / ACCEPT recommendation (Owner gate only).** Technical integrity **PASS 19/19**, complete EN/RU semantics **PASS 19/19**, professional traceability **PASS 2/2**, **0 blocking findings**, two contextual nonblocking observations and two residual risks.

**Publication restriction:** Only this immutable English Reviewer report `reviews/QP-RV-018.04-C01-I01.md` may be added in one checked non-force `main` commit. No resources, professional statuses, dictionaries, issue register, old reports, project state, governance or assignment may be changed. Do not approve the two usages, accept B18.04, initiate another iteration or dispatch B19.
