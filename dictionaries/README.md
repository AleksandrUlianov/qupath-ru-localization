# Glossaries

Owner-provided CSV originals imported byte-for-byte. Both dictionary files approved by Owner on 2026-12-10 at commit `817c4623f5e0bc02ea03752579785180a3547d63`. Row-level statuses remain as supplied; proposed entries require escalation. Approval does not certify CSV structural validity.

- `qupath_glossary_interface.csv`: 150 entries; Preferences → Предпочтения already approved by Owner.
- `qupath_glossary_professional.csv`: 98 entries; Annotation CSV quoting and trailing empty field corrected at `daf998c68cf8b154fee08bdfef832849d037c49c` with Owner authorization; terminology and entry status unchanged. Source matches and example keys are historical hints, not an authoritative usage index for v0.7.1.

On 2026-12-10 the Owner approved `Annotation → Аннотация` (entry status `Утвержден`) as part of QP-RV-001. `Pyramidal image → Пирамидальное изображение` was already approved; no duplicate entry was created. Professional glossary updated at blob `92c6a91febb4870ab5f79e92b2d8a3c89067e5f4`.

## Terminology issues

`terminology-issues.csv` tracks professional terminology requiring research or expert consultation. UTF-8 CSV columns are: `issue_id,term_en,current_translation,domain,block_id,property_key,review_reference,status,resolution,description`. Each issue has a unique ID and points to affected keys and review decisions. Do not silently change translations, approved glossary entries, or usage indexes while an issue is open; after expert review and Owner approval, update all affected artifacts and record the resolution. An issue marked `Pending expert review` is non-blocking unless the Owner explicitly says otherwise.

Professional terminology usage indexes are produced per translated block under `blocks/term-usage/`.

The normative index contract is `docs/terminology-traceability.md` (PD-01–PD-04). Index rows identify the professional glossary by blob SHA; task assignments pin commit SHA. QP-TI-001 remains open and non-blocking.

## QuPath v0.7.1 final terminology baseline

The accepted revision of 2026-12-14 is recorded at commit `9731ce00ab9e617bd2bf10a92fa259b7a020e548`, professional glossary blob `b927190ad3d3c2202516355e4f9f86901b71f313`. The six revised approved entries are Detection → Обнаружение; TMA core → Столбик TMA; TMA grid → Матрица TMA; TMA dearrayer → Разметка столбиков TMA; DAB → DAB; Signed distance → Знаковое расстояние. All six have status `Утвержден`. Pin the applicable approved dictionary commits and verify the professional glossary blob for each new assignment. Historical revisions above are provenance, not defaults for new work.
