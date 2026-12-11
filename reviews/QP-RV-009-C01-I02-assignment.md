# QP-RV-009 — Limited independent localization re-review C01-I02

**Status:** ACTIVE — ready for Owner-mediated independent Reviewer dispatch.
**Context:** qupath-ru-localization; QuPath v0.7.1.
**Review / translation task:** QP-RV-009 / QP-TR-009.
**Block:** B09_view_menu; cycle C01, iteration I02 (2/5).
**Assignment type:** LIMITED re-review of precisely three Owner-authorized Russian percentage corrections.

## Evidence pins
- Original first-iteration Translator candidate: `596f21ccdb1cec8a859b69bf7bb396cd4d6398c8`; RU Git blob `514c8a40c343f050981f4e9c0b6f8acbc7247e02`.
- First independent full review: `reviews/QP-RV-009-C01-I01.md` at `b48f05b628e79df6902d85788c7b780ca9d3c34b`, blob `f7286ba2c5aba3fd3afeae60046d41cdffd024d5`; overall translation PASS; acceptance DEFER for upstream source anomaly QP-TR-009-A01; no Translator defects.
- Owner-authorized correction assignment: `assignments/QP-TR-009-C01-I02.md` at `24bdef84db71fe841cfebfe5c39410ee969a1584`, blob `0ba19ac8a960a4fc2084f0d12fdd48237c1d2c81`; decision TARGET_ONLY_REPAIR.
- Corrected candidate commit: `982704eb097bd39d5ee257980142e6d34eb9095c`, parent `24bdef84db71fe841cfebfe5c39410ee969a1584`; RU `blocks/ru/B09_view_menu.properties`, blob `99c822f9a8026ad65e7d0de0d8dfa70bfc50a6b3`.
- Translator correction report: `reports/QP-TR-009-C01-I02.md` at corrected candidate, blob `d4dd0e76f1201d91b8273f411033f80335d75266`.
- Pinned English source: `blocks/en/B09_view_menu.properties` at `a97ed61f2dcbde045f0ba106c5d6bf2932496171`, blob `d8838f6f637d0dfbf6a8445f87afe873099cef86` (intentionally still contains source inconsistencies).
- Unchanged professional occurrence index: `blocks/term-usage/B09_view_menu.csv` blob `c39721ddd1956b0aeb91c197947d3d67ce04c1f1`, with 11 `pending_review` occurrences across 6 canonical terms.
- Professional glossary `dictionaries/qupath_glossary_professional.csv` @ `f1c41ca41326036df1f434f64a1ae374b562b00e`; blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.
- UI glossary `dictionaries/qupath_glossary_interface.csv` @ `817c4623f5e0bc02ea03752579785180a3547d63`; blob `f683f5d686c1993eada4b7649e3d9d9436193f44`.
- Normative terminology traceability `docs/terminology-traceability.md` @ `6d3e41d7fe64948da0f8f6dfe777c2cd310706ff`, blob `78704de31a0216365f7d9d448237b26d952bb889`.
- Reviewer role `prompts/reviewer.md`, browser protocol `docs/browser-execution.md`, project `AGENTS.md`, applicable AI Development Governance remain binding. Review source from pins, not mutable HEAD.

## Authorized independent checks
1. Inspect both Russian blobs directly; demonstrate that their byte-for-byte delta is exactly three Owner-authorized first percentage-token replacements, in the named values only:
   - `Action.View.Zoom.100.description`: `400%` -> `100%`, unchanged `downsample = 1`.
   - `Action.View.Zoom.10.description`: `400%` -> `10%`, unchanged `downsample = 10`.
   - `Action.View.Zoom.1.description`: `400%` -> `1%`, unchanged `downsample = 100`.
   No other edits. The `Zoom.400` command remains `400%` / `0.25`.
2. Verify mathematical correspondence zoom% = 100/downsample for all four Zoom descriptions, and language accuracy after Owner-authorized *target-only* deviation from pinned English. Explicitly record QP-TR-009-A01 as corrected in target, without claiming the English upstream source was repaired.
3. Independently validate the corrected RU resource retains the identical 60 unique ordered keys, 65 split lines, nine literal `\\n` escapes with identical per-property counts, comments, blank lines, separators and technical identifiers. Do not confuse static verification with executing Java `Properties.load` or GUI tests.
4. Verify candidate parent and exact two authorized commit paths (RU properties and immutable correction report). Confirm identical source, terminology index, dictionaries, previously accepted blocks, issue register, old reports and governance. Confirm unchanged index blob `c39721ddd1956b0aeb91c197947d3d67ce04c1f1`, all 11 usage statuses `pending_review`, and that all Downsample source/target fragments remain present. Rely on prior independent full occurrence reconstruction for 11/11; only re-check the relevant unchanged indexes and fragments, do not redo full review without new evidence.
5. Distinguish correction verdict PASS/FAIL/BLOCKED, recommendation ACCEPT/REVISE/DEFER and residual R01 contextual Owner approval pending, R02 runtime GUI/Java absent. Distinguish zero Translator defects (from original full review) from source anomaly. No final Owner acceptance is authorized.

## Publication boundary
Publish ONLY new immutable English `reviews/QP-RV-009-C01-I02.md` to `main` in a single checked non-force commit after verifying current remote HEAD. No modifications to RU/EN, index, assignments, state, dictionaries, issues or prior reports. Report exact pins, all gate results, source anomaly closure recommendation, remaining limits and commit identity from publication handoff. Return concise Russian handoff with verdict, findings, report path and published commit SHA. Do not approve terminology or accept B09; do not initiate another iteration.
