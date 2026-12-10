# QP-RV-001 — Independent review of pilot block B01

**Status:** Prepared for human-mediated dispatch; not yet executed.

- **Review Task ID:** `QP-RV-001`
- **Translation Task ID:** `QP-TR-001`
- **Project context:** `qupath-ru-localization`
- **Role:** Independent Localization Reviewer (not the Translator)
- **Scope:** Exactly B01 / QuPath v0.7.1, 53 keys; full technical, semantic and linguistic, and professional terminology traceability review
- **Governance revision:** `c76033ac998791845e9e81fe8e8c77ebcacf2183`
- **Reviewer role prompt:** `prompts/reviewer.md`, at the commit publishing this assignment
- **Source:** `blocks/en/B01_startup_welcome.properties` @ `543dc6ac90d2c4346c0f16f8308f211c2bd63366`
- **Translation:** `blocks/ru/B01_startup_welcome.properties` @ `791aa829da3e81c28f2c90c4ef5cc0739cfa76a4`
- **Terminology usage index:** `blocks/term-usage/B01_startup_welcome.csv` @ `791aa829da3e81c28f2c90c4ef5cc0739cfa76a4`
- **UI glossary:** `dictionaries/qupath_glossary_interface.csv` @ `817c4623f5e0bc02ea03752579785180a3547d63`
- **Professional glossary:** `dictionaries/qupath_glossary_professional.csv` @ `daf998c68cf8b154fee08bdfef832849d037c49c`
- **Translation parent:** `90240f819d0738858af30f5f457ab173097be3eb`
- **Translation commit:** `791aa829da3e81c28f2c90c4ef5cc0739cfa76a4`
- **Permissions:** Read-only review. No modifications, commits, pushes, merges, dictionary decisions, or block acceptance.
- **Deliverable:** Independent review report to the Lead Orchestrator, containing evidence and findings.

## Required coverage

1. Technical integrity: all 53 keys, Java Properties syntax, continuations, placeholders/escapes/markup/whitespace, protected identifiers, and commit scope.
2. Semantic/linguistic: all 53 values and approved glossary consistency.
3. Terminology traceability: independently identify all professional-term occurrences; compare with all 25 published CSV records (14 keys, 23 approved and 2 proposed claimed by Translator); validate exact canonical entry, fragment, key, status, glossary revision and duplicates.
4. Focus: Annotation (proposed; `ContextHelp.warning.annotationsHidden`, `ContextHelp.warning.classificationsHidden`); Detection process/object; Classification process/class; Pixel/Pixel size/Pixel classification nesting; Pyramidal image/multi-resolution; Greyscale/Channel; Opacity slider; functional syntax `{{Click here}}`.
5. Escalate Owner-only terminology decision `Annotation → Аннотация`. Keep its individual status proposed until approved.

## Acceptance guardrails

Independent evidence is required; Translator self-validation is informational only. Do not modify reviewed artifacts. No acceptance or release claim without Owner decision.
