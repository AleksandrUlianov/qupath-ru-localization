# QP-RV-001-R01 — Independent verification of Owner-approved B01 corrections

**Status:** Ready for independent reviewer execution. This is a task contract, not a claim that review has run.

- Context ID: `qupath-ru-localization`
- Reviewer role: `prompts/reviewer.md` @ `f1c41ca41326036df1f434f64a1ae374b562b00e`
- Source block: `blocks/en/B01_startup_welcome.properties` @ `543dc6ac90d2c4346c0f16f8308f211c2bd63366`
- Target block: `blocks/ru/B01_startup_welcome.properties` @ `f1c41ca41326036df1f434f64a1ae374b562b00e`
- Professional usage index: `blocks/term-usage/B01_startup_welcome.csv` @ `f1c41ca41326036df1f434f64a1ae374b562b00e`
- UI glossary: `dictionaries/qupath_glossary_interface.csv` @ `817c4623f5e0bc02ea03752579785180a3547d63`
- Professional glossary: `dictionaries/qupath_glossary_professional.csv` @ `f1c41ca41326036df1f434f64a1ae374b562b00e` (blob SHA `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`)
- Terminology issue register: `dictionaries/terminology-issues.csv` @ `f1c41ca41326036df1f434f64a1ae374b562b00e`
- Parent revision: `f91efc014d1ff7835d43280c9f81acb472083eb9`
- Corrective commit: `f1c41ca41326036df1f434f64a1ae374b562b00e`
- Reviewer authority: read-only; no changes or approvals permitted.

## Scope

Independently verify the corrective commit against Owner decisions RV-01–RV-08:

1. RV-01, RV-02, RV-03, RV-07: closed by Owner decision; verify no unintended modifications.
2. RV-04: only `ContextHelp.warning.unseenErrors` text changes to «Подробности см. в журнале».
3. RV-05: `ContextHelp.warning.greyscale` gains second actual value occurrences of Greyscale and Channel; independently check occurrence coverage, CSV validity, and whether index rows uniquely identify distinguishable source occurrences.
4. RV-06: `QP-TI-001` is present with expert consultation pending; original multi-resolution text remains unchanged.
5. RV-08: Pyramidal image is approved in professional glossary and has no duplicate.
6. Annotation: professional dictionary entry is Approved, both B01 usages are approved, all usage-index rows point to the updated professional glossary content correctly.
7. All 53 property keys still match source in count, set, and order; no translation changes beyond RV-04; source/target syntax and protected tokens remain intact.
8. Check exact commit changed-file list against authorized scope: professional dictionary, translated B01, term usage index, terminology issues, dictionaries README, PROJECT_STATE.

## Reviewer report

Report PASS/FAIL/BLOCKED per technical integrity, Owner decision compliance, traceability/index validation; count findings and risks with severities and exact keys; identify necessary corrections and whether B01 is ready for Owner acceptance. Do not self-approve. Escalate unresolved anomalies, in particular the meaning of `glossary_revision` if an index records a blob SHA versus a repository commit SHA, or ambiguous duplicate term occurrence rows.

## Notes

The Lead Orchestrator's publication checks confirm source/target keys 53/53, 27 usage index rows, and updated glossary blob SHA across all usage index rows. They are not independent review evidence.
