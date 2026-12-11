# QP-RV-014 — Independent limited re-review C01-I02

**Status:** ACTIVE — ready for Owner-mediated Independent Reviewer dispatch.
**Context:** `qupath-ru-localization`.
**Tasks:** Reviewer QP-RV-014 / Translator QP-TR-014.
**Block:** B14_builtin_extension_commands, QuPath v0.7.1.
**Cycle/iteration:** C01-I02 (2/5).
**Assignment:** Limited independent verification of QP-RV-014-F01 (Medium BLOCKING): compound-priority canonical term and fragment correction in a single CSV row. The C01-I01 full technical and linguistic assessment has already passed, so do not repeat it unless new contradictory evidence arises.

## Exact pinned evidence

- Initial Translator assignment `assignments/QP-TR-014-C01-I01.md` at `398974e9653ce7bf05f520ef2a9f7ee7bb0c8fcd`, blob `ede65051ffe3636061aae0deeb1961f309479cbd`.
- Initial candidate `406c5b7205acb426120df2d12f0fe4accd13da1a`, parent `398974e9653ce7bf05f520ef2a9f7ee7bb0c8fcd`.
- Original index `blocks/term-usage/B14_builtin_extension_commands.csv` at initial candidate, blob `e409ddfcb99386e7ce409ccba2d92ad82273543d`.
- Initial independent full review `reviews/QP-RV-014-C01-I01.md` at `ff214b97c7eb927096ee675c6b382cbfc194b6de`, blob `4efd0c5fe7e715e8fc48b22f3fdce609802dfd69`: FAIL / REVISE, sole blocking F01, technical/semantic PASS 36/36.
- Corrective Translator assignment `assignments/QP-TR-014-C01-I02.md` at `7fc12434f892f48c5cf054a7cb560b90342f8c81`, blob `4cd50d8428463efc1fdd40d0230f415234229943`.
- Corrected candidate `db1b57b4503749a10bc9760dcbdaea0e28fbc1b0`, direct parent `7fc12434f892f48c5cf054a7cb560b90342f8c81`.
- Corrected index `blocks/term-usage/B14_builtin_extension_commands.csv` at corrected candidate, blob `d720562bf498a26e3bd7372e717e277e6e2fa83b`.
- Immutable correction report `reports/QP-TR-014-C01-I02.md` at corrected candidate, blob `211a481c0ba5bfac0a9eeed02912fa53e4500f1b`.
- Pinned English `blocks/en/B14_builtin_extension_commands.properties` at `48580f838b72c57eb0af70a0a74a3a4773c02f36`, blob `4126b7ff21f90d2c353b8cb512b16d890ef58f60`.
- Unchanged Russian `blocks/ru/B14_builtin_extension_commands.properties` at initial and corrected candidates, blob `1c8b27cda407161eee5528cbcce39f8d5d6f6294`.
- Professional glossary `dictionaries/qupath_glossary_professional.csv` at `f1c41ca41326036df1f434f64a1ae374b562b00e`, blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- UI glossary `dictionaries/qupath_glossary_interface.csv` at `817c4623f5e0bc02ea03752579785180a3547d63`, blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Issue register and normative traceability contract `dictionaries/terminology-issues.csv` and `docs/terminology-traceability.md` at `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blobs `eebf4b4069bca8e82c4386e69090a07d6ac99b3a` and `78704de31a0216365f7d9d448237b26d952bb889`.
- Local governance `AGENTS.md`, `PROJECT_STATE.md`, `prompts/reviewer.md`, `docs/browser-execution.md`, `blocks/README.md`; common governance `AleksandrUlianov/ai-development-governance` @ `c76033ac998791845e9e81fe8e8c77ebcacf2183` (constitution, methodology, registry, localization profile). Load applicable normative documents.

## Independent limited-review procedure

1. Reconcile actual remote HEAD and corrected commit ancestry; confirm corrected candidate changed exactly two authorized paths: one replacement CSV row in existing index and the new immutable English correction report. Check unchanged EN/RU resource blobs and other pinned evidence. Do not equate direct-main presence with acceptance.
2. Independently parse original and corrected CSV using a quote-aware parser. Verify identical header, 11 columns per row, 62 data rows, exactly one changed data record, exactly four modified fields, all 61 other records byte-for-byte unchanged and in their original order, and all other fields of the corrected record identical. Preserve original terminal newline and CSV quoting.
3. At `Action.ImageJ.pixelCount.description`, verify the full English phrase `positive pixels` maps to the Russian fragment `позитивных пикселей`, under canonical `Positive pixel / Позитивный пиксель`. Expected corrected record:
```csv
B14,Action.ImageJ.pixelCount.description,Positive pixel,Позитивный пиксель,1,positive pixels,позитивных пикселей,92c6a91febb4870ab5f79e92b2d8a3c89067e5f4,approved,pending_review,
```
Confirm `Positive pixel` compound precedence over nested `Pixel`; there must be exactly two `Positive pixel` rows across B14 and no standalone `Pixel` row.
4. Independently validate index integrity and corrected occurrence reconstruction against source and glossary: 62 usages, 26 keys, 31 canonical terms, unique logical keys, contiguous indices per property/term, field statuses (`approved,pending_review`), exact professional glossary blob SHA, empty issue IDs and actual English/Russian fragments. Specifically check no new overlapping or spurious standalone pixel occurrence. All 62 usages must remain `pending_review`.
5. Confirm prior independent C01-I01 checks remain applicable because original EN/RU blobs are unchanged: 36/36 keys and meanings PASS; 51 physical lines, 11 literal escaped newlines and four continuation backslashes PASS. The reviewer must substantiate the limited scope independently, not merely repeat Translator assertions. Source observations A01/A02 (Low) remain nonblocking; `java.util.Properties.load` and live QuPath/ImageJ GUI are NOT RUN unless independently executed and evidenced.
6. Explicitly decide `QP-RV-014-F01` **RESOLVED / UNRESOLVED**. Report PASS/FAIL/BLOCKED, ACCEPT/REVISE/DEFER recommendation, exact verification evidence, any newly found defects (stable IDs/severity), limitations and unresolved Owner gate. Independent PASS permits Owner consideration, but does not approve any of 62 usages or accept B14.

## Authorized publication boundary

Publish **only** the new immutable English `reviews/QP-RV-014-C01-I02.md` in one checked non-force commit to `main` after verification of remote HEAD. Do not modify any resource, index, dictionary, issue register, assignment, original report, governance, project state or recovery checkpoint. Return concise Russian handoff with verdict, report path and published SHA. Do not approve contextual usages, accept B14, initiate C01-I03, launch B15 or claim QuPath runtime validation without evidence.
